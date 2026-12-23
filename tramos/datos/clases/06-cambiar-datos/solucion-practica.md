# Solución: cinco pedidos sobre una copia

Las salidas son de SQLite 3.51.0. Hay más de una condición correcta para casi todos los pedidos. Lo que tiene que coincidir son las filas.

## 1. Qué dice la documentación

1. «all rows in the table are modified» y «all records in the table are deleted». Todas, en los dos casos.
2. No. «It is not an error»: toca cero filas.
3. La deja. «Rows for which the expression is false or NULL are retained.» Se borra solo donde la condición es verdadera.
4. En `INSERT` y `UPDATE`, los de después («after the change has been applied»). En `DELETE`, los de antes («before the delete occurs»).
5. En cualquiera: «arbitrary order». Por eso se comparan los `id` y no la posición.
6. Los que causan las claves foráneas o los triggers, que son reglas de la propia base.

Con `RETURNING *` se puede reconstruir una fila borrada con `DELETE`. De un `UPDATE`, no: el valor anterior no sale.

## 2 y 3. Los cinco pedidos

| Pedido | `SELECT` | `RETURNING` | `despues` | `antes` | Filas |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 1 | 1 | 0 | entra la 17 |
| 2 | 4 | 4 | 4 | 3 | 5, 6, 7 y 10 |
| 3 | 1 | 1 | 5 | 4 | 8 |
| 4 | 5 | 5 | 9 | 8 | 1, 2, 4, 16 y 17 |
| 5 | 3 | 3 | 9 | 11 | 11, 14 y 15 |

```sql
SELECT * FROM titeres WHERE nombre = 'Lechuza' AND obra = 'Faroles';
INSERT INTO titeres (nombre, obra, tecnica, caja, estado)
VALUES ('Lechuza', 'Faroles', 'varilla', 3, 'a reparar') RETURNING *;

UPDATE titeres SET caja = 7 WHERE obra = 'Luna' AND estado = 'listo' RETURNING *;

UPDATE titeres SET estado = 'listo' WHERE nombre = 'Bruno' AND estado = 'a reparar' RETURNING *;

UPDATE titeres SET caja = 2
WHERE obra = 'Faroles' AND (tecnica = 'guante' OR tecnica = 'varilla') RETURNING *;

DELETE FROM titeres WHERE obra = 'Circo' AND estado <> 'prestado' RETURNING *;
```

**Pedido 2.** `RETURNING` da cuatro y la comparación muestra tres cambiadas, más la Lechuza del pedido 1:

```text
cuando   id  nombre   obra     tecnica  caja  estado
-------  --  -------  -------  -------  ----  ---------
antes    5   Marea    Luna     varilla  4     listo
despues  5   Marea    Luna     varilla  7     listo
antes    6   Sapo     Luna     guante   4     listo
despues  6   Sapo     Luna     guante   7     listo
antes    10  Grillo   Luna     varilla  4     listo
despues  10  Grillo   Luna     varilla  7     listo
despues  17  Lechuza  Faroles  varilla  3     a reparar
```

Falta Pocera, la 7. Ya estaba en la caja 7: la instrucción la tocó y quedó igual. No hay nada que corregir.

**Pedido 3.** Hay dos Brunos. El `SELECT` solo por nombre muestra la 1 y la 8, y el que estaba a reparar es el 8, de Luna. `WHERE id = 8` también vale, si llegaste ahí mirando las dos filas. Con `nombre = 'Bruno'` solo, `RETURNING` devuelve dos y la comparación muestra una, porque el otro ya estaba listo. El resultado queda bien **por casualidad**: si el Bruno de Faroles hubiera estado prestado, se perdía ese dato. `check.sh` mira cómo quedó la fila, y en este pedido lo que delata el problema son tus cuentas.

El Bruno de Luna ahora está listo y sigue en la caja 5. No es un error: el pedido 2 hablaba de lo que estaba listo **en ese momento**. Si hacés el 3 antes que el 2, termina en la caja 7. Por eso el orden importa.

**Pedido 4.** Sin paréntesis, `obra = 'Faroles' AND tecnica = 'guante' OR tecnica = 'varilla'` muestra **diez** filas. SQLite resuelve `AND` antes que `OR`, así que entran todos los de varilla, de cualquier obra. El `SELECT` lo muestra antes de que haga daño. Entre las cinco correctas está la Lechuza, que entró en el pedido 1: en la comparación aparece solo como `despues`, ahora en la caja 2, porque en la original no existe.

**Pedido 5.** De Circo quedan dos: Leona, la 12, prestada, y Trapecista, la 13, sin estado. `estado <> 'prestado'` da «no se sabe» cuando el estado es NULL, y `DELETE` borra solo donde la condición es verdadera. Acá eso coincide con lo que pidió la nota. El aviso: «No saqué a Trapecista: nadie anotó si está prestado. ¿Lo pueden confirmar?». Si el `SELECT` de todo Circo te dio cinco y el de la condición tres, con uno prestado, te falta explicar una fila: ahí se ve.

