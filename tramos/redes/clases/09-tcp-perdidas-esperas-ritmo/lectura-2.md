# Cuánto esperar

## Ni muy poco ni demasiado

Si el timeout es más corto que la ida y vuelta, la `cabina` repite segmentos que ya habían llegado. Si es muy largo, un solo segmento perdido deja la transferencia quieta. Un número fijo no sirve: 100 ms es una eternidad dentro de una casa y es poco para llegar a otro continente.

Por eso cada conexión calcula el suyo, con lo que mide. Se llama **RTO** (*retransmission timeout*), y la cuenta está en el RFC 6298.

## La cuenta

Hacen falta dos datos, que se actualizan con cada medición de la ida y vuelta:

- **SRTT** (*smoothed round-trip time*): un promedio que se mueve de a poco.
- **RTTVAR** (*round-trip time variation*): cuánto se apartan las mediciones de ese promedio.

El timeout es el promedio más un margen: **RTO = SRTT + 4 × RTTVAR**. Si la red es pareja, el margen se achica. Si salta, crece. El RFC agrega un mínimo para el margen, G, que es la precisión del reloj. Acá no cambia nada.

**Primera medición, 100 ms.** Con un solo dato, SRTT es la medición y RTTVAR, la mitad:

- SRTT = 100; RTTVAR = 100 / 2 = 50
- RTO = 100 + 4 × 50 = **300 ms**

**Segunda medición, 180 ms.** Primero RTTVAR, que usa el SRTT **anterior**. Después SRTT:

- RTTVAR = 3/4 × 50 + 1/4 × |100 − 180| = 37,5 + 20 = 57,5
- SRTT = 7/8 × 100 + 1/8 × 180 = 87,5 + 22,5 = 110
- RTO = 110 + 4 × 57,5 = **340 ms**

**Tercera medición, 110 ms.** Completala vos. Antes de hacer la cuenta, decidí si el RTO va a subir o a bajar, y por qué:

- RTTVAR = 3/4 × 57,5 + 1/4 × |____ − 110| = ____
- SRTT = 7/8 × 110 + 1/8 × 110 = ____
- RTO = ____

La vas a comprobar en la práctica, con `ritmo.py rto 100 180 110`.

## El piso cambia el resultado

La cuenta no es el final. El RFC 6298 dice que, si da menos de un segundo, el timeout **debería** (*SHOULD*) subirse a **un segundo**. Prefiere esperar de más antes que llenar la red de copias.

Linux eligió otro número: **200 ms**. Está en su documentación, en `tcp_rto_min_us`. Pero mirá dónde lo aplica. En el código, el piso va sobre el **margen**, no sobre el total: el margen nunca baja de 200 ms, y a eso se le suma el promedio.

| Mediciones | SRTT + 4 × RTTVAR | Con el piso del RFC | Con el piso de Linux |
| --- | --- | --- | --- |
| 100 | 300 | 1000 | 300 |
| 100 y 180 | 340 | 1000 | 340 |
| muchas de 150, siempre iguales | casi 150 | 1000 | 150 + 200 = 350 |
| 700 | 2100 | 2100 | 2100 |

La última fila es la de un enlace muy largo, como uno por satélite: la cuenta pasa el segundo y el piso ya no cuenta.

La tabla usa la fórmula del RFC con los dos pisos. El kernel actualiza su margen de otra manera cuando las mediciones bajan, así que en una máquina Linux podés ver un número algo distinto. Lo que no vas a ver, sin cambiar la configuración, es un RTO de menos de 200 ms.

## Si vuelve a fallar, el doble

Cuando vence el timeout:

1. Se repite **el segmento más viejo sin confirmar**, no todos.
2. El timeout **se duplica**. Si estaba en 1 segundo, el siguiente es de 2 y el otro, de 4. Si nadie contesta, insistir más rápido no ayuda.
3. El reloj arranca de nuevo.

Tres detalles que explican números raros en una captura:

- **El reloj vuelve a empezar con cada confirmación de datos nuevos.** Si se pierde el último segmento, el timeout corre desde la última confirmación, no desde que salió ese segmento.
- **Lo que se mandó dos veces no se mide.** Si llega la confirmación, no se sabe cuál de las dos copias contesta. Se puede si los segmentos llevan una marca de tiempo.
- **El timeout puede tener un tope.** El RFC acepta uno, si es de 60 segundos o más. En Linux es de 120.

## Linux puede repetir antes

Hasta acá, las reglas clásicas. Sirven para razonar y para hacer las cuentas. Si todavía las estás masticando, hacé una pausa: lo que sigue no cambia cómo se calcula el RTO, sino cómo se lee una captura.

**Linux no se guía solo por las tres repetidas.** Su documentación dice que hoy tiene un único método para detectar pérdidas, RACK, y ese método mira el **tiempo**. Se apoya en **SACK**: el receptor agrega a cada confirmación qué segmentos sueltos ya tiene. Entonces, si falta un segmento:

| Cuántos posteriores ya llegaron | Qué hace Linux |
| --- | --- |
| Tres o más | Repite enseguida, casi siempre: se parece a la regla clásica |
| Uno o dos | Espera un margen corto, cerca de un cuarto de la ida y vuelta mínima, y repite. No aguarda la tercera repetida ni el RTO |
| Ninguno | Manda una sonda después de unas **dos idas y vueltas**, para provocar una respuesta. Con un solo segmento en viaje le suma 200 ms. La opción se llama `tcp_early_retrans` y viene encendida |

Por eso, en una captura de Linux, una repetición después de una sola confirmación repetida no es un error. Para saber qué pasó, mirá qué había llegado justo antes, no solo cuántas repetidas hubo.

> **Fuente:** la cuenta, el piso, el tope, la duplicación y el reloj, de §§2, 3 y 5 de [RFC 6298](https://www.rfc-editor.org/rfc/rfc6298.html). Los 200 ms, la sonda y la detección por tiempo, de `tcp_rto_min_us`, `tcp_early_retrans` y `tcp_recovery` en la [documentación del kernel](https://docs.kernel.org/networking/ip-sysctl.html). Que el piso va sobre el margen, de `tcp_rtt_estimator` en [tcp_input.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/tcp_input.c); el tope, de `TCP_RTO_MAX` en [tcp.h](https://github.com/torvalds/linux/blob/v6.12/include/net/tcp.h), y el momento de la sonda, de `tcp_schedule_loss_probe` en [tcp_output.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/tcp_output.c). El margen corto con una o dos repetidas, y que con tres no se espera, de `tcp_rack_reo_wnd` en [tcp_recovery.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/tcp_recovery.c). Todo el código es de la versión 6.12. SACK, de [§5.2 de Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/tcp.html). Todo en inglés y solo como enlace. Los ejemplos son propios.
