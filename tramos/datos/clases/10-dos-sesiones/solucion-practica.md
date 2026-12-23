# Una resolución de referencia

Las respuestas salen de las transcripciones de `guardado/`, que el laboratorio vuelve a comprobar con PostgreSQL 16 y 17. Tus frases pueden ser otras.

## 1. Seguir «Read Committed Isolation Level»

1. La del primer párrafo que dice que dos `SELECT` sucesivos «can see different data, even though they are within a single transaction», si otra transacción confirma cambios entre el comienzo del primero y el del segundo. Cada uno saca su propia foto.
2. Si el primero cancela, sus cambios no cuentan y el segundo sigue con la fila que había encontrado. Si confirma, el segundo intenta su operación sobre la fila ya cambiada; si la borró, la ignora.
3. La condición del `WHERE`, sobre la versión actualizada de la fila.
4. La versión actualizada de la fila, que además queda reservada.

## 2 y 3. Los trece pasos

| Paso | Ventana | Qué responde | ¿Espera? |
| --- | --- | --- | --- |
| 1 | A | `BEGIN` | no |
| 2 | A | 1 | no |
| 3 | B | `BEGIN` | no |
| 4 | B | 1 | no |
| 5 | A | `UPDATE 1` | no |
| 6 | A | 0 | no |
| 7 | B | 1: lo de A no está confirmado | no |
| 8 | A | `INSERT 0 1` | no |
| 9 | B | nada todavía | **sí** |
| 10 | A | `COMMIT`; ahí B recibe `UPDATE 1` | no |
| 11 | B | -1 | no |
| 12 | B | `INSERT 0 1` | no |
| 13 | B | `COMMIT` | no |

`INSERT 0 1` quiere decir que agregó una fila; el 0 es un número que quedó de versiones viejas.

El final:

```text
A> SELECT disponibles FROM equipos WHERE id = 1;
 disponibles
-------------
          -1
(1 row)
A> SELECT * FROM prestamos;
 equipo | persona
--------+---------
      1 | Ema
      1 | Ciro
(2 rows)
```

B decidió con el 1 del paso 4. Dejó de valer cuando A confirmó, en el paso 10. Su `UPDATE` esperó, pero no llevaba ninguna condición sobre la cantidad: descontó igual. Cuenta de control: -1 + 2 = 1. **Cierra**, y aun así hay dos préstamos de un taladro. Acá lo que delata la falla es el número negativo.

Con `SET disponibles = 0`, los pasos son los mismos y el final cambia:

```text
A> SELECT disponibles FROM equipos WHERE id = 1;
 disponibles
-------------
           0
(1 row)
A> SELECT * FROM prestamos;
 equipo | persona
--------+---------
      1 | Ema
      1 | Ciro
(2 rows)
```

Ahora los dos números parecen normales. La cuenta da 0 + 2 = 2, y había un solo taladro: **no cierra**. Esta falla es más difícil de notar, porque `disponibles` dice lo que uno espera ver. Hay que comparar las dos tablas.

Las dos señales hacen falta: la cuenta encuentra el descuento que se perdió, y el negativo muestra que se prestó lo que no había.

## 4. La condición en el cambio

```sql
UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 1 AND disponibles > 0;
```

También vale `disponibles >= 1`. No vale `disponibles = 1`: con tres taladros no prestaría ninguno.

Con `UPDATE 1`, se anota el préstamo y se confirma. Con `UPDATE 0`, `ROLLBACK;` y se avisa que no queda.

- **A confirma.** B esperaba y responde `UPDATE 0`: al revisar la condición, encontró 0. Cancela. Queda un préstamo, el de Ema. Cuenta: 0 + 1 = 1.
- **A cancela.** B responde `UPDATE 1`: la fila siguió en 1. Anota a Ciro y confirma. También queda un solo préstamo.

La parte que importa de `3-condicion.txt`:

```text
--- paso 6, ventana B
B*> UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 1 AND disponibles > 0;
(no responde: queda esperando)
--- paso 7, ventana A
A*> INSERT INTO prestamos VALUES (1, 'Ema');
INSERT 0 1
--- paso 8, ventana A
A*> COMMIT;
COMMIT
--- paso 8, ventana B: ahora responde
UPDATE 0
--- paso 9, ventana B
B*> ROLLBACK;
ROLLBACK
```

## 5. Leer y reservar

```sql
SELECT disponibles FROM equipos WHERE id = 1 FOR UPDATE;
```

B espera en su `SELECT`. Cuando A confirma, recibe 0, cancela y no presta:

