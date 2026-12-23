# Las notas de la veterinaria

Caso ficticio. Quien arregló la notebook de recepción dejó estas notas para la próxima persona. La red es la de `redes/veterinaria.txt`: `10.40.0.0/24`, con el router en `10.40.0.1` y el servidor, `10.40.0.2`, que reparte las direcciones y contesta los nombres. `recepcion` recibe `10.40.0.114` por 8 horas. Turnos es `10.40.7.20` y está en otra red. No hay filtros. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando o una corrida de `dhcp.py`, qué esperás que dé y, si lo corriste, qué dio. Para las correctas, escribí qué la sostiene.

> **Notas para mantener la red**
>
> 1. El DISCOVER va a todos porque `recepcion` no sabe quién reparte las direcciones. El router no lo pasa a otra red: para usar un servidor de otra red hace falta un equipo que lo reenvíe.
> 2. Si se entrega la máscara `255.255.0.0`, `recepcion` no llega a nada fuera del local, porque nunca usa el router.
> 3. Que `recepcion` imprima prueba que su dirección sirve en esta red. No dice nada del router que recibió.
> 4. El servidor es `dnsmasq` y no corre en el router. Si nadie le escribe la opción del router, entrega su propia dirección, y quien la reciba no sale de esta red.
> 5. Con un servidor DNS equivocado, `recepcion` puede llegar a turnos si se escribe `10.40.7.20`, aunque el nombre falle.
> 6. Si a las 4 horas el servidor no contesta el pedido de renovación, `recepcion` se queda sin dirección y vuelve a empezar con un DISCOVER.
> 7. Una captura en `recepcion` que muestra solo un REQUEST y un ACK puede ser de un pedido completo: el equipo recordaba su dirección, o la estaba renovando.
> 8. Si `recepcion` muestra `169.254.20.5`, no obtuvo su configuración. Con ese dato solo no se sabe si el servidor está apagado, si no le llegó el pedido o si no le quedan direcciones.
> 9. Para arreglar un router mal entregado alcanza con corregirlo en el servidor: `recepcion` lo empieza a usar en ese momento.

La próxima persona va a trabajar con estas notas: lo que no corrijas, lo va a creer.
