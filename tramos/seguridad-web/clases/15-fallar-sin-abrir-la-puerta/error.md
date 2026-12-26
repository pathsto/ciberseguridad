# Las notas para quien siga

Caso ficticio. Alguien arregló el taller como en la práctica. `puede_ver` pregunta primero si la cuenta coordina, si la reparación es suya o si la repara, y recién después lee la lista de autorizadas. Terminar una reparación usa `with con:`. La página de error es general, con referencia, y el registro lleva una línea JSON por evento. Después dejó estas notas. **Tres de las nueve están equivocadas.**

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué harías o correrías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas para quien siga**
>
> 1. `puede_ver` atrapa cualquier excepción. En otra función sería demasiado; acá, falle lo que falle al leer la lista, la respuesta es la misma, y queda anotada.
> 2. El evento `hecho` de terminar se escribe después del `with con:`. Si alguien lo sube antes, el registro puede contar como hecha una reparación que se deshizo.
> 3. La prueba que mira cómo quedó la reparación 3 se puede borrar: ya hay otra que mira que salga la página de error, y si esa página sale, la operación se deshizo.
> 4. La referencia se puede dictar por teléfono. No dice qué falló, y para encontrar el evento hay que poder leer el registro.
> 5. No hizo falta prohibir los saltos de línea en el nombre. En JSON quedan escritos como `\n`, y el evento sigue ocupando un renglón.
> 6. Cuando un ingreso falla con el nombre `bruno`, el registro ya dice quién fue: está en `objeto`. Por eso `actor` puede quedar en `null`.
> 7. En los errores se puede sumar el mensaje de la excepción. Lo escriben Python o la base, así que no trae datos de nadie.
> 8. Con la lista de la 4 vacía, Bruno y Tomás la siguen viendo, y Ana no. Para ellos dos no hace falta leer la lista.
> 9. El 404 que recibe Ana cuando pide la 4 no trae referencia, y no hace falta agregarla: es una respuesta prevista. El pedido negado queda en el registro.

Con estas notas, otra persona va a escribir la función que cobra una reparación.
