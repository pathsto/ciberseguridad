# Las notas de Tomás

Caso ficticio. Tomás terminó de armar la red de la escuela de música y dejó estas notas para quien la mantenga. Están ordenadas y suenan seguras. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: una cuenta a mano o una línea de Python, con lo que esperás que dé. Para las correctas, escribí qué la sostiene.

> **Notas para mantener la red**
>
> 1. Con /26, `192.168.40.130` y `192.168.40.180` están en la misma red, porque las dos caen entre `.128` y `.191`.
> 2. Con /22, `10.4.8.20` y `10.4.11.20` están en redes distintas, porque cambia el tercer número.
> 3. Una red /27 tiene 32 direcciones, pero con el router puesto quedan 29 para los equipos.
> 4. A un equipo se le puede dar `10.4.9.255/22`, aunque termine en 255: no es la dirección de broadcast de su red.
> 5. Si la computadora concluye que la impresora está en su red, la impresora concluye lo mismo de la computadora.
> 6. Dos equipos con prefijos distintos pueden entregarse los paquetes directo en los dos sentidos: es el caso de `10.4.1.5/24` y `10.4.1.9/28`.
> 7. Si en un bloque quedan libres las direcciones de `.96` a `.159` y ninguna otra, ahí entra una red /26.
> 8. Un reparto que deja huecos entre las redes puede ser tan válido como uno que las pone una al lado de la otra.
> 9. Que dos equipos estén enchufados al mismo switch no alcanza para que se entreguen los paquetes directo.

Quien reciba estas notas va a sumar equipos siguiéndolas al pie de la letra.
