# Las notas de la imprenta, ahora con IPv6

Caso ficticio. Quien le sumó IPv6 a la imprenta dejó estas notas para la próxima persona. La red es la de `redes/imprenta.txt`: `caja` en el mostrador, `plotter` en el taller y `r1` en el medio, que en sus dos interfaces anuncia un prefijo. Los equipos usan Linux y en `r1` no hay filtros. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando o una corrida de `red6.py`, qué esperás que dé y, si lo corriste, qué dio. Si el programa no puede mostrarlo, decí qué haría falta. Para las correctas, escribí qué la sostiene.

> **Notas para mantener la red**
>
> 1. `2001:db8:0:0:5:0:0:7` se escribe `2001:db8::5:0:0:7`. Hay dos series de ceros del mismo largo y se reemplaza la primera, así que `2001:db8:0:0:5::7` no es la forma fija, aunque un programa la acepte.
> 2. Si se apaga `r1`, la caja conserva su link-local, porque no la recibió de él.
> 3. Para hacerle `ping` desde `r1` a la link-local del plotter, se le agrega `%eth0`: es la interfaz que el plotter tiene en el taller.
> 4. En la caja, la ruta por defecto de IPv6 apunta a una dirección que empieza con `fe80:`. No hay que corregirla: es la de `r1` en el cable del mostrador.
> 5. Sin IPv4, `plotter.imprenta.test` no abre desde la caja, y eso no prueba que el plotter falle: la caja consulta los nombres en una dirección de IPv4.
> 6. Si en el registro del plotter hay pedidos desde dos globales del mostrador, son de dos equipos: cada interfaz usa una sola.
> 7. Con IPv6, el router de internet no traduce direcciones. Entonces no puede frenar una conexión que empieza afuera, aunque ningún equipo de adentro la haya pedido.
> 8. Una parte final con `ff:fe` en el medio sugiere que se armó con una MAC. Para decir que es la de un equipo hay que comparar también los otros seis bytes, con un bit invertido en el primero.
> 9. No hay que cortar todo ICMPv6 «por las dudas»: sin él, un equipo no puede averiguar la dirección física de un vecino nuevo de su cable, y no tiene a quién entregarle la trama.

La próxima persona va a trabajar con estas notas: lo que no corrijas, lo va a creer.
