# El informe de los tres días

Caso ficticio. Alguien preparó este informe con la tabla y la unión de tu práctica, ya corregidas. Está ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas:** los datos las contradicen o no alcanzan para sostenerlas.

Para cada afirmación, decidí si se sostiene. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** (una fila, un evento o una salida) y **la prueba mínima** que lo muestra: qué consultarías o qué papel mirarías, y qué esperás ver. Para las otras, escribí qué las sostiene.

> **Quién hizo qué en Amancay, del 1 al 3 de diciembre**
>
> 1. El nombre `fichas` llevó a tres identidades distintas: a dos personas en los ingresos, una después de la otra, y al agente en la base.
> 2. `ingresos.log:48` e `ingresos.log:209` los hizo la misma persona, porque la unión les da la misma identidad.
> 3. `ingresos.log:119` se une con Tomás Luna, aunque ocurrió en el mismo segundo en que terminó el período de Rocío Vera.
> 4. `flujos.csv:24` no se une con ningún equipo: a esa hora, según los préstamos, nadie tenía la dirección `10.6.1.20`.
> 5. `ingresos.log:168` e `ingresos.log:169` se unen con el servicio de copias, y no alcanzan para decir que entró dos veces.
> 6. Las 15 identidades son correctas, porque la cuenta de control cierra: 15 más 3 más 2 son los 20 eventos.
> 7. `agente.jsonl:66` es una acción del agente, y no se le puede poner a pedido de quién porque `P-22` ya había terminado.
> 8. `base.csv:64` se une con Rocío Vera: la cuenta `rocio` de la base nunca fue de otra persona.
> 9. La unión no perdió ni repitió eventos: dio 20 filas, con 20 id distintos, y en `eventos` hay 20 sin contar las señales.

Con este informe alguien va a decidir a quién le pide explicaciones.
