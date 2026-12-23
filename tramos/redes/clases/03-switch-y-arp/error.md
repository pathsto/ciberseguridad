# Las notas del estudio

Caso ficticio. Quien cuidaba la red del estudio de fotografía le dejó estas notas a la próxima persona. La red es la de la parte 3 de la práctica: `edicion` (`192.168.30.20/24`), `impresora` (`192.168.30.30/24`), `notebook` (`192.168.30.40/24`) y `router` (`192.168.30.1/24`), unidos por un switch. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando o una corrida de `red.py`, qué esperás que dé y, si lo corriste, qué dio. Para las correctas, escribí qué la sostiene.

> **Notas para mantener la red**
>
> 1. El switch arma su tabla con la dirección de origen de las tramas que recibe, no con la de destino.
> 2. Una trama para una dirección que el switch no tiene en su tabla sale por todos los puertos menos aquel por el que entró.
> 3. Un broadcast no le enseña al switch dónde está nadie, porque no va dirigido a un equipo en particular.
> 4. Para mandarle algo a `198.51.100.7`, `edicion` pregunta por ARP quién tiene `192.168.30.1`.
> 5. En la trama que lleva ese paquete, la dirección Ethernet y la IP de destino son las dos del router.
> 6. Si `notebook` pregunta por `router` y la impresora no tenía a `notebook` en su tabla de vecinos, después de esa pregunta sigue sin tenerla.
> 7. Si en `notebook` se ve una pregunta de ARP de `edicion` por la impresora y no se ve la respuesta, no se puede saber desde ahí si la impresora contestó.
> 8. Cuando el switch olvida a la impresora, `edicion` tiene que preguntar otra vez por ARP antes de mandarle algo.
> 9. Si `notebook` pasa a otro puerto sin que el switch se entere y no manda nada, las tramas para ella pueden seguir yendo al puerto viejo hasta que venza la entrada.

La próxima persona va a trabajar con estas notas: lo que no corrijas, lo va a creer.
