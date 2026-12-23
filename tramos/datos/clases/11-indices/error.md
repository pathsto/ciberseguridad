# El informe de los índices

Caso ficticio. Quien hizo el cambio en la base del teleférico dejó este informe. La tabla es la de la práctica, `pasadas`, con el índice `pasadas_pase_momento` sobre `(pase, momento)`. Además probó, en una copia, un índice sobre `(resultado)`. Tiene 291 146 filas con `paso` y 8 854 con `rechazado`.

**Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: una consulta, un plan o una cuenta de pasos. Decí qué esperás que dé y, si la corriste, qué dio. Para las correctas, escribí qué la sostiene.

> **Informe**
>
> 1. «Quién pasó entre las 10:00 y las 10:03» sigue dando SCAN. El momento está en el índice, pero solo ordenado dentro de cada pase, así que no hay un lugar adonde ir.
> 2. Contar las pasadas desde septiembre ya no lee todo: su plan dice `SCAN pasadas USING COVERING INDEX pasadas_pase_momento`.
> 3. No hace falta otro índice sobre `(pase)` solo: el de dos columnas ya sirve para buscar por pase.
> 4. Buscar una pasada por su `id` no mejoró con el índice nuevo, porque ya era una búsqueda en la propia tabla antes de crearlo.
> 5. El listado de un pase ahora sale por hora, así que al informe se le puede sacar el `ORDER BY momento`: el índice garantiza ese orden.
> 6. Comparé los dos listados de las cinco consultas, los de antes y los de después, con las líneas ordenadas, y no hubo diferencias. En ellas, el índice no cambió qué filas salen.
> 7. En la copia, buscar las pasadas con `paso` cambió de SCAN a SEARCH. Con ese índice se lee solo una parte chica.
> 8. En esa misma copia, buscar las que dicen `rechazado` sí se ahorra casi toda la tabla: son unas 3 de cada 100.
> 9. Cada pasada nueva se escribe en la tabla y también en el índice. Ese tiempo lo paga quien inserta, no quien consulta.

La próxima persona va a trabajar con este informe: lo que no corrijas, lo va a creer.
