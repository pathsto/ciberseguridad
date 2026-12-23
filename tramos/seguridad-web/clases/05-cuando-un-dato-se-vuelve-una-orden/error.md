# Las notas para la próxima función

Caso ficticio. Alguien arregló las cinco funciones del taller, como en la práctica: parámetros para los valores, listas propias para el orden, los campos y los operadores, y una lista de argumentos sin shell y con `--` para el programa de etiquetas. Después dejó estas notas. **Tres de las nueve están equivocadas.**

Decidí si cada una es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué mandarías o correrías y qué esperás ver. Para las correctas, escribí qué la sostiene.

> **Notas para quien siga**
>
> 1. En la consulta del orden sigue habiendo un `+`. Se puede quedar: lo que se pega es un texto de nuestro diccionario, y lo que llega solo elige cuál.
> 2. El `INSERT` que guarda los filtros usaba parámetros desde el principio. Entonces los filtros guardados nunca pudieron cambiar una consulta.
> 3. No hizo falta corregir los filtros guardados antes del arreglo. La consulta que los usa ahora recibe su texto como un valor.
> 4. Se puede borrar la lista de campos del agente: alcanza con mandar también el campo como parámetro, `AND ? < ?`.
> 5. La prueba que busca `Rivas` pasaba también antes del arreglo. Sirve para ver que la búsqueda sigue andando, no que esté cerrada la inyección.
> 6. `D'Ávila` y `x' OR '1'='1` siguen ahora el mismo camino: los dos son valores que se comparan con el apellido. Uno encuentra una fila y el otro, ninguna.
> 7. Si sacás el `--`, el título `--copias=99` no ejecuta otro programa. Cambia cuántas etiquetas hace el nuestro.
> 8. `Pantalla de 6" partida` fallaba y ahora se imprime. No le sacamos la comilla: dejó de haber alguien que la leyera como parte de la orden.
> 9. El `--` quedó de adorno. Con una lista y sin shell, un título ya no puede cambiar lo que hace el programa de etiquetas.

Con estas notas, otra persona va a escribir una función que busca por tipo de reparación y manda el resultado a otro programa.
