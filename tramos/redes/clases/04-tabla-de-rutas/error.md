# Las notas de la imprenta

Caso ficticio. Quien reparó la red de la imprenta le dejó estas notas a la próxima persona. La red es la de la lectura 2: `caja` (`192.168.10.20`), `r1` (`192.168.10.1` y `10.0.0.1`), `r2` (`10.0.0.2` y `192.168.20.1`) y `plotter` (`192.168.20.30`). Todos los equipos usan Linux. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando o una corrida de `rutas.py`, qué esperás que dé y, si lo corriste, qué dio. Para las correctas, escribí qué la sostiene.

> **Notas para mantener la red**
>
> 1. Si dos filas incluyen a un destino, se usa la del prefijo más largo, aunque figure última en la tabla.
> 2. La ruta por defecto incluye a cualquier dirección IPv4, y se usa solo cuando ninguna otra fila incluye al destino.
> 3. Si la fila más larga lleva a un router apagado, el equipo usa la siguiente que incluya al destino.
> 4. Un `ping` con respuesta de la caja al plotter prueba que la ida y la vuelta entre esas dos direcciones andaban en ese momento. No prueba lo mismo para el resto del taller.
> 5. Si el pedido de la caja llega al plotter, la respuesta tiene camino: vuelve por los routers que trajeron el pedido.
> 6. Sin ruta por defecto, la caja puede seguir hablando con los demás equipos de `192.168.10.0/24`, porque para ellos usa la fila de la red conectada.
> 7. Con `net.ipv4.ip_forward` en 0, `r1` puede contestarle a la caja un `ping` a `192.168.10.1` y no pasar ninguno hacia el taller.
> 8. Para ahorrarse un salto, la caja puede usar `192.168.20.0/24` por `10.0.0.2`, y así le entrega directo a `r2`.
> 9. Si una captura en el plotter muestra que el pedido entra y no sale respuesta, la ida funcionó. Eso solo no alcanza para decir que al plotter le falta una ruta.

La próxima persona va a trabajar con estas notas: lo que no corrijas, lo va a creer.