```text
--- paso 4, ventana B
B*> SELECT disponibles FROM equipos WHERE id = 1 FOR UPDATE;
(no responde: queda esperando)
--- paso 5, ventana A
A*> UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 1;
UPDATE 1
--- paso 6, ventana A
A*> INSERT INTO prestamos VALUES (1, 'Ema');
INSERT 0 1
--- paso 7, ventana A
A*> COMMIT;
COMMIT
--- paso 7, ventana B: ahora responde
 disponibles
-------------
           0
(1 row)
--- paso 8, ventana B
B*> ROLLBACK;
ROLLBACK
```

**Si solo A reserva**, B lee con un `SELECT` común, no espera y ve 1. Después espera en su `UPDATE`, que no lleva condición, y descuenta igual: dos préstamos y -1. La reserva protege si la usan todos los que deciden con esa fila.

| | Condición en el `UPDATE` | `SELECT ... FOR UPDATE` |
| --- | --- | --- |
| Dónde espera B | al cambiar | al leer |
| Qué mira para saber que no hay | la cantidad de filas cambiadas: 0 | el número leído: 0 |
| Cuándo conviene | la decisión entra en una condición | hay que ver el dato antes de decidir |

`check.sh`, con las dos corregidas, dice que con dos sesiones a la vez no se prestó de más ni de menos:

```text
bien  1-condicion.sql: con dos sesiones a la vez no se prestó de más ni de menos
bien  2-bloqueo.sql: con dos sesiones a la vez no se prestó de más ni de menos
```

Eso no demuestra que cualquier programa que use la base esté bien: probó tus dos instrucciones, con sesiones que hacen lo que corresponde después de leer la respuesta.

## 6. El cupo de la cueva

**Propuesta 1: pueden quedar 4.** Es una sola instrucción, pero el número sale de contar otras filas. Un orden que lo muestra: A corre su `INSERT` y no confirma; B corre el suyo, cuenta 2, porque la fila de Ema no está confirmada, y entra sin esperar; confirman las dos. Cada una agregó una fila distinta, y ninguna fila las hizo pasar de a una.

**Propuesta 2: también pueden quedar 4.** Es la más engañosa, porque B **sí espera**. A reserva las filas de Nora e Iván; B pide las mismas y se queda esperando. A anota a Ema y confirma. B recibe dos filas, Nora e Iván, y no tres:

```text
--- paso 4, ventana B
B*> SELECT persona FROM anotados WHERE salida = 1 FOR UPDATE;
(no responde: queda esperando)
--- paso 5, ventana A
A*> INSERT INTO anotados VALUES (1, 'Ema');
INSERT 0 1
--- paso 6, ventana A
A*> COMMIT;
COMMIT
--- paso 6, ventana B: ahora responde
 persona
---------
 Nora
 Iván
(2 rows)
--- paso 7, ventana B
B*> INSERT INTO anotados VALUES (1, 'Ciro');
INSERT 0 1
```

La fila de Ema no existía para B cuando empezó su instrucción. `FOR UPDATE` trae al día las filas que B había encontrado, y no busca otras. Las dos comparten un lugar, pero lo que B lee ahí no le dice que se sumó otra persona.

**Propuesta 3: no pasa de 3.** Las dos sesiones reservan la misma fila, la de la salida, y B espera en ese paso. Cuando le toca, cuenta con una instrucción **nueva**, que saca otra foto y ve 3:

```text
--- paso 5, ventana B
B*> SELECT cupo FROM salidas WHERE id = 1 FOR UPDATE;
(no responde: queda esperando)
--- paso 6, ventana A
A*> INSERT INTO anotados VALUES (1, 'Ema');
INSERT 0 1
--- paso 7, ventana A
A*> COMMIT;
COMMIT
--- paso 7, ventana B: ahora responde
 cupo
------
    3
(1 row)
--- paso 8, ventana B
B*> SELECT count(*) FROM anotados WHERE salida = 1;
 count
-------
     3
(1 row)
--- paso 9, ventana B
B*> ROLLBACK;
ROLLBACK
```

Elegiría la 3. Vale si todo programa que anota gente reserva primero la fila de la salida, y si cuenta después de reservar, no antes. Otra manera correcta es guardar en `salidas` cuántos lugares quedan y descontarlos con la condición en el `UPDATE`, como con el taladro.

Lo que decide no es si hay una sola instrucción ni si alguien espera. Es si las dos sesiones pasan por una misma fila **antes** de mirar el número con el que deciden.
