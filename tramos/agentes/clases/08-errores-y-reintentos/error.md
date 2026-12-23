# Las notas para quien siga con el programa

Caso ficticio. Alguien va a seguir con el programa de la mesa de ayuda. Recibe tu `mesa.py` y tu `agente.py` **terminados**, como los pide la parte 5, y los casos de `correr.py`. También recibe estas notas, escritas para esta clase. Son ordenadas y suenan seguras. **Tres de las nueve están equivocadas.**

Para cada nota, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías, o qué línea cambiarías, y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas**
>
> 1. Si la mesa rechaza E-9, el programa no insiste: el motivo vuelve al modelo, que puede pedir otro equipo.
> 2. En `muda` y en `perdida`, el primer intento le deja al programa el mismo aviso, aunque en un caso la tarea ya esté creada y en el otro no.
> 3. La clave se puede armar con el equipo y la acción: los casos de `correr.py` van a dejar las mismas tareas que ahora.
> 4. Si el programa se corta después de mandar el pedido, al retomar usa la misma clave, porque la había guardado antes.
> 5. Con `UNIQUE` en la columna, dos pedidos iguales que lleguen sin clave tampoco se cargan dos veces.
> 6. Que el último intento diga «ocupada» no permite asegurar que la tarea no se hizo, si uno de los anteriores terminó en timeout.
> 7. Si después de cuatro timeouts la clave no aparece en la mesa, se le puede decir a la persona que la tarea no se hizo.
> 8. «Ocupada» se podría repetir aunque la mesa no aceptara claves, porque promete que en ese caso no hizo nada.
> 9. El `id` del pedido del modelo, solo, no sirve como clave: los guiones empiezan todos con `"1"`.

Quien reciba el programa va a cambiarlo siguiendo las notas: lo que no corrijas, lo va a hacer.
