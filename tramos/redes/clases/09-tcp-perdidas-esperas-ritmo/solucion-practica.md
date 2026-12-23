# Una resolución de referencia

Los resultados de `ritmo.py` se corrieron. **El laboratorio de la parte 5 no se corrió en una máquina virtual:** lo que dice de Linux sale de la documentación y del código. Si tu salida dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. El timeout en las fuentes

| Regla | Qué dice | Palabra |
| --- | --- | --- |
| 2.2 | Con la primera medición, SRTT es esa medición y RTTVAR, la mitad. RTO = SRTT + el mayor entre G, la precisión del reloj, y 4 × RTTVAR | *MUST* |
| 2.3 | Con cada medición siguiente se actualiza RTTVAR y después SRTT | *MUST*; los pesos 1/8 y 1/4, *SHOULD* |
| 2.4 | Si da menos de un segundo, se sube a un segundo | *SHOULD* |
| 5.3 | Con cada confirmación de datos nuevos, el reloj empieza otra vez | Ninguna: es parte del algoritmo recomendado |
| 5.4 | Al vencer el timeout se repite el segmento más viejo sin confirmar | Ninguna |
| 5.5 | El timeout se duplica | *MUST* |

**El orden de la 2.3.** RTTVAR mide cuánto se apartó la medición nueva de lo que se esperaba, y lo que se esperaba es el SRTT anterior. Si se actualiza SRTT primero, el promedio ya se movió hacia la medición y la diferencia sale más chica: el margen quedaría corto.

**El kernel.** `tcp_rto_min_us` vale 200000, en microsegundos: 200 ms. `tcp_early_retrans` vale 3: enciende la sonda que sale antes del RTO. El primero se aparta de la regla 2.4, que dice *SHOULD*: es una recomendación fuerte, no una obligación, y el propio RFC admite que un piso menor podría resultar aceptable.

## 2. Los timeouts, a mano

| Medición | RTTVAR | SRTT | SRTT + 4 × RTTVAR | RTO del RFC | Con el piso de Linux |
| --- | --- | --- | --- | --- | --- |
| 200 | 100 | 200 | 600 | 1000 | 600 |
| 120 | 75 + 20 = 95 | 175 + 15 = 190 | 570 | 1000 | 570 |
| 360 | 71,25 + 42,5 = 113,75 | 166,25 + 45 = 211,25 | 666,25 | 1000 | 666,25 |

En la tercera, la diferencia es |190 − 360| = 170. En las tres el margen pasa los 200 ms, así que el piso de Linux no actúa.

**700 y 700:** 2100 y después 700 + 4 × 262,5 = **1750**. Baja, porque la segunda medición no se apartó del promedio y el margen se achica. Los dos pisos dan lo mismo: la cuenta ya los supera.

**La de la lectura:** RTTVAR = 43,125; SRTT = 110; SRTT + 4 × RTTVAR = 282,5. Baja, porque la medición coincide con el promedio. Con el RFC son 1000 ms. Con el piso de Linux, 110 + 200 = 310.

## 3. Ocho segmentos, una pérdida

| | Se pierde | Cómo se entera | Tiempo |
| --- | --- | --- | --- |
| a | ninguno | — | 40 + 40 = 80 ms |
| b | 3 | Cinco repetidas de `ack 3`; actúa con la tercera | 40 + 40 + 40 = 120 ms |
| c | 5 | Tres repetidas de `ack 5`: por el 6, el 7 y el 8 | 120 ms |
| d | 6 | Dos repetidas no alcanzan: vence el timeout | 40 + 40 + 1000 + 40 = 1120 ms |
| e | 8 | Ninguna repetida: vence el timeout | 1120 ms |

**Entre `c` y `d`:** después del 5 salen tres segmentos y después del 6, dos. Con la regla clásica, hace falta que lleguen tres.

**El cambio.** El `e` con `minimo=linux` da 360 ms: el timeout es 40 + 200 = 240. El `d`, en un Linux de verdad, no esperaría el RTO: ya llegaron dos posteriores, así que repite después de un margen corto. Sale de su código, no de una corrida.

