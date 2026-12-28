Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** te alcanza con la parte 1.
-->

## 1. Las dos tramas

| | Trama 1 | Trama 2 | De dónde sale |
| --- | --- | --- | --- |
| Va hacia | `r2`, `…53:72` | `r1`, `…53:71` | bytes 0 a 5 de la trama |
| Viene de | `r1`, `…53:71` | `r2`, `…53:72` | bytes 6 a 11 |
| Longitud total | 84 (`0054`) | 84 | bytes 2 y 3 de IPv4 |
| Identificación | `6b1e` | `6b1e` | bytes 4 y 5 |
| TTL | 63 (`3f`) | 62 (`3e`) | byte 8 |
| IP de origen | `10.94.5.37`, `mesa` | la misma | bytes 12 a 15 |
| IP de destino | `10.94.74.18`, `planos` | la misma | bytes 16 a 19 |

**Juntas muestran un bucle.** Es el mismo paquete: la identificación y las dos IP son iguales. `r1` se lo da a `r2` y `r2` se lo devuelve a `r1`, con un TTL menos cada vez.

**El objetivo 1 queda en «logrado»** si tenés los datos de cada trama que pide la consigna y decís que es el mismo paquete, que vuelve, y con qué lo sabés. «Son un pedido y su respuesta» no: en una respuesta, las IP de origen y de destino estarían al revés.

## 2. Las fallas

Son tres.

| | Dónde | Qué la causa | Qué le pasa al paquete | Qué la muestra |
| --- | --- | --- | --- | --- |
| **A** | `r2` | La fila `10.94.64.0/21` llega hasta `10.94.71.255`. La red es `/20` y llega hasta `10.94.79.255` | Lo que va a `10.94.72.0` en adelante usa la ruta por defecto y vuelve a `r1`. `r1` tiene la fila bien y se lo da otra vez a `r2`. Gira hasta que se agota el TTL | Las pruebas 2 y 9. La 1 anda porque `10.94.66.12` sí entra en la `/21` |
| **B** | `planos` | El prefijo `/16`. Cree que `10.94.5.37` está en su propia red | No le da la respuesta a `r3`: pregunta por ARP y nadie contesta. La respuesta no sale | Las pruebas 4 y 7. La 3 anda porque `indice` sí es su vecino |
| **C** | `r2` | El filtro descarta los ICMP tipo 3 que crea `r2`, y ahí está el aviso de que un paquete no entra | Un paquete de más de 1452 con DF se descarta sin que `mesa` se entere. TCP lo repite del mismo tamaño y se vuelve a perder | Las pruebas 5, 6 y 8. 1424 + 8 + 20 = 1452, justo |

El aviso de la prueba 2 sí llegó porque es de tipo 11: ese filtro no lo toca.

**La frase de la mapoteca** tiene tres afirmaciones y las tres caen:

- `mesa` está bien enchufada: habla con `indice` (prueba 1).
- `planos` está bien enchufado: habla con `indice` (prueba 3). El *Host Unreachable* de la 4 lo escribió el propio `planos`: dice que nadie contestó su ARP en `deposito`, no que `mesa` esté apagada.
- Con `indice` no está todo perfecto: las pruebas 6 y 8 fallan.

**El objetivo 2 queda en «logrado»** con las tres fallas, cada una con equipo, dato, efecto y prueba, y dos pruebas contra la frase.

## 3. La reparación

Una que cumple:

| Dónde | Había | Queda |
| --- | --- | --- |
| `r2` | `10.94.64.0/21` por `172.29.6.6` | `10.94.64.0/20` por `172.29.6.6` |
| `planos` | `10.94.74.18/16` | `10.94.74.18/20` |
| `r2`, filtro | descartar ICMP tipo 3 | sin esa regla |

Otras que también cumplen:

- **Falla A:** dejar la `/21` y agregar `10.94.72.0/21` por `172.29.6.6`. Entre las dos cubren la `/20`.
- **Falla B:** dejar la `/16` y agregar en `planos` una fila `10.94.4.0/23` por `10.94.64.1`. Es más larga que la `/16`, así que gana. El prefijo sigue sin coincidir con el plano, y conviene anotarlo.
- **Falla C:** aceptar el tipo 3, código 4, antes de la regla que descarta. Alcanza para el tamaño. Los otros avisos de tipo 3 de `r2` se siguen perdiendo.

