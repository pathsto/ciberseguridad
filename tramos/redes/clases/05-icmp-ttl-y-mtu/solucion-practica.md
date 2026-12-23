# Una resolución de referencia

Los resultados de `avisos.py` se corrieron. **El laboratorio de la parte 4 no se corrió en una máquina virtual:** lo que dice de Linux sale de la documentación. Si tu salida dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Los avisos en la fuente

| Tipo y código | Qué dice | Quién lo manda, según el RFC 792 |
| --- | --- | --- |
| 3 y 0 | *net unreachable* | Un router |
| 3 y 1 | *host unreachable* | Un router |
| 3 y 3 | *port unreachable* | El equipo de destino |
| 3 y 4 | *fragmentation needed and DF set* | Un router |
| 11 y 0 | *time to live exceeded in transit* | Un router |

El aviso va a la dirección de **origen** del paquete descartado. Copia su cabecera IP y los primeros 64 bits de sus datos. Con eso, quien lo recibe sabe de qué paquete y de qué programa se habla.

El RFC 792 dice que el router **puede** (*may*) avisar. El RFC 1812, posterior, le exige a un router ser capaz de generar los de tipo 3. Para el TTL agotado va más lejos: su §5.3.1 dice que el router **debe** mandar el aviso, salvo que el destino sea multicast. Aun así puede faltar, por un filtro o porque se pierde. Y el §4.3.2.7 prohíbe los avisos de error, entre otros casos, como respuesta a un aviso de error, a un paquete dirigido a broadcast o multicast, o a un fragmento que no es el primero. También deja limitar cuántos se mandan. **Un silencio puede ser correcto:** no prueba que no se descartó nada.

En `viaje`, el orden es ruta, TTL, tamaño y vecino. En `avisar`, el que creó el paquete no se entera si:

- se lo descartó sin que corresponda avisar, por ejemplo un equipo que no reenvía;
- lo que se perdió era un aviso;
- quien descarta no manda avisos;
- no tiene ruta para volver;
- el aviso sale y se pierde en el camino.

## 2. Las cuentas de las cabeceras

| | Mide | ¿Llega? | Quién lo nota |
| --- | --- | --- | --- |
| a | 20 + 8 + 1372 = 1400 | Sí, justo | — |
| b | 20 + 8 + 1380 = 1408 | No | `r1`, tipo 3 y código 4, MTU 1400 |
| c | 1408 | Sí, en fragmentos | — |
| d | 20 + 8 + 1472 = 1500 | No | `r1`, MTU 1400 |
| e | 20 + 8 + 1473 = 1501 | No | El sistema de `recepcion`, MTU 1500 |
| f | 40 + 8 + 1352 = 1400 | Sí, justo | — |
| g | 40 + 8 + 1372 = 1420 | No | `r1`, tipo 2, MTU 1400 |

- **`d` y `e` no son la misma falla.** El de `d` sale de `recepcion`, entra justo en su enlace y lo descarta `r1`. El de `e` no sale nunca: el error es propio y dice 1500, no 1400. Un byte de diferencia cambia quién habla.
- **`b` y `c` miden lo mismo.** Lo único que cambia es DF.
- **`a` y `g` llevan los mismos datos.** Cambia la cabecera IP: 40 en vez de 20.

En 1400 entran, por IPv4: UDP, 1400 − 20 − 8 = **1372**; TCP sin opciones, 1400 − 20 − 20 = **1360**; TCP con 12 de opciones, 1400 − 20 − 32 = **1348**.

La tabla de la lectura 2: `ping` por IPv6 en 1400, 1352; UDP por IPv4 en 1460, 20 + 8 y 1432; TCP por IPv6 en 1460, 40 + 20 y 1400. En la última entran menos porque las dos cabeceras son más grandes.

## 3. Cuatro fallas y una ronda

