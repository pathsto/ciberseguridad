# Solución: las notas de la utilería

Las equivocadas son la **2**, la **5** y la **9**. Las pruebas se corrieron con SQLite 3.51.0, cada una sobre una copia nueva de `ejemplo.db`.

## Las tres equivocadas

**2. En un `UPDATE`, `RETURNING` da los valores nuevos.** Devuelve el balde con caja 2, que es donde quedó. La caja de antes, la 3, no está en esa salida ni en la base. **Prueba mínima:** correr el `UPDATE` de la nota 1 y leer la fila 4: `4 balde Luna 2 2`. El 3 aparece recién al comparar con la copia. **Qué hacía falta:** preguntar de qué momento son los valores.

**5. El cambio se hizo, y por eso el `SELECT` da vacío.** La condición busca la caja 3, y las filas que estaban ahí pasaron a la 5. En `ejemplo.db` son dos, el balde de Luna y el aro. **Prueba mínima:** después del `UPDATE`, `SELECT * FROM utileria WHERE caja = 5;` muestra la 4 y la 5. O agregarle `RETURNING *` al cambio: devuelve dos filas. **Qué hacía falta:** ver que el `SET` cambia la misma columna que mira el `WHERE`.

**9. La soga queda.** Su cantidad es NULL, «no se sabe». Preguntar si algo que no se sabe es distinto de 1 no da verdadero: da NULL. Y `DELETE` borra solo donde la condición es verdadera: «Rows for which the expression is false or NULL are retained». **Prueba mínima:** `INSERT INTO utileria (objeto, obra, caja) VALUES ('soga', 'Circo', 4);` y después ese `DELETE` con `RETURNING *`. Devuelve tres filas, 1, 4 y 5, y la soga sigue en la tabla. **Qué hacía falta:** un `SELECT` con la misma condición. La soga no iba a estar en la lista.

## Las correctas que se les parecen

- **3** es correcta y se parece a la 2: las dos usan `RETURNING` para volver atrás. En un `DELETE` los valores son los de antes, y con `*` están todas las columnas.
- **4** es correcta y se parece a la 5: las dos terminan sin mostrar filas. En la 4, `RETURNING` cuenta lo que hizo el propio cambio, y fue cero. En la 5, el vacío es de otra pregunta, hecha después.
- **1** es correcta: la luna de tela ya estaba en la caja 2.
- **6** es correcta: la cantidad pasa de 4 a 5 y de 5 a 6. Cada vez se toca una fila, y ese número no avisa que ya se había corrido.
- **7** es correcta: son la 4 y la 5. Vale mientras nadie cambie la tabla en el medio.
- **8** es correcta: en la copia ese objeto no existe, así que no puede aparecer como algo que estaba.

La **5** es la que más conviene recordar. Quien la cree vuelve a correr el cambio, o prueba con otro, sobre algo que ya estaba bien.

> **Fuente:** la cita en inglés, del §1 de [DELETE](https://www.sqlite.org/lang_delete.html), del proyecto SQLite, de [dominio público](https://www.sqlite.org/copyright.html). El caso y las salidas son propios.