Estas parecen servir y no cumplen:

| Cambio | Qué deja mal |
| --- | --- |
| En `r2`, una fila solo para `10.94.74.18/32` | `mesa` llega a `planos`. El próximo equipo que pongan en `10.94.77.5` cae en el mismo bucle |
| En `r2`, `10.94.72.0/22` | Llega hasta `10.94.75.255`. De `10.94.76.0` a `10.94.79.255` sigue el bucle |
| En `r2`, apuntar la ruta por defecto a `r3` | `deposito` se queda sin internet: el paquete va de `r3` a `r2` y vuelve a `r3` |
| En `planos`, una fila solo para `10.94.5.37/32` | Los demás equipos de `sala` siguen sin respuesta |
| En `mesa`, mandar todo más chico | Los demás equipos de `sala` siguen sin enterarse |
| Subir el MTU del enlace B | La consigna dice que no se puede |

**El objetivo 3 queda en «logrado»** si, con tus cambios puestos en las tablas:

1. `10.94.4.200` y `10.94.5.250` llegan a `10.94.64.9`, `10.94.71.9`, `10.94.72.9` y `10.94.79.9`, y `planos` e `indice` les contestan.
2. `r2` puede avisar que un paquete de 1453 no entra, y el aviso llega.
3. `planos` llega a `indice`, y las dos redes salen a internet.

## 4. La predicción

Qué muestra `mesa` según qué fallas estén reparadas, en cualquier orden. «Chico» es `ping -c 1 10.94.74.18` y «grande», el de `-M do -s 1425`, que mide 1453.

| Reparadas | Chico | Grande | Dónde se corta |
| --- | --- | --- | --- |
| ninguna, solo B, solo C, o B y C | *Time to live exceeded* desde `172.29.6.2` | lo mismo | En el bucle entre `r1` y `r2`. Los dos dan vueltas por el enlace A, que admite 1500 |
| solo A | silencio | silencio | El chico **llega** a `planos` y la respuesta no sale. El grande se descarta en `r2`, sin aviso |
| A y B | contesta | silencio | El grande, en `r2`, sin aviso |
| A y C | silencio | aviso de `172.29.6.2`: no entra, MTU 1452 | El chico, en la respuesta de `planos`. El grande, en `r2`, y ahora avisa |
| las tres | contesta | aviso de `172.29.6.2`: no entra, MTU 1452 | El grande no entra, y eso no se puede cambiar. Ahora `mesa` lo sabe y puede mandar más chico |

Dos cosas para mirar en tu trabajo:

- **Después de A, el cambio es un avance** aunque `mesa` pase de un aviso al silencio: antes el paquete no llegaba y ahora llega.
- **Con las tres reparadas, el grande sigue sin contestar.** Lo que se arregló es el aviso. Con eso, la copia de 6 MB achica sus paquetes y termina. Si escribiste «contesta», revisá la cuenta: 1425 + 28 = 1453.

En Linux, el texto que muestra `ping` para ese aviso es parecido a `Frag needed and DF set (mtu = 1452)`. No hace falta que lo escribas así.

**El objetivo 4 queda en «logrado»** si cada paso tuyo coincide con su fila y la razón dice dónde se corta. Si tu primer cambio fue B o C, tu predicción correcta era «se ve lo mismo».

## 5. Cómo seguir

- **<!-- con-niveles Los objetivos de tu versión--><!-- sin-niveles -->Los cuatro objetivos<!-- /sin-niveles --> en «logrado»:** el desafío está cumplido.<!-- con-niveles  Son los cuatro en la completa, y el 1 en la esencial.--> Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí esa parte y volvé a compararla. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** pedile el recorrido equipo por equipo y compará cada fila con las tablas de la consigna.

> **Fuente:** el caso, las tablas y las cuentas son propios; las filas de la parte 4 las comprobó un programa suelto que aplica las reglas de las clases 2, 4 y 5. No se armó la red. Los avisos, de [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html); el que dice que no entra y su MTU, del §4 de [RFC 1191](https://www.rfc-editor.org/rfc/rfc1191.html); el texto de `ping`, de su [código](https://github.com/iputils/iputils/blob/20250605/ping/ping.c). En inglés y solo como enlace.
