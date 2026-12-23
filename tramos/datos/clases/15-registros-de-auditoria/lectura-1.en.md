---
original: b4fca3a7e3b3
---
# What a log entry says

## A dried-out tree

Fictional case. Haydée runs a boarding service for bonsai: people leave their trees with her when they travel. In a **table**, a list with fixed columns, she writes down each tree and how many days go by between waterings. She keeps it in PostgreSQL, a program that manages databases and serves several people and programs at once.

Today the juniper is dry. Haydée looks at the table, where `nombre` is the name and `riego` the number of days between waterings:

```text
 id |  nombre  | riego 
----+----------+-------
  1 | Olmo     |     2
  2 | Ficus    |     4
  3 | Junípero |    12
  4 | Arce     |     2
(4 rows)
```

It says to water it every 12 days. Haydée is sure it came in with another number. Who changed it? What did it say before? The table can’t answer: it holds how things are now, and each change overwrites the earlier value.

## One row for each change

Luckily, the database has another table, `cambios` (changes). It is an **audit log**: each row tells of one change made to `arboles` (trees). These are some of its columns:

```text
 id |  rol   | operacion | arbol | riego_antes | riego_despues 
----+--------+-----------+-------+-------------+---------------
  1 | app    | UPDATE    |     3 |           3 |             2
  2 | app    | UPDATE    |     2 |           4 |             4
  4 | app    | INSERT    |     5 |        NULL |             1
  5 | app    | DELETE    |     5 |           1 |          NULL
  6 | agente | UPDATE    |     3 |           2 |            12
(5 rows)
```

- `operacion` says what was done: `INSERT` adds a row, `UPDATE` changes one that is already there and `DELETE` removes it. Where there was no value, or there no longer is one, it says `NULL`.
- `rol` says which **role** the change was made from. A role is a database account, with its permissions. There are three here: `app`, used by the boarding service’s web page; `agente`, a program that reads customers’ messages and adjusts the waterings; and `duena`, the owner of the tables.
- `riego_antes` and `riego_despues` are the value before and the value after.

## Going back, step by step

To find out what the table said earlier, start from today and go backwards. Only the entries for tree 3 matter, 6 and 1:

| Step | What I look at | What I conclude |
| --- | --- | --- |
| 1 | The table says 12 | That is today’s value |
| 2 | Entry 6 ends in 12 | It fits today. Before entry 6 it was 2, and `agente` made that change |
| 3 | Entry 1 ends in 2 | It fits the start of entry 6. Before entry 1 it was 3, and `app` made that change |
| 4 | There is no earlier one | The juniper started at 3 |

There is a check in every step: **the “after” of one entry has to be the “before” of the next**, and the last “after”, today’s value. If it doesn’t fit, something happened that the log doesn’t tell.

Haydée also has a copy of the table from that morning, made before the changes. In it the juniper says 3. The copy and the log were made in different ways and they agree: that is worth more than either of them alone.

## When, where, who and what

The guide by OWASP, an organisation that publishes security recommendations, asks for each entry to say when, where, who and what. In `cambios`:

- **when** is the `cuando` column, with the date, the time and the time zone;
- **who** is `rol`;
- **what** is the operation, the tree and the two values;
- **where** is missing: this service has a single database. With several, you would have to write down which one.

It doesn’t say **why** either. The agent set 12 and we don’t know which message it read.

## What isn’t copied

Entry 2 looks useless: the watering went from 4 to 4. That’s because something else changed. The `arboles` table also holds the phone number of whoever left the tree, and the log has a column, `telefono_cambio` (phone changed), that only says yes or no.

This is on purpose. OWASP recommends not copying sensitive personal data into a log, and treating the rest, such as a phone number, with care. A log is kept for a long time and read by people who may have no reason to see that data. It has a cost: with this log you know that the phone number changed, but not what it was. For that you need the copy.

> **Sources:** the idea of a table with one row for each change comes from Example 41.4 in [Trigger Functions](https://www.postgresql.org/docs/17/plpgsql-trigger.html), PostgreSQL 17 documentation, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Changes: a different case, plus the earlier value and the phone column. When, where, who and what, and what is better not copied, were summarised from “Event attributes” and “Data to exclude” in [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation and summary. The case and the tables are our own.
