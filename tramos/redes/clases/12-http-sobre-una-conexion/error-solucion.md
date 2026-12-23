# Solución: la guía para el programa de precios

Las equivocadas son la **2**, la **6** y la **7**.

## Las tres equivocadas

**2. Una pausa no es un final.** TCP no promete cuándo llegan los bytes. El servidor puede estar armando el trozo siguiente, o la red puede demorarse. **Evidencia:** en la parte 2, `/lista` llega en trozos separados por pausas de dos décimas. Esas son más cortas que medio segundo, pero nada garantiza que lo sean siempre. **Prueba mínima:** `pedir 8012 /lenta`. Pasan tres segundos sin que llegue nada, y la respuesta no terminó: ni siquiera empezó. Otra: cambiar `time.sleep(0.2)` por `time.sleep(1)` en una copia de `servidor.py` y pedir `/lista`; hay más de medio segundo de silencio entre trozo y trozo. **Qué hacía falta:** preguntar qué dato del mensaje dice que terminó.

**6. Un 502 no dice por qué falló el otro lado.** Dice que el intermediario no obtuvo una respuesta válida. La ferretería puede estar apagada, pero también puede haber contestado algo inválido, o el mostrador puede estar preguntando en un puerto equivocado. **Evidencia:** en la parte 4, `/deposito` da 502 mientras la ferretería está andando: el mostrador buscaba en el 8015. **Prueba mínima:** `pedir 8013 /deposito` y enseguida `pedir 8012 /precio`: un 502 y un 200, con el mismo servidor abierto. **Qué hacía falta:** separar lo que sabe quien contestó de lo que supone quien lee.

**7. El 200 viaja antes que el cuerpo.** El servidor escribe la primera línea y después manda el resto, que se puede cortar. **Evidencia y prueba mínima:** `pedir 8012 /cortada` empieza con `HTTP/1.1 200 OK`, anuncia 40 bytes, llegan 19 y `curl` sale con 18. **Qué hacía falta:** preguntar en qué momento se escribe el código.

## Las correctas que se les parecen

- **1** es correcta y se parece a la 2: las dos hablan de cómo llegan los bytes. La 1 no promete nada sobre los tiempos. Es lo que se ve en `pesosHTTP/1.1`.
- **3 y 4** forman un par y son las dos correctas. En la 3, «Caño: 4200 pesos» tiene 16 letras y 17 bytes. En la 4, `10` en hexadecimal es 1 × 16 + 0.
- **5** es correcta y se parece a la 6: en las dos llegó un código de error. El 404 habla del pedido y lo escribe quien contesta; de ahí sí se deduce que el nombre y la conexión anduvieron. No dice nada sobre un tercero.
- **8** es correcta: `curl` usa el 28 para cualquier tiempo agotado. El dato que falta es el tiempo de conexión.
- **9** es correcta: sin otra marca, el final es el cierre, y por eso en esa conexión no puede venir otra respuesta después. Dice «una respuesta 200» porque un 204 o un 304 terminan en la línea vacía.

Los atajos no sirven acá: el par 3 y 4 es de dos correctas, la 7 no tiene pareja, y las equivocadas no son ni las más largas ni las más cortas.
