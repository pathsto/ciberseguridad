# Una resolución de referencia

Las salidas son del laboratorio, corrido por su `probar.sh` en Ubuntu 24.04 con Python 3.12.3 y curl 8.5.0. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Un pedido escrito a mano

Un pedido y una respuesta tienen lo mismo en el mismo orden: una primera línea, cabeceras, una línea vacía y un cuerpo que puede faltar. Cambia la primera línea: método, ruta y versión en el pedido; versión, código y un texto en la respuesta.

| Archivo | Contesta | ¿Tarda? | Por qué |
| --- | --- | --- | --- |
| `uno.txt` | 200 | La respuesta no; el cierre, 5 s | El pedido está completo. El servidor deja la conexión abierta por si llega otro |
| `sin-final.txt` | 408, timeout del pedido | 5 s | Falta la línea vacía: el servidor espera más cabeceras hasta cansarse |
| `sin-host.txt` | 400 | No | El pedido terminó, pero le falta una cabecera obligatoria |

Otro servidor puede esperar más tiempo, o cerrar sin mandar un 408. El 400 sin `Host` lo exige el estándar.

Con `uno.txt`, el último byte llegó a los 0,0 segundos y la conexión terminó a los 5,0. El que tenía que darse cuenta es el programa que lee, con `Content-Length: 17`. `enviar.py` no lo hace a propósito: es el programa del sobrino.

**Lo que esto no demuestra:** que todos los servidores acepten este pedido. Muchos piden o esperan otras cabeceras.

## 2. Dos mensajes, una conexión

- `tres.txt` lleva tres líneas vacías: una al final de cada pedido. Las dos primeras son las que separan.
- Las cabezas de las dos primeras respuestas miden 100 bytes: son iguales a la de `uno.txt`, salvo las dos cifras del largo. La primera respuesta termina en 100 + 12 = 112, así que la segunda empieza en el **113**. Esa mide 100 + 17 = 117 y termina en 229, así que la tercera empieza en el **230**. En los dos cortes aparece `HTTP/1.1 200 OK`. Con 229 aparece `sHTTP/1.1 200 OK`: es lo que pasa si se cuentan 16 letras en lugar de 17 bytes.
- El servidor anotó **una** conexión y **tres** pedidos. `curl` muestra lo mismo desde el otro lado: una conexión nueva para la primera dirección y cero para la segunda, porque reutilizó la que tenía.
- En `/lista`, `c` + `a` + `14` son 12 + 10 + 20 = **42 bytes**. `enviar.py` cuenta los 190 que llegaron: 127 de la cabeza, 42 de contenido y 21 de framing. El último byte llegó a los 0,6 segundos, por las tres pausas. Un programa que corta después de una décima en silencio se queda con el primer renglón: 12 de 42 bytes, y sin ningún error a la vista.

**Lo que esto no demuestra:** que los bytes hayan viajado en un solo paquete. Para verlo hace falta una captura.

## 3. Una conexión para separar

La ronda 12 tiene **cinco** respuestas:

| | Línea | Dónde termina |
| --- | --- | --- |
| 1 | `200 101 completo` | 101 bytes después de su línea vacía: en `avisale a Marta.` |
| 2 | `200 10 completo` | 10 bytes: `Cupla: 640` |
| 3 | `204 0 completo` | En la línea vacía: un 204 no tiene cuerpo |
| 4 | `200 30 completo` | En el chunk de tamaño 0. Los tamaños son `a` y `14`: 10 + 20 |
| 5 | `200 32 incompleto` | No termina: `16` y `a` son 22 + 10, y falta el chunk de tamaño 0 |

- La línea `HTTP/1.1 500 Internal Server Error` está **adentro** de la primera. Es texto citado, como si alguien copiara un mensaje en una nota. Lo decide el `Content-Length: 101` que la contiene. Para comprobarlo con `conexion.bin`: la primera cabeza mide 40 bytes, 40 + 101 = 141, y `tail -c +142` empieza justo en `HTTP/1.1 200 OK`.
- La quinta trae sus dos renglones enteros y aun así está incompleta. Sin el chunk de tamaño 0 no se sabe si había un tercero.

En las otras rondas cambian el orden, los textos y el final, y siempre hay cinco respuestas y una citada. La última puede estar cortada por `Content-Length` o por la falta del chunk 0, o estar completa. Si `check.sh` dice «Todo coincide», tu separación es correcta.

## 4. ¿De qué lado está la falla?

