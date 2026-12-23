# Medio traslado

## Dos cambios que son uno solo

Caso ficticio. Un taller que restaura calesitas tiene dos sedes, el galpón y la plaza. Para tallar los caballos usa gubias, y cada sede las cuelga de los ganchos de un tablero. Cuántas hay en cada lugar está en una **base de datos**: acá, un archivo con tablas que maneja un programa llamado SQLite.

La tabla se llama `sedes` y tiene una fila por sede. Así se ve en la consola de SQLite, donde se escriben instrucciones en un lenguaje llamado SQL. `SELECT` pide datos sin cambiarlos:

```text
sqlite> SELECT sede, gubias FROM sedes;
galpon|20
plaza|10
```

Hay que mandar 4 gubias del galpón a la plaza. Son dos `UPDATE`, la instrucción que cambia filas que ya existen. `SET` dice qué columna cambia y con qué valor, y `WHERE`, en qué filas:

```sql
UPDATE sedes SET gubias = gubias - 4 WHERE sede = 'galpon';
UPDATE sedes SET gubias = gubias + 4 WHERE sede = 'plaza';
```

Un programa corre el primero y se cierra de golpe: alguien lo cortó, se colgó la máquina, da igual. Al volver a mirar:

```text
galpon|16
plaza|10
```

Había 30 gubias y ahora la base dice 26. Ninguna fila tiene un valor imposible y no apareció ningún error. Para el taller, los dos cambios eran una sola cosa, un traslado. Para la base eran dos instrucciones sueltas, y nadie le avisó que iban juntas.

## Decirle a la base que van juntos

Un grupo de instrucciones que se cumple entero o no se cumple es una **transacción** (*transaction*). Se escribe con tres palabras:

- `BEGIN` la abre.
- `COMMIT` la cierra y guarda todos sus cambios.
- `ROLLBACK` la cierra y deshace todos sus cambios.

```sql
BEGIN;
UPDATE sedes SET gubias = gubias - 4 WHERE sede = 'galpon';
UPDATE sedes SET gubias = gubias + 4 WHERE sede = 'plaza';
COMMIT;
```

Si no escribís `BEGIN`, igual hay transacciones: SQLite abre una para cada instrucción y la guarda apenas termina. Por eso el primer `UPDATE` quedó guardado solo. PostgreSQL, otro programa de bases de datos, hace lo mismo.

## Un caso resuelto: cortar en cada lugar

¿Qué queda si el programa se cierra de golpe en cada punto? Empezamos siempre con galpón 20 y plaza 10.

| Se corta después de | Sin `BEGIN` ni `COMMIT` | Con `BEGIN` y `COMMIT` |
| --- | --- | --- |
| `BEGIN` | no corresponde | 20 y 10 |
| el primer `UPDATE` | **16 y 10** | 20 y 10 |
| el segundo `UPDATE` | 16 y 14 | 20 y 10 |
| `COMMIT` | no corresponde | 16 y 14 |

Leé la última columna de arriba abajo. Hay solo dos resultados posibles, lo de antes o el traslado entero, y lo que los separa es el `COMMIT`. En la tercera fila ya habían corrido los dos `UPDATE` y aun así no quedó nada: correr no es guardar.

A que no haya resultados intermedios se le dice que la transacción es **atómica** (*atomic*).

¿Y quién deshace, si el programa ya no está? SQLite. Mientras la transacción está abierta puede guardar, en un archivo al lado de la base que termina en `-journal`, lo que necesita para volver atrás. La próxima vez que alguien abra la base, si hace falta, lo usa. Si después de un corte ves ese archivo, no lo borres ni lo separes de la base.

## Un programa que abre transacciones sin avisar

Algunas herramientas escriben `BEGIN` por vos. El módulo `sqlite3` de Python, si no le decís otra cosa, abre una transacción antes de un `UPDATE`, y después espera que el programa la cierre. Si el programa termina sin hacerlo, el cambio se pierde aunque no haya habido ningún corte.

En la práctica eso taparía lo que queremos ver. Por eso el programa que te damos se conecta con `isolation_level=None`, que le pide a Python que no abra ninguna por su cuenta. Antes de confiar en una herramienta, buscá en su documentación qué hace.

> **Fuente:** el ejemplo de los cambios que van juntos y qué quiere decir que sean atómicos, adaptado del [§3.4 de la documentación de PostgreSQL 17](https://www.postgresql.org/docs/17/tutorial-transactions.html), de The PostgreSQL Global Development Group, [licencia PostgreSQL](https://www.postgresql.org/about/licence/); cambios: otro caso, resumen y la tabla de cortes. Las transacciones automáticas de SQLite, del §2 de [Transaction](https://www.sqlite.org/lang_transaction.html), y el archivo `-journal`, de los §§3.5 y 4.2 de [Atomic Commit In SQLite](https://www.sqlite.org/atomiccommit.html); los dos son de dominio público. Qué hace el módulo de Python, de su [documentación](https://docs.python.org/es/3/library/sqlite3.html), que solo se enlaza. El caso es propio, y los números son salidas reales del laboratorio de esta clase.