| | Con `clinica.txt` | Con `clinica-muda.txt` |
| --- | --- | --- |
| a | `r1`: no hay ruta, 3 y 0 | Nada |
| b | `r2`: falta el equipo, 3 y 1 | Nada |
| c | Su propio sistema: falta el equipo | Lo mismo |
| d | `r1`: TTL agotado, 11 y 0 | Nada |
| e | `r2`: TTL agotado, 11 y 0 | Nada |
| f | `r1`: no entra, 3 y 4, MTU 1400 | Nada |

En `f`, TTL 3 alcanza para llegar, y 1428 bytes no entran: la falla es el tamaño, no el TTL.

En la red muda, cinco de los seis envíos se ven iguales. La causa de cada uno sigue siendo la que era; lo que se perdió es la información. `c` no cambia porque no pasa por `r1`: el error es del propio sistema.

**El bucle.** `r1` se lo da a `r2` y `r2` se lo devuelve. Sale con 64: `r1` recibe siempre un TTL par y `r2`, uno impar, así que el que lo recibe con 1 es `r2`. Avisa `r2`, tipo 11 y código 0. La traza lo muestra claro: las dos direcciones se alternan y el destino no aparece.

**La ronda** es distinta cada vez. Si `check.sh` dice «revisá aviso», mirá qué router dice `calla`: es el único cuyos avisos faltan. Si dice «revisá si llega», rehacé la cuenta con las cabeceras y mirá DF.

## 4. La clínica en funcionamiento

**Con máquina virtual**, lo que se espera según la documentación:

- **Paso 3.** Avisos de `192.168.50.1` (red), `10.5.0.2` (equipo), la propia `192.168.50.20` (equipo) y `10.5.0.2` (TTL). El tercero no debería verse en la captura como un aviso que entra: lo genera el propio sistema. Sin el filtro `icmp`, se verían las preguntas ARP.
- **Paso 4.** Con 1372 contesta. Con 1373, la primera vez el aviso es de `192.168.50.1`, con MTU 1400. Después Linux recuerda ese MTU y el segundo intento da un error propio, sin salir. `ip route get` tendría que mostrar `mtu 1400`. Con 1473, error propio con MTU 1500 o con el que ya recuerda. Con `-M dont` y 1373 contesta. Como `recepcion` ya recuerda el MTU de 1400, lo esperable es que lo parta ella misma: en la captura saldrían dos fragmentos. Si antes borrás lo recordado con `sudo ip -n rd5-recepcion route flush cache`, sale entero y lo parte `r1`.
- **Paso 5.** El `ping` común contesta y el de 1373 queda en silencio, todas las veces: como el aviso no llega, no hay nada que recordar.
- **Paso 6.** El MTU de 1400 aparece como `pmtu 1400` cuando `r1` rechaza un sondeo grande.
- **Paso 7.** `diff` no tendría que mostrar nada.

**Sin máquina virtual:**

- **Paso 2.** Con 1400 de datos (1428) avisa `r1`, MTU 1400. Con 1300 (1328) pasa por `r1` y avisa `r2`, MTU 1300. Si `recepcion` arranca en 1500, necesita **dos** avisos: baja a 1400 y después a 1300. El `ping` con DF más grande que cruza lleva 1272.
- **Paso 3.** Nada en los dos casos, por razones distintas. En el primero, `r2` quiere avisar y no tiene ruta hacia `recepcion`. En el segundo, `placas` recibió el pedido y contestó, y `r2` descartó la **respuesta**: el aviso va a `placas`. En Linux, además, según el ajuste `rp_filter`, `r2` puede descartar el pedido apenas entra, porque no tiene ruta hacia quien lo mandó. Desde `recepcion` se ve igual.
- **Paso 4.** Con `calla` y `filtra`, 56 contesta y 1400 no da nada. Sin `calla`, el paquete grande **sigue sin llegar**, y ahora aparece el aviso de `r1` con MTU 1400. Eso es lo que `recepcion` necesitaba para achicar. `filtra` no molesta en este caso porque el aviso lo crea `r1`; sí taparía los de `r2`.
- **Paso 5.** En la primera, `placas` recibió un sondeo y contestó. En la segunda, asteriscos desde el salto 3: solo se puede decir que no volvió ningún aviso. `mandar` muestra que contesta `ping`.
- **Paso 6.** Por ejemplo: cuánto tarda cada aviso, un router que limita cuántos manda, y el comienzo del paquete original adentro del aviso.
- **Paso 7.** `datos=` es `-s`, `df=si` es `-M do` y `ttl=` es `-t`.

