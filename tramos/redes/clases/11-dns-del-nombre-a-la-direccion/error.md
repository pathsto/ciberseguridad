# La guía de nombres de la cooperativa

Caso ficticio. Quien administraba los nombres de la cooperativa le dejó esta guía a la próxima persona. La red es la de `redes/bicis.txt`: la raíz, `ns-test` y `ns-bicis`, que tiene `turnos.bicis.test` con TTL 300. El SOA de `bicis.test.` tiene TTL 600 y `MINIMUM` 120. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: una corrida de `nombres.py`, qué esperás que dé y, si la corriste, qué dio. Para las correctas, escribí qué la sostiene.

> **Guía para mantener los nombres**
>
> 1. Un resolver que recién arranca puede llegar a `turnos.bicis.test` si conoce de antemano la dirección de un servidor raíz. Las otras dos que necesita las aprende en el camino.
> 2. Si le preguntan por `turnos.bicis.test`, `ns-test` contesta con el nombre y la dirección de otro servidor. No es una falla, aunque no haya dado la dirección que le pedían.
> 3. Al cambiar un registro en `ns-bicis`, el servidor les avisa a los resolvers que lo tienen guardado; por eso tarda.
> 4. Dos personas pueden recibir direcciones distintas para `turnos.bicis.test` en el mismo momento sin que ningún servidor esté fallando.
> 5. Si el registro tiene TTL 3600, basta con bajarlo a 60 junto con el cambio de dirección: un minuto después nadie usa la vieja.
> 6. Si el registro tiene TTL 3600, lo bajamos a 60 a las 15:30 y cambiamos la dirección a las 17:00, a las 17:01 ningún resolver que respete el TTL usa la vieja.
> 7. Que `turnos.bicis.test` no tenga registros `AAAA` no impide que un programa se conecte por IPv4.
> 8. Si un socio recibe SERVFAIL por `fichas.bicis.test`, ese nombre falta en nuestra zona: hay que crearlo.
> 9. Si alguien probó un nombre un minuto antes de que lo creáramos, su resolver puede seguir diciéndole que no existe durante un minuto más, aunque el registro esté bien.

La próxima persona va a trabajar con esta guía: lo que no corrijas, lo va a creer.
