# Las notas de quien cerró las rutas

Caso ficticio. Alguien arregló el taller como en la práctica y dejó estas notas. En su versión, `autorizar` corre antes de cada pedido, lee el rol de la base y contesta `403` si la ruta no tiene regla o si el rol no está en ella. `EDITABLES` tiene los campos de cada rol, y un campo que no está ahí hace rechazar el pedido con `403`. `matriz.py` se escribió a partir de las reglas del taller. Nadie más tocó el código. **Tres de las nueve notas están equivocadas.**

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué cambiarías o pedirías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas para quien siga**
>
> 1. Si alguien agrega una ruta y no escribe su regla, tampoco la va a poder usar quien coordina.
> 2. Un cliente que manda el pedido de asignar sin abrir la página recibe `403`, y la función `asignar` no se llega a ejecutar.
> 3. Que un cliente no asigne quedó resuelto en la regla de `asignar`. Aunque mañana alguien sume `tecnico_id` a sus campos editables, no va a poder.
> 4. Bruno recibe `404` con la reparación de Alma. Eso no sale de `REGLAS`, que a los clientes les permite editar: sale de la consulta que busca la reparación.
> 5. `matriz.py` y `REGLAS` dicen casi lo mismo. Conviene que la matriz se arme leyendo `REGLAS`: hay una sola tabla que mantener, y si alguien se equivoca en ella las pruebas avisan.
> 6. `guardar` comprueba que el costo sea un número entero de 0 en adelante, y `EDITABLES` decide quién lo pone. Sin la primera, coordinación podría guardar `-5`; sin la segunda, un cliente podría guardar `1`.
> 7. Después de quitarle el rol a Cora, su sesión sigue abierta. Igual no ve los costos, porque en cada pedido se mira el rol que tiene ahora.
> 8. La cookie de sesión va firmada y nadie la puede cambiar. Por eso `autorizar` podría usar el rol guardado ahí y ahorrar una consulta, con el mismo resultado.
> 9. `test_campos` mira la base y no el código de la respuesta. Si mañana se decide ignorar los campos que no están permitidos en lugar de rechazar el pedido, esa prueba sirve sin cambios.

Con estas notas, otra persona va a sumar rutas y campos.