**Control:** 16 + 9 − 11 = 14 filas. Funciona porque cada fila tiene su `id` y no hay dos iguales.

**Qué no demuestra:** que las cajas de verdad estén así. La base dice lo que alguien anotó.

## 4. Sin WHERE

`RETURNING` devuelve **16** filas y la comparación muestra **15** `antes` y **15** `despues`. La que falta es Pocera, que ya estaba en la 7.

En esa copia, la caja de Nube dice 7, y `RETURNING` también. El 5 está solo en `original.db`.

Una frase posible: «Esto lo habría frenado armar el `UPDATE` copiando el `WHERE` de un `SELECT` que mostró las cuatro filas del pedido, y releerlo antes del `;`». Si al `SELECT` también le faltaba el `WHERE`, lo frenaba ver 16 filas donde el pedido hablaba de cuatro. Un `SELECT` bien hecho no alcanza si después el `UPDATE` se escribe de memoria: son dos instrucciones y nada las une. `RETURNING` no vale como respuesta: llega cuando el cambio ya está hecho.

## 5. El informe del museo

La comparación da seis radios distintas: 4, 5, 6, 7, 9 y 12.

```text
cuando   id  tipo      sala  estado
-------  --  --------  ----  -----------
antes    4   mesa      3     en taller
despues  4   mesa      2     funciona
antes    5   portatil  3     funciona
despues  5   portatil  2     funciona
antes    6   pie       3     funciona
despues  6   pie       2     funciona
antes    7   auto      3     en taller
despues  7   auto      2     funciona
antes    9   portatil  1     en taller
despues  9   portatil  1     funciona
antes    12  mesa      4     funciona
despues  12  mesa      4     no funciona
```

1. **El cambio está bien y la conclusión no.** Los dos números, 2 y 1, contestan preguntas distintas. La 11 ya estaba en «no funciona»: se tocó y quedó igual. No falta ninguna. Correrlo de nuevo no haría daño, pero no hace falta.
2. **Está mal, aunque 3 es igual a 3.** El pedido nombra la 3, la 4 y la 7. En taller figuraban la 4, la 7 y la **9**. La 9 quedó como que funciona y nadie dijo eso. La 3 sigue en «no funciona», porque nadie había anotado que estaba en el taller. Se compararon cantidades y no filas.
3. **Está mal, y el 7 era el aviso.** El segundo `UPDATE` tenía que tocar cuatro. Tocó siete porque las tres de la sala 2 ya habían pasado a la 3. El `SELECT` del principio era cierto cuando se hizo y dejó de serlo con el primer `UPDATE`. Las siete quedaron en la sala 2 y la sala 3, vacía.

**Quedaron mal** la 1, la 2, la 3 y la 9. De esas, la 1, la 2 y la 3 **no aparecen** en la comparación: las dos primeras fueron y volvieron, y a la 3 no se le cambió el estado. La comparación muestra lo que cambió. Lo que tenía que cambiar y no cambió hay que buscarlo con el pedido en la mano.

**La corrección**, con su `SELECT` antes de cada una:

```sql
UPDATE radios SET estado = 'no funciona' WHERE sala = 4 RETURNING *;             -- 2: 11 y 12
UPDATE radios SET estado = 'funciona'
WHERE id = 3 OR id = 4 OR id = 7 RETURNING *;                                    -- 3
UPDATE radios SET sala = 99 WHERE sala = 2 RETURNING *;                          -- 3: 1, 2 y 3
UPDATE radios SET sala = 2 WHERE sala = 3 RETURNING *;                           -- 4: 4, 5, 6 y 7
UPDATE radios SET sala = 3 WHERE sala = 99 RETURNING *;                          -- 3: 1, 2 y 3
```

La sala 99 no existe: es un lugar libre para que las dos no se mezclen. Antes de usarla hay que mirar que nadie la use. También sirve anotar los `id` de cada sala antes de empezar y cambiar por `id`.

**Qué no se puede saber:** si la 9 sigue de verdad en el taller, si la 3 estuvo ahí, quién se equivocó al anotarla y si las radios se movieron en las salas.

> **Fuente:** las citas en inglés, de [UPDATE](https://www.sqlite.org/lang_update.html), [DELETE](https://www.sqlite.org/lang_delete.html) y [RETURNING](https://www.sqlite.org/lang_returning.html); que `AND` se resuelve antes que `OR`, de la tabla de operadores de [SQL Language Expressions](https://www.sqlite.org/lang_expr.html). Todo del proyecto SQLite, de [dominio público](https://www.sqlite.org/copyright.html). Los casos y las salidas son propios.
