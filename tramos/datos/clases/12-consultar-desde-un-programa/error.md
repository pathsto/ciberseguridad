# Las notas del programa de préstamos

Caso ficticio. Alguien dejó estas notas para quien siga con el programa de la agrupación de astronomía. Hablan de los programas de esta clase: `abrir` activa las claves foráneas, `registrar_prestamo` hace las dos escrituras en un `with con` y `abrir_solo_lectura` usa `mode=ro`. **Tres de las nueve notas están equivocadas.**

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas para quien siga**
>
> 1. Buscar un apellido que no está devuelve una lista vacía y no un error, así que el programa tiene que preguntar si hay filas antes de usar la primera.
> 2. Buscar un texto vacío no trae a todos los socios: la función compara por igualdad y ninguno tiene ese apellido.
> 3. Si el descuento falla, el préstamo insertado antes se deshace, porque las dos escrituras están en el mismo bloque y la excepción sale de él.
> 4. El `try` puede ir afuera o adentro del `with con`: en los dos casos se atrapa el error y no queda nada a medias.
> 5. Un préstamo para un socio inexistente se rechaza porque `abrir` activa las claves foráneas. Otro programa que abra el mismo archivo sin activarlas podría guardarlo.
> 6. Para que cada persona elija el orden de la lista, alcanza con `ORDER BY ?` y pasar el nombre de la columna como valor.
> 7. Pasar `("Luna")` sin la coma falla, porque Python entrega un texto de cuatro letras y se toman como cuatro valores.
> 8. Probé la conexión del agente con un préstamo para el socio 99. Salió `FOREIGN KEY constraint failed`: queda probado que no puede escribir.
> 9. La función del agente no muestra correos porque su consulta no los pide. Si le diéramos la conexión en lugar de la función, podría leerlos aunque sea de solo lectura.

Con estas notas, alguien va a cambiar el programa sin volver a probarlo todo.