## 5. El informe del observatorio

**Punto por punto.**

1. **Sostenido, para paquetes chicos.** Una respuesta prueba los dos viajes entre esas dos direcciones, con 84 bytes. No dice nada de los grandes.
2. **No se sigue.** Los saltos 3 y 4 contestan, y según el plano `r2` es el único camino: reenvía. Lo que falta son sus avisos. Es una pista para el punto 4.
3. **No se sigue.** El aviso le llegó a la **sala**, y ajusta lo que manda la sala. Las fotos las manda la **cúpula**, que no recibió nada.
4. **Al revés.** 1400 + 28 = 1428, y el enlace entre `r2` y `r1` admite 1420. En ese sentido hay el mismo límite. Lo que no hay es aviso. El silencio no prueba que el tamaño esté bien, y nada señala a la cámara.

**El recorrido de una foto.** La cúpula manda paquetes de 1500 con DF. `r3` los pasa: sus dos enlaces son de 1500. `r2` tiene que mandarlos por el enlace de 1420 y **los descarta**. Tendría que avisarle a `172.22.2.40`: tipo 3, código 4, MTU 1420. Ese aviso no llega, y la cúpula sigue mandando del mismo tamaño.

**La cuenta.** 1420 − 20 − 8 = **1392** bytes de datos.

**Un cambio que lo arregla.** Cualquiera de estos sirve:

| Cambio | Prueba, de `cupula` a `sala` y con DF |
| --- | --- |
| Que `r2` mande sus avisos de tamaño | Con 1400 aparece un aviso de `10.40.0.5`, MTU 1420. Con 1392, contesta |
| Bajar a 1420 el MTU de la interfaz de `cupula` | Con 1393, error de su propio sistema. Con 1392, contesta |
| Subir a 1500 el MTU del enlace entre `r1` y `r2`, en las dos puntas | Con 1472, contesta. Solo si ese enlace de verdad lo admite |

El primero ataca la causa y sirve para cualquier equipo. El segundo arregla solo la cúpula. Mandar sin DF esconde el problema y no sirve en IPv6.

**La prueba que vale** no es solo ver el aviso: un paquete de 1420 tiene que llegar, y después una foto entera.

**En el archivo**, el primer cambio es borrar la línea `calla` de `r2`.

**Qué me haría cambiar de idea.** Que un `ping` de la cúpula con 1393 bytes de datos y DF contestara: entonces el límite no está donde dice el plano. O que una foto transferida en paquetes de 1420 también se quedara quieta: ahí habría algo más.

**Lo que no se puede saber con estos datos.** Dónde se pierde el aviso: que `r2` no los mande explica también los asteriscos, y es la hipótesis más simple, pero un filtro en `r3` también taparía el de la cúpula. Lo separa una captura en `r2`, en la interfaz `10.40.0.5`. Tampoco se sabe por qué `r2` no avisa, ni si la cámara tiene además otra falla.

> **Fuente:** los avisos, de [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html) y de los §§4.3.2.7, 4.3.2.8, 5.2.7.1 y 5.3.1 de [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html). Las opciones de `ping`, de [ping(8)](https://man7.org/linux/man-pages/man8/ping.8.html), y la salida de `tracepath`, de [tracepath(8)](https://man7.org/linux/man-pages/man8/tracepath.8.html). `rp_filter`, de la [documentación del kernel de Linux](https://docs.kernel.org/networking/ip-sysctl.html). Que el origen parte según el MTU que recuerda, del [código de Linux 6.12](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/ip_output.c). Todo eso solo se enlaza. El resto es propio.
