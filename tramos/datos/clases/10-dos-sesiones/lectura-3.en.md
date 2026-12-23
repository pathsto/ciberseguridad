---
original: 60a9e8ac4535
---
# Read and reserve

## When you have to look before deciding

The condition inside the `UPDATE` is enough if the decision fits in a condition. Sometimes it doesn't: you have to show the value to someone, do a calculation in the program or look at another table before knowing what to change.

For that, `SELECT` accepts an addition: `FOR UPDATE`. It reads the row and also **reserves** it until the transaction ends. Meanwhile, another session that wants to change it, or to read it with `FOR UPDATE` too, waits.

Both windows want a rope:

```text
--- paso 1, ventana A
A> BEGIN;
BEGIN
--- paso 2, ventana A
A*> SELECT disponibles FROM equipos WHERE id = 3 FOR UPDATE;
 disponibles
-------------
           3
(1 row)
--- paso 3, ventana B
B> BEGIN;
BEGIN
--- paso 4, ventana B
B*> SELECT disponibles FROM equipos WHERE id = 3 FOR UPDATE;
(no responde: queda esperando)
--- paso 5, ventana A
A*> UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 3;
UPDATE 1
--- paso 6, ventana A
A*> COMMIT;
COMMIT
--- paso 6, ventana B: ahora responde
 disponibles
-------------
           2
(1 row)
--- paso 7, ventana B
B*> ROLLBACK;
ROLLBACK
```

Compare it with the previous reading. Here B waits **when reading**, in step 4. When A commits, B gets 2, the number already updated, and not the 3 there was when it asked. It decides with a value that won't change until it finishes itself.

## Three limits

- **It works if everyone reserves.** A plain `SELECT` waits for no one: it shows the last committed number, even if the row is reserved. If one program reserves and another looks without reserving, the second one decides with a photo.
- **It reserves the rows it brought, and nothing else.** Anyone who wants another item goes on without waiting. And it doesn't reserve rows that don't exist yet. When the wait ends, it brings up to date the rows it had already found, but doesn't look for new ones.
- **It holds others up while it lasts.** The wait has no time limit by default. If someone reserves a row and goes to lunch with the transaction open, those who need it wait. Reserve late and finish soon. And if two sessions reserve several rows in a different order, they can end up waiting for each other: that's a **deadlock**, and PostgreSQL breaks it by cancelling one of the two.

## How to choose

Before writing, answer three questions:

1. Which number or which row makes my decision valid?
2. Who else can change it between the moment I look and the moment I commit?
3. What makes both of us go through the same place, one at a time?

That place is **one same row** that both sessions change or reserve. If each one touches a different row, nobody waits for anybody.

## To take with you

- A `SELECT` shows what was committed when it started. It can change afterwards, even though your transaction is still open.
- With the condition inside the `UPDATE`, the database checks and changes in a single step. Look at how many rows it changed: zero means there weren't enough.
- `SELECT ... FOR UPDATE` reads and reserves. It works if everyone who decides with that row reserves it.
- No errors doesn't prove it's right. Look at both tables: available plus lent has to give what there was, and no number can be negative.

> **Source:** what `FOR UPDATE` reserves, who waits, the deadlock and the advice not to leave transactions open are adapted from [PostgreSQL 17, §§13.3.2 and 13.3.4](https://www.postgresql.org/docs/17/explicit-locking.html), Copyright © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Changes: translation, summary, our own examples and questions. The output is from the class lab.
