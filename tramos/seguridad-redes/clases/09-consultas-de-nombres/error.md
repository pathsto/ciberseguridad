# El parte de la sodería

Caso ficticio. Alguien preparó este parte con los archivos de tu práctica: las consultas, los préstamos, los flujos y las dos series del 18 de noviembre. Está ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas:** la evidencia las contradice o no alcanza para sostenerlas.

Para cada afirmación, decidí si se sostiene. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** (un registro o un campo) y **la prueba mínima** que lo resolvería: qué mirarías y qué esperás ver. Para las otras, escribí qué las sostiene.

> **Qué pasó en la red el 18 de noviembre**
>
> 1. A las 11:20:02 UTC, la dirección `10.7.1.34` era de `reparto`, aunque a la tarde haya sido de `tablet-ventas`.
> 2. `agente` preguntó por `premio-sifones.example`, y el sensor no vio que después se conectara con la dirección que recibió.
> 3. `oficina` también entró a `premio-sifones.example`: su flujo F11 va a la dirección de ese sitio.
> 4. `oficina` hizo dos conexiones con las direcciones de `correo.nube.example` y una sola consulta por ese nombre, y el TTL alcanza para explicarlo.
> 5. `visita` no preguntó por ningún nombre: `10.7.1.51` no figura en las consultas.
> 6. `despacho` intentó conectarse con la dirección de `turnos-camion.example`, y en los flujos no hay una respuesta.
> 7. La ráfaga de nombres que no existen salió de `10.7.1.34` cuando esa dirección era de `tablet-ventas`.
> 8. De `agente` no salió ningún dato por la serie de nombres largos, porque no hay conexiones que salgan de ella.
> 9. Con estos archivos no se puede decir qué persona estaba usando `reparto` a las 11:20 UTC.

Con este parte alguien va a decidir qué equipos revisar y cuáles dejar en paz.
