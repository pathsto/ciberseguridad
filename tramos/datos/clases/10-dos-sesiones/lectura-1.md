# Qué ve cada sesión

## Dos ventanas, una base

Caso ficticio. Un grupo de espeleología presta equipo para explorar cuevas. Los datos están en una base de PostgreSQL, un programa que guarda tablas y atiende a muchos a la vez. La tabla `equipos` dice cuántos quedan de cada cosa:

```text
 id | nombre  | disponibles
----+---------+-------------
  1 | Taladro |           1
  2 | Casco   |           6
  3 | Cuerda  |           3
```

Son un taladro, cascos y cuerdas. Dos personas atienden el mostrador, cada una con su ventana, A y B. Cada ventana es una **sesión**: una conexión propia a la misma base. También puede ser una sesión un programa, o un agente que carga pedidos solo.

Tres instrucciones alcanzan para empezar:

- `SELECT disponibles FROM equipos WHERE id = 3;` muestra un dato. `WHERE` elige la fila.
- `UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 3;` lo cambia: la base toma el número que tiene la fila y le resta 1.
- `BEGIN;` y `COMMIT;` marcan el comienzo y el final de una **transacción**: varios cambios que se guardan juntos. Hasta el `COMMIT` se pueden cancelar todos con `ROLLBACK;`.

## Un caso resuelto

La ventana A presta una cuerda. Mientras tanto, la B mira cuántas hay. `A>` es lo que muestra la consola cuando espera una orden; el asterisco de `A*>` avisa que hay una transacción abierta. La respuesta sale abajo de cada orden.

```text
--- paso 1, ventana A
A> BEGIN;
BEGIN
--- paso 2, ventana A
A*> SELECT disponibles FROM equipos WHERE id = 3;
 disponibles
-------------
           3
(1 row)
--- paso 3, ventana A
A*> UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 3;
UPDATE 1
--- paso 4, ventana A
A*> SELECT disponibles FROM equipos WHERE id = 3;
 disponibles
-------------
           2
(1 row)
--- paso 5, ventana B
B> BEGIN;
BEGIN
--- paso 6, ventana B
B*> SELECT disponibles FROM equipos WHERE id = 3;
 disponibles
-------------
           3
(1 row)
--- paso 7, ventana A
A*> COMMIT;
COMMIT
--- paso 8, ventana B
B*> SELECT disponibles FROM equipos WHERE id = 3;
 disponibles
-------------
           2
(1 row)
--- paso 9, ventana B
B*> COMMIT;
COMMIT
```

Las líneas que empiezan con `---` dicen qué paso es y en qué ventana. Leelo en tres partes:

1. **Pasos 3 y 4.** A descuenta una cuerda y ve 2. Una transacción ve sus propios cambios, aunque todavía no estén guardados.
2. **Paso 6.** B pregunta después de ese cambio y ve **3**. A no hizo `COMMIT`: para los demás, ese 2 todavía no existe. B no espera ni recibe un aviso.
3. **Pasos 7 y 8.** A confirma. B hace la misma pregunta, dentro de la misma transacción, y ahora ve **2**.

## La regla

PostgreSQL trabaja así si nadie le pide otra cosa. El modo se llama **Read Committed**, «leer lo confirmado», y se resume en dos ideas:

- Cada `SELECT` ve lo que estaba confirmado **cuando empezó ese `SELECT`**, más los cambios de su propia transacción.
- Dos `SELECT` seguidos de una misma transacción pueden dar números distintos, si en el medio otra sesión confirmó un cambio.

Dicho de otra manera: lo que muestra un `SELECT` es una foto. Es verdadera en el momento de sacarla, y no se actualiza sola. `BEGIN` agrupa tus cambios, pero no congela lo que ven o hacen los demás.

Con las cuerdas no pasó nada malo. Ahora pensá en el taladro: queda uno, y las dos ventanas sacan su foto antes de que alguien descuente.

> **Fuente:** las dos reglas de lectura están adaptadas de [PostgreSQL 17, §13.2.1](https://www.postgresql.org/docs/17/transaction-iso.html#XACT-READ-COMMITTED), Copyright © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Cambios: traducción, resumen y la comparación con una foto. El caso y las salidas son del laboratorio de la clase.
