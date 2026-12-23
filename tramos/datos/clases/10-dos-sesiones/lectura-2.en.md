---
original: 968884a3ac91
---
# Let the condition travel with the change

## Deciding with an old photo

A program that looks and then changes does two separate things: it reads “one left”, decides that's enough and sends the subtraction. Between the reading and the subtraction, another session can get in. The decision was made with a number that no longer holds.

Looking again just before the change narrows that gap, but doesn't close it. There is always an instant between the two commands.

One way out is not to separate them: put the condition **inside the `UPDATE`**. That way, the database checks whether there is enough at the same moment it's about to change the row.

## Two groups ask for four helmets

There are 6 helmets and each group needs 4. Both windows send the same statement: subtract 4 from item 2, if at least 4 are left.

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

`(no responde: queda esperando)` means that window gives no answer. What's new is in steps 4 and 5:

1. **B waits.** Both `UPDATE`s go to the same row. A's got there first and hasn't committed yet, so the database doesn't know which number to work with. Window B gives no answer until A finishes.
2. **B looks again.** When A commits, PostgreSQL takes the row as it is now, with 2 helmets, and checks the condition **again**. `2 >= 4` is false: it changes nothing.
3. **`UPDATE 0`.** That number says how many rows the statement changed. Zero means there weren't enough.

`UPDATE 0` **is not an error**. No warning comes out, B's transaction is still open and would accept a loan right after. The database did its part: it didn't subtract too much. What's missing is for whoever is using it to look at that number and decide: with `UPDATE 1`, record the loan and commit; with `UPDATE 0`, cancel with `ROLLBACK` and say there are none left.

## Complete the reason

Same case, with another ending: in step 5, A types `ROLLBACK;` instead of `COMMIT;`. The row still has 6 helmets. B stops waiting and its `UPDATE` answers ______, because ______.

Write it down before going on. It comes up in the check.

## The constraint, as a safety net

The table can also have a rule of its own, `CHECK (disponibles >= 0)`, which rejects any negative number. With two subtractions of 1 on the last drill, the second one gives an error. It's a good net, because it applies to every program that uses the database.

It has a limit: it only looks at the resulting number. If a program works out the result on its own and writes `SET disponibles = 0`, both write 0. The rule sees nothing odd, and there are two loans.

> **Source:** the wait and the second check of the condition are adapted from [PostgreSQL 17, §13.2.1](https://www.postgresql.org/docs/17/transaction-iso.html#XACT-READ-COMMITTED), and what `UPDATE 0` counts, from [UPDATE, “Outputs”](https://www.postgresql.org/docs/17/sql-update.html), Copyright © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Changes: translation, summary and our own examples. The output and the test with `CHECK` are from the class lab.