La ronda cambia cada vez: la corrige `check.sh`.

## 4. ¿Demora o pérdida?

| | Como está | Demora, 220 ms | Pérdida, 2 % (menor, del medio, mayor) |
| --- | --- | --- | --- |
| Ficha | 40 | 440 | 40, 40, 1060 |
| Grabación, ventana 44 | 960 | 10560 | 3480, 4810, 8780 |
| Grabación, ventana 1000 | 180 | 1980 | 780, 4430, 8120 |

**La ficha: pesa más la demora, casi siempre.** Son dos idas y vueltas, y las paga cada envío. Con pérdida, 95 de las 100 no perdieron nada. En 4 venció el timeout, y esas tardaron más que con el enlace lento. El del medio esconde esos casos. Quien los sufre no ve «un poco más lento»: ve que a veces se traba un segundo.

**La grabación, con ventana 44: la demora.** Usa 48 idas y vueltas, y todas pasan de 20 a 220 ms. La pérdida obliga a repetir unos 40 segmentos, y casi todos se reparan rápido. Lo que cuesta es que la ventana baja una y otra vez, y hacen falta más idas y vueltas.

**La semilla.** Con `semilla=1` da 5820 las dos veces; con `semilla=15`, 4240. Fijarla sirve para repetir el mismo caso, compararlo o mostrárselo a otra persona. No prueba que ese caso sea típico: para eso hacen falta muchas.

**Con ventana 1000 se da vuelta: pesa más la pérdida.** Sin pérdidas, la grabación entra en 9 idas y vueltas, porque la ventana de congestión se duplica hasta donde haga falta. A la demora la ayudó mucho. A la pérdida, casi nada: ahí el límite no era el receptor sino la ventana de congestión, que no llega a crecer.

**Las dos juntas.** El del medio da 48320 ms. Sumar los dos retrasos daría cerca de 14400. Se multiplican: la pérdida aumenta las idas y vueltas y la demora encarece cada una.

**Una regla posible.** «Para la ficha pesa más la demora, mientras la mayoría no pierda nada y se acepte que alguna se trabe. Para la grabación pesa más la demora mientras frene la ventana del receptor, y la pérdida cuando esa ventana es grande». Vale otra redacción si lleva una condición que se pueda comprobar.

## 5. La misma pregunta, más cerca de una red

**Con máquina virtual.** Esto es lo esperable según las fuentes, no una salida:

- El RTO tendría que estar por encima del SRTT en 200 ms o más.
- El orden de la ficha tendría que parecerse al de la parte 4. La espera más larga puede ser más corta que en el simulador, por la detección por tiempo, la sonda y el piso de Linux.
- Si una ficha tarda algo más de un segundo, mirá si se perdió el SYN: `r1` descarta también los mensajes de la apertura. Ahí todavía no hay medición, así que el timeout empieza en un segundo (regla 2.1 del RFC 6298).
- En la grabación, la ventana que anuncia Linux crece sola: lo esperable es que se parezca más a la fila de 1000 que a la de 44. Si el orden no coincide, eso es lo primero para mirar.
- Un segmento que descarta `r1` sale **dos veces** en la captura de la `cabina` y está **una** en la de la `videoteca`. Si está dos veces en las dos, el original llegó hasta ahí, y lo más probable es que la repetición sobrara.
- Si la repetición salió después de una o dos repetidas, no es un error: es la detección por tiempo de la lectura 2. Con tres o más, se parece a la regla clásica. Con silencio, es la sonda o el RTO.
- Vas a ver menos confirmaciones que segmentos: quien recibe suele contestar cada dos.
- `diff` no tendría que mostrar nada.

**Sin máquina virtual.**

