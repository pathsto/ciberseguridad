Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** andá directo a la parte 4 y mirá las conexiones que se juntan y el aviso.
-->

## 1. Los huecos

| Hueco | Valor | Cuenta |
| --- | --- | --- |
| a | `1461` | El próximo byte que le falta a `pases` sigue siendo el 1461, aunque hayan llegado otros después |
| b | `6461` | Con el segmento repetido tiene todo: 1 + 4 × 1460 + 620 = 6461 |
| c | `6461:6551` | Sigue donde terminó el lote: 6461 + 90 = 6551 |
| d | `6552` | 6551 más uno, porque el FIN ocupa un número |

**Faltó el segundo segmento del lote,** `1461:2921` (renglón 7). El primer `ack 1461` (renglón 11) dice que el 1 llegó. Los tres repetidos (12, 13 y 14) salieron porque llegaron los otros tres, el 8, el 9 y el 10. Con la tercera repetida, `boleteria` manda otra vez el que falta (15).

**El objetivo 1 queda en «logrado»** con los cuatro valores exactos y el segmento, cada uno con su cuenta.

## 2. La demora

Los 3,432 segundos, sin saltear nada:

| Tramo | Renglones | Segundos |
| --- | --- | --- |
| Intento por IPv6 | 1 a 3 | 0,091 |
| Apertura por IPv4 | 3 a 5 | 0,090 |
| Lote: ida y vuelta que hacía falta igual | 5 a 11 | 0,091 |
| **Lote: lo que agregó la repetición** | 11 a 16 | **0,091** |
| **Espera a que `pases` guarde** | 16 a 17 | **2,100** |
| `boleteria` prepara el cierre | 17 a 19 | 0,007 |
| **Cierre: lo que agregaron las repeticiones** | 19 a 21 | **0,870** |
| Cierre: ida y vuelta que hacía falta igual, y respuesta | 21 a 23 | 0,092 |
| Total | | 3,432 |

- **Sin ninguna repetición:** 3,432 − 0,091 − 0,870 = **2,471**.
- **Si `pases` guardara en el acto:** 3,432 − 2,100 = **1,332**.

Las dos esperas del cierre son 0,290 (90 + 200 de margen) y el doble, 0,580.

**Por qué los 2,1 segundos no son de la red.** El renglón 16 confirma que el lote entero llegó. Eso solo no alcanza: si `pases` hubiera contestado enseguida y la respuesta se hubiera perdido, en `boleteria` se vería el mismo silencio. Lo decide el registro de `pases`: entre «lote completo» y «respuesta entregada» pasaron 42,418 − 40,318 = 2,100 segundos **adentro** de ese equipo. No importa que su reloj no coincida con el de la captura, porque se restan dos horas del mismo reloj.

**El objetivo 2 queda en «logrado»** con los cinco números, a 0,01 o menos de estos, y una razón que use el registro de `pases`.

## 3. El informe

| | Veredicto | Por qué |
| --- | --- | --- |
| 1 | Falsa | El renglón 2 es un rechazo que volvió por IPv6 en 90 ms: la ida y la vuelta andan. Lo que falta es quien atienda. `ss` muestra que `pases` escucha en `0.0.0.0:7070`, que es solo IPv4 |
| 2 | Falsa | Sin repeticiones serían 2,471 segundos. La parte más grande, 2,100, es de `pases` |
| 3 | Se sostiene | 0,870 contra 0,091 es unas nueve veces y media. En el lote, tres segmentos posteriores provocaron tres confirmaciones repetidas y la repetición salió enseguida. En el cierre no había nada detrás: hubo que esperar el timeout, dos veces |
| 4 | No se puede saber | Dos veces no llegó la confirmación. Pudo perderse el cierre a la ida, o pudo llegar y perderse lo que contestó `pases`. En `boleteria` se ve igual. Lo decide una captura en `pases`: cuántas veces entró `6461:6551` |
| 5 | Falsa | `boleteria` mandó su FIN (26) y `pases` lo confirmó (28). `CLOSE-WAIT` en `pases` dice que el otro lado ya cerró y que falta que cierre el programa de **ese** equipo |
| 6 | Se sostiene | El renglón 27 viene del propio `molinete` y dice que en el puerto UDP 7171 no hay nadie. No hay filtros en el medio que lo puedan haber mandado en su lugar |

La 4 no es como la pérdida del lote. Ahí sí se sabe que el segmento 2 no había llegado cuando salieron las confirmaciones repetidas: `pases` lo estaba pidiendo.

Que el registro de `boleteria` diga «aviso enviado» no contradice la 6. Enviado quiere decir que su sistema lo aceptó. El programa no se enteró del renglón 27.

**El objetivo 3 queda en «logrado»** con los seis veredictos y sus razones.

## 4. Los arreglos

| Problema | Cumplen, por ejemplo | Qué se ve después |
| --- | --- | --- |
| El intento por IPv6 | En `pases`, que el programa escuche también en `[::]:7070` | El renglón 2 pasa a ser `[S.]` y la carga sigue por IPv6. `ss` muestra el `LISTEN` nuevo |
| | En `boleteria`, que esta carga vaya directo por IPv4. Se pierde el camino por IPv6 | Los renglones 1 y 2 desaparecen |
| Las conexiones que se juntan | En `pases`, que el programa cierre la conexión cuando el otro lado terminó, también si algo falla | Un `[F.]` de `pases` a `boleteria`. Ningún `CLOSE-WAIT` que se quede. En `boleteria`, un `TIME-WAIT` que se va solo |
| El aviso | En `molinete`, arrancar el programa que escucha en UDP 7171. Si escucha en otro puerto, corregirlo en `boleteria` | No aparece el renglón 27, y `ss -lun` en `molinete` muestra el puerto. Si además contesta, `boleteria` lo sabe |

Estos no cumplen:

- **Reiniciar `pases`.** Borra los `CLOSE-WAIT` de hoy y mañana vuelve a juntarlos.
- **Que `boleteria` cierre «mejor».** Ya cerró.
- **Cambiar el enlace.** Puede sacar los 0,961 segundos de repeticiones. No arregla ninguno de estos tres problemas.
- **Que `boleteria` mande el aviso tres veces.** Llegan tres y se rechazan tres.

Que no aparezca el renglón 27 es distinto de lo de hoy, y con eso alcanza acá. No prueba que el programa haya usado el aviso: UDP no confirma nada. Por eso conviene que el molinete conteste.

**El objetivo 4 queda en «logrado»** con los tres arreglos en su equipo y una observación para cada uno.<!-- con-niveles  En la versión esencial son dos: el del intento por IPv6 no cuenta.-->

## 5. Cómo seguir

- **<!-- con-niveles Los objetivos de tu versión--><!-- sin-niveles -->Los cuatro objetivos<!-- /sin-niveles --> en «logrado»:** el desafío está cumplido.<!-- con-niveles  Son los cuatro en la completa, y el 4, con dos arreglos, en la esencial.--> Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí esa parte y volvé a compararla. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** pedile el renglón y hacé vos la resta o la suma.

> **Fuente:** el caso, la captura y las cuentas son propios; un programa suelto comprobó que las restas coincidan con la captura. No se tomó en ninguna red. Qué quiere decir `CLOSE-WAIT`, del §3.3.2 de [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html); el aviso de puerto inalcanzable, de [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html). En inglés y solo como enlace.
