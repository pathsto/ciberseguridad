# Cerrar también lleva pasos

## Cada lado cierra lo suyo

Una conexión son dos cuentas, una por sentido, y cada una se cierra aparte. Cuando el estudio llama a `close`, su kernel manda un **FIN**: «no voy a mandar más». La fonoteca todavía puede tener algo para decir. Seguimos con el caso de la primera lectura:

| n | De | Tipo | `seq` | `ack` | Estudio queda en | Fonoteca queda en |
| --- | --- | --- | --- | --- | --- | --- |
| 8 | estudio | FIN+ACK | 1010 | 5011 | `FIN-WAIT-1` | `CLOSE-WAIT` |
| 9 | fonoteca | ACK | 5011 | 1011 | `FIN-WAIT-2` | `CLOSE-WAIT` |
| 10 | fonoteca | FIN+ACK | 5011 | 1011 | `TIME-WAIT` | `LAST-ACK` |
| 11 | estudio | ACK | 1011 | 5012 | `TIME-WAIT` | nada |

**El FIN también ocupa un número.** El estudio lo manda con `seq 1010` y la fonoteca confirma con 1011. A veces los segmentos 9 y 10 viajan en uno solo: la cuenta es la misma.

Entre el 9 y el 10 puede pasar un milisegundo o una semana. El 9 lo manda el kernel de la fonoteca, solo. **El 10 sale cuando el programa de la fonoteca cierra**, y nadie más puede decidirlo.

## Cómo se entera el programa

`recv` devuelve cero bytes, `b""` en Python. No es un error ni un mensaje vacío: quiere decir que el otro lado terminó de mandar y ya leíste todo. A partir de ahí le toca a tu programa cerrar.

## `TIME-WAIT`: la espera de quien cerró primero

En un cierre como este, el que manda el primer FIN manda también el último ACK. Y no puede saber si ese ACK llegó. Por eso su kernel guarda la conexión un rato más, en `TIME-WAIT`, aunque el programa ya haya terminado. Sirve para dos cosas:

- **Contestar otra vez** si el último ACK se perdió y el otro lado repite su FIN.
- **Dejar que se extingan los segmentos demorados**, para que ninguno caiga en una conexión nueva con las mismas direcciones y puertos.

¿Y si los dos cierran a la vez? Los dos FIN se cruzan en el camino. Cada lado confirma el FIN del otro y ninguno sabe si su último ACK llegó: entonces **los dos** quedan en `TIME-WAIT`.

En Linux dura unos 60 segundos. Es normal y se va sola. Un cliente que abre tres conexiones por segundo, y cierra primero, tiene siempre unas 180 en `TIME-WAIT`, y no pierde nada.

Tiene una consecuencia molesta. Si el que cerró primero fue el **servidor**, el `TIME-WAIT` queda de su lado, con **su** puerto. Si en ese minuto lo reiniciás, `bind` falla: `Address already in use`. El arreglo es que el servidor pida **siempre** `SO_REUSEADDR` antes de `bind`: así se puede volver a usar ese puerto aunque quede un `TIME-WAIT`. En Linux hace falta que la hayan pedido los dos, el programa que dejó esa conexión y el que arranca ahora. Agregarla después de la primera falla no salva ese reinicio: hay que esperar.

## `CLOSE-WAIT`: falta que cierre tu programa

`CLOSE-WAIT` está del otro lado: del que **recibió** el FIN. Quiere decir que el otro ya cerró y que tu kernel espera que **tu programa** llame a `close`. No tiene plazo: puede durar lo que dure el proceso.

Una conexión en `CLOSE-WAIT` por un instante es normal. Muchas, que no bajan, son una falla del programa que corre **en ese mismo equipo**. Cada una ocupa un descriptor, como un archivo abierto que nadie cierra, y el proceso tiene un máximo. Cuando lo alcanza, no puede aceptar más clientes. Reiniciar el programa las borra, y vuelven a juntarse: el arreglo es cerrar en todos los caminos del código, también cuando algo falla.

| | `TIME-WAIT` | `CLOSE-WAIT` |
| --- | --- | --- |
| Quién lo tiene | El que cerró primero, o los dos si cerraron a la vez | El que recibió el cierre |
| Qué espera | Que pase el tiempo | Que cierre su programa |
| Si se acumula | Hay muchas conexiones cortas | Falta un `close` |

## Cerrar de golpe

No todo cierre es ordenado. Si un programa llama a `close` con datos recibidos que no leyó, su kernel manda un RST, para avisar que algo se perdió. El otro lado ve `Connection reset by peer`. Con un RST no hay FIN, ni `CLOSE-WAIT`, ni `TIME-WAIT`: la conexión se borra en el acto.

Lo mismo pasa si un equipo se queda sin luz y vuelve a encender. Ya no recuerda la conexión, y el otro lado no se enteró. Cuando le mande algo, se aplica la regla de antes: un segmento para una conexión que no existe recibe un RST.

## Decidí vos

Caso ficticio. En un comedor escolar, el programa de la caja habla con el del depósito. En el depósito hay 300 conexiones en `CLOSE-WAIT`. En la caja, 40 en `TIME-WAIT`. Alguien propone revisar por qué la caja no cierra.

Antes del chequeo, escribí en cuál de los dos programas buscarías la falla y qué parte de esos números es normal. La lectura no lo resuelve.

## Para llevarte

- El `ack` dice qué byte se espera. Un SYN y un FIN ocupan un número cada uno; un ACK solo, ninguno.
- Que `connect` termine bien lo decide el kernel del otro lado, no su programa.
- Sin filtros en el medio, un rechazo prueba que hubo ida y vuelta. Un silencio no dice ni si el SYN llegó ni si el puerto está abierto.
- `TIME-WAIT` se va solo. `CLOSE-WAIT` se va cuando el programa de ese equipo cierra.

> **Fuente:** los pasos del cierre y sus estados, del §3.6 y las figuras 12 y 13 del [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html); para qué sirve `TIME-WAIT`, de sus §§3.3.2 y 3.4.1 y del §5.2.3 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/tcp.html), de Larry Peterson y Bruce Davie; el RST por datos sin leer, del §3.6.1 del RFC, y el equipo que perdió la memoria, del §3.5.1. Los 60 segundos, de `TCP_TIMEWAIT_LEN` en [include/net/tcp.h](https://github.com/torvalds/linux/blob/v6.12/include/net/tcp.h), versión 6.12. Qué quiere decir recibir cero bytes, de la [guía de sockets](https://docs.python.org/es/3/howto/sockets.html) de Python. `SO_REUSEADDR`, del último ejemplo de la [documentación de socket](https://docs.python.org/es/3/library/socket.html#example); que la tengan que pedir los dos, de `inet_bind_conflict` en [inet_connection_sock.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/inet_connection_sock.c), y lo comprobamos en la práctica. Solo se enlazan. El caso y las tablas son propios; los números los comprobó `tcp.py`.
