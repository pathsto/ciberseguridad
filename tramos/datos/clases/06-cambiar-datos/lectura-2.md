# Tres preguntas y tres respuestas

## Tocar no es cambiar

Volvemos a la utilería como estaba al principio. Otro pedido: «Todo lo de Luna va a la caja 2».

```text
sqlite> SELECT * FROM utileria WHERE obra = 'Luna';
id  objeto        obra  caja  cantidad
--  ------------  ----  ----  --------
3   luna de tela  Luna  2     1
4   balde         Luna  3     2
sqlite> UPDATE utileria SET caja = 2 WHERE obra = 'Luna' RETURNING *;
id  objeto        obra  caja  cantidad
--  ------------  ----  ----  --------
3   luna de tela  Luna  2     1
4   balde         Luna  2     2
```

El `SELECT` mostró dos filas y `RETURNING` devolvió dos. Coincide. ¿Cuántas quedaron distintas? Una. La luna de tela ya estaba en la caja 2: el `UPDATE` la tocó y le escribió el mismo valor.

`RETURNING` no lo dice. En un `UPDATE` muestra los valores **nuevos**, así que en su salida no se ve cuál era la caja del balde. Ese dato, la 3, ya no está en la base.

## La copia de antes

Para saberlo hace falta una copia hecha **antes** del cambio. SQLite guarda toda la base en un archivo. Si nadie la está usando, alcanza con copiarlo.

Con la base cambiada abierta, `ATTACH` suma la copia y le pone un nombre, acá `original`. A partir de ahí hay dos tablas `utileria`: `main.utileria`, la de la base que abriste, y `original.utileria`.

```text
sqlite> ATTACH 'trabajo/ejemplo.db' AS original;
sqlite> SELECT * FROM original.utileria EXCEPT SELECT * FROM main.utileria;
id  objeto  obra  caja  cantidad
--  ------  ----  ----  --------
4   balde   Luna  3     2
sqlite> SELECT * FROM main.utileria EXCEPT SELECT * FROM original.utileria;
id  objeto  obra  caja  cantidad
--  ------  ----  ----  --------
4   balde   Luna  2     2
```

`EXCEPT` es la diferencia de conjuntos: las filas del primer `SELECT` que no están, iguales en todas sus columnas, en el segundo. Si hay filas repetidas, muestra una sola; acá no pasa, porque cada una tiene su `id`. Se pregunta en los dos sentidos:

- **Original menos la de ahora:** cómo eran las filas que cambiaron o salieron.
- **La de ahora menos original:** cómo quedaron las que cambiaron o entraron.

Una fila que cambió aparece en las dos. Una que salió, solo en la primera. Una que entró, solo en la segunda. La luna de tela no aparece en ninguna.

## Cada comprobación contesta una pregunta

| Comprobación | Pregunta que contesta | Lo que no dice |
| --- | --- | --- |
| `SELECT` con la misma condición, antes | ¿Qué filas voy a tocar? | Si el pedido hablaba de esas |
| `RETURNING` | ¿Qué filas tocó, y con qué valores quedaron? | Qué valor tenían, si fue un `UPDATE` |
| `EXCEPT` contra la copia | ¿Qué quedó distinto de antes? | Quién lo cambió ni con qué instrucción |

Que dos números coincidan ayuda, pero no alcanza. Si el pedido nombra tres objetos y tu condición encuentra otros tres, da 3 y 3. Por eso se miran **las filas**, con su `id`, y se comparan con el pedido. El orden no importa: SQLite no promete en qué orden salen las de `RETURNING`.

## Repetir el SELECT no sirve siempre

Sobre la misma base, con el balde ya en la caja 2, llega otro pedido: «Lo que está en la caja 3 pasa a la 5». Después del cambio, alguien repite su `SELECT` para ver cómo quedó:

```text
sqlite> UPDATE utileria SET caja = 5 WHERE caja = 3 RETURNING *;
id  objeto  obra   caja  cantidad
--  ------  -----  ----  --------
5   aro     Circo  5     4
sqlite> SELECT * FROM utileria WHERE caja = 3;
sqlite>
```

Vacío, y el cambio salió bien. La condición buscaba la caja 3 y el aro ya no está ahí. Cuando el `SET` cambia la misma columna que mira el `WHERE`, el `SELECT` de antes deja de encontrar lo que se cambió.

De acá sale otra regla: el `SELECT` se corre **justo antes de cada cambio**. Uno hecho al principio de la tarde describe una tabla que tus propios cambios ya modificaron.

## Para completar

Mismo inventario del principio. Pedido: «Lo de Circo va a la caja 4». Completá los tres números y qué fila explica la diferencia:

```text
SELECT * FROM utileria WHERE obra = 'Circo';                          … filas
UPDATE utileria SET caja = 4 WHERE obra = 'Circo' RETURNING *;        … filas
SELECT * FROM original.utileria EXCEPT SELECT * FROM main.utileria;   … filas
```

> **Fuente:** que `RETURNING` da los valores nuevos en un `UPDATE` y los anteriores en un `DELETE`, y que el orden de sus filas es arbitrario, de los §§2 y 3 de [RETURNING](https://www.sqlite.org/lang_returning.html); `EXCEPT`, de «Compound Select Statements» en [SELECT](https://www.sqlite.org/lang_select.html); los nombres `main` y `original`, de [ATTACH DATABASE](https://www.sqlite.org/lang_attach.html). Los tres son del proyecto SQLite, de [dominio público](https://www.sqlite.org/copyright.html); cambios: resumen, traducción y ejemplos propios. Las salidas son de SQLite 3.51.0.
