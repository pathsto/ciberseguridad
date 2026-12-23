# Que la condición viaje con el cambio

## Decidir con una foto vieja

Un programa que mira y después cambia hace dos cosas separadas: lee «queda uno», decide que alcanza y manda el descuento. Entre la lectura y el descuento puede entrar otra sesión. La decisión se tomó con un número que ya no vale.

Mirar otra vez justo antes de cambiar achica ese hueco, pero no lo cierra. Siempre queda un instante entre las dos órdenes.

Una salida es no separarlas: poner la condición **adentro del `UPDATE`**. Así, la base se fija si alcanza en el mismo momento en que va a cambiar la fila.

## Dos grupos piden cuatro cascos

Hay 6 cascos y cada grupo necesita 4. Las dos ventanas mandan la misma instrucción: descontá 4 del equipo 2, si quedan al menos 4.

```text
--- paso 1, ventana A
A> BEGIN;
BEGIN
--- paso 2, ventana A
A*> UPDATE equipos SET disponibles = disponibles - 4 WHERE id = 2 AND disponibles >= 4;
UPDATE 1
--- paso 3, ventana B
B> BEGIN;
BEGIN
--- paso 4, ventana B
B*> UPDATE equipos SET disponibles = disponibles - 4 WHERE id = 2 AND disponibles >= 4;
(no responde: queda esperando)
--- paso 5, ventana A
A*> COMMIT;
COMMIT
--- paso 5, ventana B: ahora responde
UPDATE 0
--- paso 6, ventana B
B*> SELECT disponibles FROM equipos WHERE id = 2;
 disponibles
-------------
           2
(1 row)
--- paso 7, ventana B
B*> ROLLBACK;
ROLLBACK
```

«(no responde: queda esperando)» quiere decir que esa ventana no contesta. Lo nuevo está en los pasos 4 y 5:

1. **B espera.** Los dos `UPDATE` van a la misma fila. El de A llegó primero y todavía no confirmó, así que la base no sabe con qué número trabajar. La ventana B se queda sin responder hasta que A termine.
2. **B vuelve a mirar.** Cuando A confirma, PostgreSQL toma la fila ya cambiada, con 2 cascos, y revisa **otra vez** la condición. `2 >= 4` es falso: no cambia nada.
3. **`UPDATE 0`.** Ese número dice cuántas filas cambió la instrucción. Cero quiere decir que no alcanzaba.

`UPDATE 0` **no es un error**. No sale ningún aviso, la transacción de B sigue abierta y aceptaría un préstamo a continuación. La base cumplió: no descontó de más. Falta que quien la usa mire ese número y decida: con `UPDATE 1`, anota el préstamo y confirma; con `UPDATE 0`, cancela con `ROLLBACK` y avisa que no queda.

## Completá la razón

Mismo caso, con otro final: en el paso 5, A escribe `ROLLBACK;` en lugar de `COMMIT;`. La fila sigue con 6 cascos. B deja de esperar y su `UPDATE` responde ______, porque ______.

Escribilo antes de seguir. Va al chequeo.

## La restricción, como red

La tabla puede tener además una regla propia, `CHECK (disponibles >= 0)`, que rechaza cualquier número negativo. Con dos descuentos de 1 sobre el último taladro, el segundo da error. Es una buena red, porque vale para todos los programas que usen la base.

Tiene un límite: solo mira el número que queda. Si un programa calcula el resultado por su cuenta y escribe `SET disponibles = 0`, los dos escriben 0. La regla no ve nada raro, y hay dos préstamos.

> **Fuente:** la espera y la segunda revisión de la condición están adaptadas de [PostgreSQL 17, §13.2.1](https://www.postgresql.org/docs/17/transaction-iso.html#XACT-READ-COMMITTED), y lo que cuenta `UPDATE 0`, de [UPDATE, «Outputs»](https://www.postgresql.org/docs/17/sql-update.html), Copyright © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Cambios: traducción, resumen y ejemplos propios. Las salidas y la prueba con `CHECK` son del laboratorio de la clase.