| | Se llega hasta | Salida | Contesta | Qué queda descartado |
| --- | --- | --- | --- | --- |
| 1. Sin dirección | Nombre | 6 | Nadie | Nada sobre el servidor: no se le preguntó |
| 2. 8015 `/precio` | Conexión, rechazada | 7 | El kernel de la máquina de destino, no un programa | Que la dirección no lleve a ninguna parte |
| 3. 8014 `/precio` | Conexión, sin respuesta | 28 | Nadie | Que en ese intento se haya abierto la conexión |
| 4. 8012 `/lenta` | Respuesta: conectó y no llegó | 28 | Nadie a tiempo | El nombre y la conexión |
| 5. 8012 `/preciso` | Respuesta, 404 | 0 | La ferretería | El nombre y la conexión. La ruta está mal escrita |
| 6. 8012 `/cortada` | Respuesta, 200 incompleta | 18 | La ferretería | El nombre y la apertura. Llegaron 19 bytes de 40 |
| 7. 8013 `/deposito` | Respuesta, 502 | 0 | El mostrador | Problemas entre vos y el mostrador |
| 8. 8013 `/falla` | Respuesta, 500 | 0 | La ferretería, a través del mostrador | Problemas en las dos conexiones |

- **Las dos con 28:** las filas 3 y 4. Las separa el tiempo de conexión: 0 en la 3, mayor que 0 en la 4. El texto del error también cambia.
- **Las tres con 0:** las filas 5, 7 y 8. A `curl` le contestaron en las tres; las separan el código de estado y quién lo escribió.
- **Los dos 5xx:** en la 7, el mostrador no pudo conectarse al puerto 8015; lo dice su registro, y en el de la ferretería ese pedido no aparece. En la 8, la ferretería anotó `GET /falla -> 500`: el problema es de ella. Las cabeceras `Server` y `Via` coinciden, pero el registro es mejor evidencia.
- **El 200 que engaña:** la 6.
- Una **conexión rechazada** en la fila 2 muestra que del otro lado hay una máquina que contesta. También puede rechazar un filtro puesto en el camino; acá no hay ninguno, porque todo pasa en la misma máquina.
- **Si la fila 1 no dio 6:** con 28 y `Resolving timed out`, el servidor DNS no contestó a tiempo y no hubo intento de conexión. Además, algunos servidores DNS contestan con una dirección propia para nombres que no existen. Entonces `curl` se conectó, o lo intentó, con una máquina que no es tuya, y cualquier respuesta es de ella.

## 5. El informe de Iván

**Dictamen:**

1. **Equivocado.** Un 504 es una respuesta, y llegó entera: 48 bytes de 48. La tablet resolvió el nombre, se conectó con `recepcion` y recibió la contestación (A). El 504 lo escribió `recepcion` y habla del otro lado: su servidor no le contestó a tiempo.
2. **Equivocado.** B sola lo dejaría en pie. Pero apagada no está: D y E se corrieron en ella. Y C muestra que sabe devolver paquetes a `recepcion`: el intento llegó, el rechazo salió de `archivo` y `recepcion` lo recibió.
3. **Correcto.** D: 200, con los 300 bytes anunciados.
4. **Equivocado.** F dio 200 y llegaron 60 bytes de 90: los avisos se cortan. Es otra falla. No pasa por `archivo`, porque `recepcion` contesta esa ruta sola.
5. **Sin sustento.** D y E muestran el programa contestando y aceptando conexiones en todas las direcciones. Reiniciarlo no cambia nada de lo que muestra B.

**Dónde se corta `/hoy`:** entre el intermediario de `recepcion` y el programa de turnos en `archivo`, al abrir la conexión.

**Qué lo explica todo:** algo descarta en silencio lo que va de `recepcion` al puerto 8080 de `archivo`, o lo que vuelve desde ese puerto, y no lo que va al 8099 ni lo que vuelve de ahí. Lo más probable es un filtro, en `archivo` o en el camino.

| Causa | La descarta |
| --- | --- |
| Falla del nombre, o entre la tablet y `recepcion` | A |
| `archivo` apagada | D y E |
| `archivo` sin camino de ida o de vuelta | C |
| Programa de turnos caído | D y E |
| Programa que acepta solo pedidos de su propia máquina | E, porque dice `0.0.0.0`. Además, lo habitual en ese caso es un rechazo |

**La próxima prueba:** mirar en `archivo` qué paquetes llegan al puerto 8080 mientras `recepcion` repite B, con un programa de captura como `tcpdump`. Si el pedido de conexión llega y nadie contesta, lo descarta `archivo`: hay que leer sus reglas de filtrado. Si no llega, se descarta antes. Si llega y `archivo` contesta, lo que se pierde es la vuelta. También sirve repetir B desde otra máquina que esté en la misma red que `archivo`.

**Lo que no se puede saber:** si el filtro está en `archivo` o en el camino, quién lo puso y desde cuándo; por qué se corta `/avisos`.

El error más común es quedarse con la 2. B se parece a «no hay camino», y la prueba que lo desmiente es la C, que parece una falla más.
