---
original: fefd70de9e4a
---
# What each session sees

## Two windows, one database

Fictional case. A caving group lends equipment for exploring caves. The data is in a PostgreSQL database, a program that stores tables and serves many people at once. The table `equipos` (equipment) says how many of each thing are left, in the column `disponibles` (available):

```text
 id | nombre  | disponibles
----+---------+-------------
  1 | Taladro |           1
  2 | Casco   |           6
  3 | Cuerda  |           3
```

They are a drill, helmets and ropes. Two people work the desk, each with their own window, A and B. Each window is a **session**: its own connection to the same database. A program can be a session too, or an agent that enters requests on its own.

Three statements are enough to start:

- `SELECT disponibles FROM equipos WHERE id = 3;` shows a value. `WHERE` picks the row.
- `UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 3;` changes it: the database takes the number in the row and subtracts 1.
- `BEGIN;` and `COMMIT;` mark the start and the end of a **transaction**: several changes that are saved together. Until the `COMMIT`, all of them can be cancelled with `ROLLBACK;`.

## A worked case

Window A lends a rope. Meanwhile, B checks how many there are. `A>` is what the console shows while it waits for a command; the asterisk in `A*>` says there is an open transaction. The answer comes out below each command.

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

The lines starting with `---` say which step it is and which window (`ventana`). Read it in three parts:

1. **Steps 3 and 4.** A takes one rope off and sees 2. A transaction sees its own changes, even though they aren't saved yet.
2. **Step 6.** B asks after that change and sees **3**. A hasn't done `COMMIT`: for everyone else, that 2 doesn't exist yet. B doesn't wait and gets no warning.
3. **Steps 7 and 8.** A commits. B asks the same question, inside the same transaction, and now sees **2**.

## The rule

PostgreSQL works this way unless someone asks it for something else. The mode is called **Read Committed**, and it comes down to two ideas:

- Each `SELECT` sees what was committed **when that `SELECT` started**, plus the changes of its own transaction.
- Two `SELECT`s in a row in the same transaction can give different numbers, if another session committed a change in between.

Put another way: what a `SELECT` shows is a photo. It's true at the moment you take it, and it doesn't update itself. `BEGIN` groups your changes, but it doesn't freeze what others see or do.

Nothing bad happened with the ropes. Now think of the drill: there is one left, and both windows take their photo before anyone subtracts.

> **Source:** the two reading rules are adapted from [PostgreSQL 17, §13.2.1](https://www.postgresql.org/docs/17/transaction-iso.html#XACT-READ-COMMITTED), Copyright © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Changes: translation, summary and the comparison with a photo. The case and the output are from the class lab.