1. Salen dos veces el 5 (a los 20 y a los 40 ms, después de tres `ack 5` repetidas), el 11 (a los 40 y a los 60, cuando `ack 11` mostró otro hueco) y el 39 (a los 100 y a los 1120, después de una sola repetida y un silencio).
2. El silencio va de 120 a 1120: 1000 de los 1140 ms. Una sola pérdida cerca del final cuesta más que las otras dos juntas. Con `minimo=linux` el total es 360, porque el timeout es de 220.
3. Baja a 8 con la primera reparación y a 1 con el timeout. En el listado se ve 2, porque la línea siguiente ya sumó una confirmación.
4. La ficha pasa de 440 a 660 ms: ya no entra en una ida y vuelta. La grabación, de 10560 a 11000. Las dos pierden tiempo, pero la ficha lo nota mucho más: la mitad contra un 4 %.
5. Dentro de la máquina casi no hay demora ni pérdidas, así que no hay nada que comparar. En Linux, el RTO queda un poco por encima de 200 ms aunque el SRTT sea mínimo: es el piso.
6. El `seq` perdido estaría dos veces en la captura de la `cabina` y una en la de la `videoteca`.

## 6. El informe de la biblioteca

**Punto por punto.**

1. **Sostenido.** Entre 180 y 1180 no pasa nada, y en 1180 sale otra vez el segmento 3. Llegó una sola confirmación después de `ack 2`, y no es repetida: con las reglas clásicas, no quedaba otra que esperar.
2. **No se sigue.** La copia no repitió ningún segmento. Que un envío largo tenga más ocasiones de perder es cierto en general, pero acá se midió y no pasó.
3. **Es lo más probable, no es seguro.** La biblioteca repitió porque no le llegó la confirmación. Pudo perderse el segmento o la confirmación. Lo separa una captura en el depósito.
4. **A medias.** Menos pérdidas arreglaría las consultas lentas. A la copia no le cambia nada.

**La copia.** Con `ack 1442` recién llegado, sale el 1471: hay 30 en viaje, del 1442 al 1471. Es justo la ventana que anuncia el depósito. La frena **el receptor**. 9180 / 90 = 102 idas y vueltas: una para abrir y unas 100 de 30 segmentos.

**La consulta.** 90 de la apertura, 90 hasta las confirmaciones del 1 y el 2, 1000 del timeout, que corre desde la última confirmación, y 90 de la repetición: **1270**.

**Un cambio para cada queja.**

| Queja | Cambio | Qué debería pasar |
| --- | --- | --- |
| Copia | Que el depósito anuncie más ventana: más memoria para la conexión o un programa que lea más rápido | Con 60, cerca de la mitad. Con 300, `ritmo.py` da 1350 ms. Las consultas siguen igual |
| Consultas | Encontrar y corregir dónde se pierde, o un enlace con menos pérdidas | Menos de 14 lentas cada 500. Las otras siguen en 180 |

Acercar el depósito o acortar la ida y vuelta ayudaría a las dos cosas, y también vale. Bajar el piso del timeout acorta las consultas lentas sin tocar las pérdidas, a cambio de más repeticiones innecesarias. No toca a la copia.

**Qué me haría cambiar de idea.** Que con una ventana más grande la copia tardara lo mismo: habría otro límite, como la velocidad del enlace o el disco. O que en el depósito una captura mostrara el segmento 3 dos veces: se estarían perdiendo confirmaciones, en el otro sentido.

**Lo que no se puede saber con estos datos.** Dónde se pierde el segmento, por qué de noche no se perdió nada, por qué el depósito anuncia 30, ni qué velocidad tiene el enlace. El simulador tampoco la tiene en cuenta: en una red de verdad, la copia puede chocar con ese límite antes de llegar a 1350 ms.

> **Fuente:** las reglas, de §§2 y 5 de [RFC 6298](https://www.rfc-editor.org/rfc/rfc6298.html), y los ajustes de Linux, de la [documentación del kernel](https://docs.kernel.org/networking/ip-sysctl.html). Que la ventana del receptor crece sola, de `tcp_rmem` en la misma página. Solo se enlazan. El resto es propio.
