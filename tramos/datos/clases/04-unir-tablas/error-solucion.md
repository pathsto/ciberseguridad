# Solución: las notas de la agrupación

Las equivocadas son la **3**, la **5** y la **6**. Las pruebas se corrieron con los archivos del laboratorio.

## Las tres equivocadas

**3. Los `NULL` son de los préstamos.** Ese LEFT JOIN conserva entera la tabla de préstamos. Las filas con `NULL` en las columnas del socio son préstamos que no encontraron a nadie: el 4 y el 5. **Evidencia:** en esas filas hay un `id` y un equipo, y ningún nombre. Inés, la única socia sin préstamos, no aparece en ese resultado. **Prueba mínima:** en `ejemplo.db`, `SELECT s.nombre FROM socios AS s LEFT JOIN prestamos AS p ON p.socio = s.numero WHERE p.id IS NULL;` da una fila, Inés. **Qué hacía falta:** preguntarse qué tabla se escribió primero.

**5. Nadia sale dos veces porque tiene dos préstamos.** Cada fila es una pareja, y a Nadia le llegan dos flechas. **Evidencia:** las dos filas tienen `id` distinto, 1 y 3. Además, `numero` es la clave: no puede haber dos filas con el 11. **Prueba mínima:** en `ejemplo.db`, `SELECT * FROM socios WHERE nombre = 'Nadia';` da una sola fila. **Qué hacía falta:** mirar qué cambia entre las dos filas antes de llamarlas repetidas.

**6. El total puede coincidir por casualidad.** Uno que falta y uno que se repite se compensan. **Evidencia:** la unión por nombre de la parte 4 da nueve filas para nueve préstamos, y no están ni el 104 ni el 106. **Prueba mínima:** correr `por-nombre.sql` sobre `agrupacion.db` y mirar la columna `id`. **Qué hacía falta:** sumar los que encontraron y los que no: 9 + 2 no da 9. Uniendo por número sí alcanzaría, porque es la clave y ningún préstamo puede repetirse. La nota dice que vale con cualquier columna, y eso es falso.

## Las correctas que se les parecen

- **1** es correcta: en SQLite son intercambiables.
- **2** es correcta y habla del mismo resultado que la 3. Cada préstamo sale una vez porque ninguno tiene más de una flecha: `numero` no se repite.
- **4** es correcta. `NULL = NULL` no da verdadero, y `ON` pide verdadero.
- **7** es correcta: los socios nuevos no reciben flechas. La aclaración sobre el 19 hace falta: si uno lo llevara, el préstamo 5 encontraría pareja.
- **8** es correcta y se parece a la 6. Un LEFT JOIN no pierde ningún préstamo, así que ahí no hay nada que compense: si sobran filas, alguno se repite. En un INNER JOIN puede faltar uno, y el total solo no lo muestra.
- **9** es correcta. La cuenta mira cuántas parejas hay, no si tienen sentido. En la parte 4, con `DISTINCT` cerraba y no se sabía cuál de los dos Martín era.
