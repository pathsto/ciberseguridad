# La guía de la clínica

Caso ficticio. Quien arregló la carga de radiografías dejó esta guía para la próxima persona. La red es la de las lecturas, sin ningún filtro: `recepcion` (`192.168.50.20`), `r1` (`192.168.50.1` y `10.5.0.1`), `r2` (`10.5.0.2` y `192.168.60.1`) y `placas` (`192.168.60.30`). El enlace entre los routers tiene MTU 1400 y los demás, 1500. Los routers no tienen ruta por defecto. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando o una corrida de `avisos.py`, qué esperás que dé y, si lo corriste, qué dio. Para las correctas, escribí qué la sostiene.

> **Guía para mantener la red**
>
> 1. Si el aviso *Host unreachable* por `192.168.60.99` viene de `r2`, entonces `r1` tenía una fila que sirvió para llevar el paquete hasta `r2`.
> 2. *Net unreachable* y *Host unreachable* se revisan igual: hay que ir a ver si el equipo de destino está encendido.
> 3. Un paquete que sale de `recepcion` hacia `placas` con TTL 2 no llega: lo descarta `r2`.
> 4. Si un paquete de 1450 bytes con DF llega a `r1` camino a `placas`, `r1` lo descarta y le avisa a quien lo mandó, no a `placas`.
> 5. Si `placas` manda una respuesta grande con DF y `r2` la descarta por su tamaño, el aviso va a `placas`. En `recepcion` no tiene por qué aparecer nada.
> 6. El `ping` con DF más grande que cruza entre los routers es `ping -s 1400`, porque el MTU de ese enlace es 1400.
> 7. Para que nadie use `ping` contra la clínica se puede descartar todo ICMP en `r1`: los programas usan TCP, así que siguen igual.
> 8. Si se pasa la red a IPv6 con los mismos MTU, el `ping` más grande que cruza sin partirse lleva 1352 bytes de datos. Si es más grande, ningún router lo va a partir.
> 9. Si en una traza el salto 1 son tres asteriscos y los saltos 2 y 3 contestan, `r1` está reenviando. Lo que falta son sus avisos.

La próxima persona va a trabajar con esta guía: lo que no corrijas, lo va a creer.
