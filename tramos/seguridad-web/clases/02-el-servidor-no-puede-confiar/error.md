# Las notas sobre el arreglo

Caso ficticio. Alguien arregló la ruta que carga reparaciones, como en la práctica, y dejó estas notas. En su versión, el servidor comprueba el tipo, el título, el apellido y la fecha con las reglas de la parte 4, y calcula el costo a partir del tipo. «La aplicación sin reglas» es la del comienzo de la práctica, que guarda todo lo que llega. Las pruebas corren con Python 3.12. **Tres de las nueve notas están equivocadas.**

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué mandarías o correrías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas para quien siga**
>
> 1. Un tipo que no está en la lista se rechaza aunque el pedido no haya salido de nuestra página, porque el servidor compara lo que llega con su propia lista.
> 2. Saqué el campo oculto del formulario. Eso es lo que impide que llegue un costo cambiado.
> 3. Si un envío trae un costo, no se usa: el que se guarda sale del tipo, después de comprobarlo.
> 4. La prueba del envío válido pasa con reglas y sin ellas. No cuida ninguna regla, pero muestra que los pedidos de las pruebas llegan a guardar.
> 5. La fecha `2027-02-30` se rechaza al convertirla, antes de compararla con el día de hoy: está bien escrita y ese día no existe.
> 6. Probé con la fecha de hoy, que entra, y con la de ayer, que no. Con eso queda probado el borde de abajo; el de arriba necesita otros dos envíos.
> 7. El apellido ya pasó la validación cuando llega a la búsqueda, así que ahí se puede pegar en el texto de la consulta.
> 8. Mandé un envío con el tipo mal y la fecha pasada, y contestó 400. Con el código solo no se sabe cuál de las dos reglas lo frenó.
> 9. Escribí la prueba del apellido vacío después del arreglo. También pasa con la aplicación sin reglas, y eso confirma que está bien hecha.

Con estas notas, otra persona va a escribir la búsqueda por apellido y va a cambiar el formulario.
