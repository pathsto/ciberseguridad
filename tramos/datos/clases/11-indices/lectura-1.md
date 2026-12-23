# Leer todo o ir al lugar

## Ocho pasadas

Caso ficticio. Un teleférico de montaña anota cada pasada por sus molinetes en una tabla. Estas son las primeras ocho:

| id | momento | molinete | pase | resultado |
| --- | --- | --- | --- | --- |
| 1 | 09:02 | M03 | P07 | paso |
| 2 | 09:05 | M01 | P02 | paso |
| 3 | 09:05 | M03 | P05 | rechazado |
| 4 | 09:11 | M02 | P02 | paso |
| 5 | 09:20 | M01 | P07 | paso |
| 6 | 09:31 | M03 | P02 | rechazado |
| 7 | 09:40 | M02 | P01 | paso |
| 8 | 09:08 | M12 | P07 | paso |

La fila 8 no está mal: el molinete M12 se quedó sin red y mandó su pasada más tarde. El `id` cuenta el orden de **llegada** a la base, no la hora.

Una consulta en SQL pide filas y columnas de una tabla. Esta pide tres columnas de las filas del pase P07:

```sql
SELECT id, momento, molinete FROM mini WHERE pase = 'P07';
```

`mini` es el nombre de la tabla, y `WHERE` pone la condición que tiene que cumplir cada fila. La consola de SQLite, el programa donde se escriben las consultas, contesta así:

```text
1|09:02|M03
5|09:20|M01
8|09:08|M12
```

¿Cuántas filas tuvo que mirar? Las ocho. Las encontró en los lugares 1, 5 y 8, pero ninguna fila avisa dónde está la próxima. Para poder decir «son estas tres» hay que llegar al final. Eso es un **recorrido completo** (*full table scan*). Con ocho filas no se nota. Con trescientas mil, se leen trescientas mil para devolver un puñado.

## Una lista ordenada al lado

Un **índice** (*index*) es otra lista, guardada en la misma base y **ordenada** por la columna que elijas. Cada renglón lleva el valor y el `id` de la fila de donde salió. Se crea así:

```sql
CREATE INDEX mini_pase ON mini (pase);
```

| pase | id |
| --- | --- |
| P01 | 7 |
| P02 | 2 |
| P02 | 4 |
| P02 | 6 |
| P05 | 3 |
| P07 | 1 |
| P07 | 5 |
| P07 | 8 |

Ahora la búsqueda de P07 cambia:

1. **Ir al lugar.** Como la lista está ordenada, se mira por el medio y se descarta una mitad. Se repite con lo que queda. Eso es una búsqueda binaria (*binary search*). Partiendo al medio, ocho renglones se reducen a uno en tres pasos; trescientos mil, en diecinueve como mucho.
2. **Leer mientras coincida.** Los P07 están todos juntos. Cuando aparece otro valor, o se termina la lista, no puede haber más.
3. **Volver a la tabla.** El índice no tiene el molinete. Con cada `id` se busca la fila completa.

El tercer paso también es rápido, y por la misma razón: la tabla se guarda ordenada por `id`, que es su clave primaria (`INTEGER PRIMARY KEY`). Por eso una consulta con `WHERE id = 5` **ya busca, sin crear ningún índice**.

## Preguntarle a SQLite qué va a hacer

No hace falta adivinar. `EXPLAIN QUERY PLAN` delante de una consulta muestra el **plan**, la forma en que SQLite la va a resolver, y no devuelve sus filas:

```sql
EXPLAIN QUERY PLAN SELECT id, momento, molinete FROM mini WHERE pase = 'P07';
```

Sin el índice, y después con el índice:

```text
QUERY PLAN
`--SCAN mini
```

```text
QUERY PLAN
`--SEARCH mini USING INDEX mini_pase (pase=?)
```

La que decide es la primera palabra:

- **SCAN**: recorre todo.
- **SEARCH**: va a una parte, y entre paréntesis dice qué condición usó para llegar. El `?` ocupa el lugar del valor.

La consulta por `id = 5` da `SEARCH mini USING INTEGER PRIMARY KEY (rowid=?)`: busca en la propia tabla. `rowid` es el nombre que SQLite le da por dentro a ese número.

El resto del texto cambia entre versiones, y la documentación avisa que no hay que depender de él. Compará **SCAN y SEARCH**, no la línea entera.

> **Fuente:** adaptado de los §§1.1 a 1.4 de [Query Planning](https://www.sqlite.org/queryplanner.html) y de los §§1 y 1.1 de [EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html), del proyecto SQLite, de [dominio público](https://www.sqlite.org/copyright.html). Cambios: traducción, resumen y otro ejemplo. La tabla y sus salidas son propias: están en `mini.sql`, en el laboratorio, y se corrieron con SQLite 3.51.0 y 3.53.4.
