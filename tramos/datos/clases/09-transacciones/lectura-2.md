# Un error en el medio no cierra nada

## La base dice que no

En la plaza hay 10 gubias y 15 ganchos. La tabla tiene una **restricción** (*constraint*), una regla que la base hace cumplir en cada fila: no puede haber más gubias que ganchos. Se llama `entran_en_el_tablero`.

Alguien quiere mandar 6. Con 16 no entran, así que la base va a rechazar el segundo `UPDATE`. Esta es la consola, tal como se ve en SQLite 3.51:

```text
sqlite> BEGIN;
sqlite> UPDATE sedes SET gubias = gubias - 6 WHERE sede = 'galpon';
sqlite> UPDATE sedes SET gubias = gubias + 6 WHERE sede = 'plaza';
Runtime error: CHECK constraint failed: entran_en_el_tablero (19)
sqlite> SELECT sede, gubias FROM sedes;
galpon|14
plaza|10
```

Es fácil pensar que el error canceló todo, porque estábamos dentro de una transacción. Mirá el galpón: dice 14. SQLite deshizo **solo la instrucción que falló**. La resta sigue hecha y la transacción sigue abierta, esperando que alguien diga cómo termina.

## Verlo no es tenerlo guardado

Ese 14 lo ve la conexión que lo cambió. Una **conexión** (*connection*) es cada programa o ventana que tiene abierta la base. Si en ese momento otra conexión pregunta, ve 20: el cambio todavía no está guardado.

¿Cómo sabés si la transacción sigue abierta? Una prueba corta es intentar abrir otra:

```text
sqlite> BEGIN;
Runtime error: cannot start a transaction within a transaction
```

Ese error dice que ya hay una. Y si escribís `COMMIT` cuando no hay ninguna, el error es `cannot commit - no transaction is active`.

## Los dos finales

Desde ahí hay dos maneras de cerrar:

```text
sqlite> COMMIT;                          sqlite> ROLLBACK;
sqlite> SELECT sede, gubias FROM sedes;  sqlite> SELECT sede, gubias FROM sedes;
galpon|14                                galpon|20
plaza|10                                 plaza|10
```

`COMMIT` guarda lo que haya, y lo que hay es medio traslado. No revisa si las instrucciones anteriores salieron bien. `ROLLBACK` vuelve a lo de antes del `BEGIN`.

Cerrar la consola sin escribir ninguno de los dos también deshace los cambios. Sirve saberlo, pero es mejor que el programa lo diga: así queda claro qué quiso hacer.

## No todas las bases hacen lo mismo

En PostgreSQL, un error deja la transacción **abortada** (*aborted*): no se puede seguir como si nada, y para recuperar el control hay que volver atrás. En SQLite podés seguir escribiendo instrucciones, y `COMMIT` las guarda. El mismo script puede cuidar los datos en una y dejarlos a medias en la otra.

Hay una regla que sirve en las dos: **si algo falló, `ROLLBACK`**.

## Para completar

Empezamos siempre con galpón 20 y plaza 10, dentro de un `BEGIN`, en SQLite. La primera fila está resuelta. Completá las otras tres:

| Qué pasa | Queda guardado | Por qué |
| --- | --- | --- |
| Se mandan 6, falla el segundo `UPDATE`, `ROLLBACK` | 20 y 10 | `ROLLBACK` deshace también la resta |
| Se mandan 6, falla el segundo `UPDATE`, `COMMIT` | … | … |
| Se mandan 6, falla el segundo `UPDATE`, se cierra la ventana | … | … |
| Se mandan 5, los dos `UPDATE` salen bien, `ROLLBACK` | … | … |

Después decí en cuál de las cuatro la suma deja de dar 30.

> **Fuente:** que por defecto una restricción que falla deshace solo su instrucción y deja la transacción abierta, de «ABORT» en [The ON CONFLICT Clause](https://www.sqlite.org/lang_conflict.html); que cerrar la base deshace la transacción y que no se puede abrir una dentro de otra, del §2 de [Transaction](https://www.sqlite.org/lang_transaction.html), y que otra conexión no ve los cambios sin guardar, del §3.6 de [Atomic Commit In SQLite](https://www.sqlite.org/atomiccommit.html); los tres, del proyecto SQLite, de dominio público. El estado abortado, del [§3.4 de la documentación de PostgreSQL 17](https://www.postgresql.org/docs/17/tutorial-transactions.html), con [licencia PostgreSQL](https://www.postgresql.org/about/licence/). El caso, la tabla y las salidas de la consola son propios; los dos finales se pusieron uno al lado del otro.
