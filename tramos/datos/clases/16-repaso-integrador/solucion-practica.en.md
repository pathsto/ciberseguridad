---
original: 1f59e5e8f1b7
---
# Solution: the hat workshop

Your queries may be different. What matters is that they show the same rows and that you showed they could find them. The outputs are from the lab, with database number 1.

## 1. A list so you don’t forget

| Point on the list | How you check it |
| --- | --- |
| Don’t use the built-in accounts, such as `root`, `sa` or `SYS` | Which role each program connects with: its configuration. `\du` says which roles there are |
| The account has no administrative rights | `\du`, the attributes column |
| Connect only from allowed machines | The server’s configuration (`pg_hba.conf`) and the firewall |
| Access only to the databases needed, with separate databases and accounts for development, testing and production | `\l` says who can enter each database. For the other environments, ask |
| Only the permissions needed, and the account isn’t the owner | `\dp`, against the table of what each role needs; `\dtv` says who the owner is |
| Don’t use links between databases, or give them the minimum | Ask, and look for extensions that do it |

The finer levels are by table, by column, by row and through views that block the tables underneath. In this stage you used table, column and views. You haven’t seen how to limit rows within a table.

The list says that `SELECT`, `UPDATE` and `DELETE` are enough for most applications. Entering a new order also takes `INSERT`. And this workshop’s counter doesn’t need `DELETE`. A general list points you in the right direction; the one that decides is the one from the people who use the database.

## 2. Find what is wrong

**Baseline.** The first four go in, and that’s right. The customer who doesn’t exist and the negative pieces don’t, and that’s right too. The seventh, a slip number already used, **goes in**: it contradicts rule A.

**Rule A.**

```sql
SELECT talon, COUNT(*) FROM encargos GROUP BY talon HAVING COUNT(*) > 1;
```

```text
talon|COUNT(*)
NULL|3
206|2
(2 filas)
```

`NULL|3` is the agent’s three orders: the rule allows it. 206 is a fault:

```text
id|talon|dia|cliente|fieltro|piezas|estado
5|206|2026-11-09|3|F4|1|pendiente
8|206|2026-11-09|3|F4|1|armado
(2 filas)
```

Orders 2 and 3 are identical too, but they have slips 202 and 203: they are two orders, by rule B. Whoever looks for repeats by date, customer and felt will see them and may delete a good one.

Which one is extra? Order 8 has its withdrawal, and the F4 pieces add up counting it only once. The extra is **5**. If somebody makes it, the workshop makes one hat too many.

**Rule C.** An order made with no withdrawal:

```sql
SELECT e.id, e.fieltro, e.piezas FROM encargos AS e
LEFT JOIN salidas AS s ON s.encargo = e.id
WHERE e.estado = 'armado' AND s.encargo IS NULL;
```

```text
id|fieltro|piezas
9|F2|3
(1 fila)
```

And the other way round, a pending order that already has a withdrawal: `JOIN` and `e.estado = 'pendiente'`. It returns nothing. To show that it could, run `UPDATE encargos SET estado = 'pendiente' WHERE id = 8` in the copy and repeat it: order 8 shows up.

**Rule D.** What should be left, per felt:

```sql
SELECT f.codigo, f.compradas, f.quedan, SUM(s.piezas) AS salieron,
       f.compradas - SUM(s.piezas) AS tendrian_que_quedar
FROM fieltros AS f
LEFT JOIN encargos AS e ON e.fieltro = f.codigo
LEFT JOIN salidas AS s ON s.encargo = e.id
GROUP BY f.codigo, f.compradas, f.quedan ORDER BY f.codigo;
```

```text
codigo|compradas|quedan|salieron|tendrian_que_quedar
F1|5|5|NULL|NULL
F2|15|8|3|12
F3|12|9|3|9
F4|11|9|2|9
F5|17|6|11|6
F6|7|7|NULL|NULL
(6 filas)
```

`salieron` is what went out and `tendrian_que_quedar` what should be left. F1 and F6 give `NULL` because no piece went out, not because something is missing: bought and left are the same. In **F2** there are 8 left and, going by the withdrawals, there should be 12. The others add up.

**The F2 diagnosis.** Order 9 is made and has no withdrawal. From F2, 15 − 8 = 7 pieces are gone and 3 are recorded. The other 4 are order 9’s. Renata counted 8 on the shelf, and the database says 8: the subtraction **was** done. So was the status. What is missing is the **withdrawal**, of **4** pieces. The order asked for 3: one more was used, and rule C says that can happen. Recording 3 would leave the count not adding up.

**What isn’t known:** why it was left half done, who did it or who entered the slip twice. And that the extra piece tore is the explanation the rule gives; the database doesn’t say so.

## 3. Repair the data

| Fault | Two ways to silence the alarm | Which one is true |
| --- | --- | --- |
| Slip 206 | Delete order 5, or change the number on one of them | Delete 5: there is only one slip, and 8 was made |
| Order 9 | Record the withdrawal, or set 9 back to `pendiente` and add 4 pieces to F2 | Record the withdrawal: the count says the pieces aren’t there |

**What to expect:** one row deleted, number 5; one row added to `salidas`, (9, 4). That leaves 11 orders and 8 withdrawals. Felts and customers don’t change.

```sql
BEGIN;
DELETE FROM encargos WHERE id = 5 AND talon = 206 RETURNING *;
INSERT INTO salidas VALUES (9, 4) RETURNING *;
CREATE UNIQUE INDEX un_encargo_por_talon ON encargos (talon);
COMMIT;
```

**Afterwards.** In `usar` a single line changes, the last one: now the slip already used doesn’t go in. Orders without a slip still do, because `UNIQUE` doesn’t count two `NULL`s as equal.

**The two tests.** With the rule before the delete, the database answers `UNIQUE constraint failed: encargos.talon` and nothing is left. If you delete 8, it answers `FOREIGN KEY constraint failed`: its withdrawal names it. You can also keep 5 if you move 8’s withdrawal and status over to it, and `check.sh` accepts that. It’s three changes instead of one.

**The `quedan` column.** It’s a value that can be calculated, so it can contradict the rest, as in class 7. Both of today’s faults would exist without it. The one that would stop being possible is a forgotten subtraction. But you’d lose a clue: the rule C query would still show that order 9 has no withdrawal, and nobody would know it was 4 pieces, not the 3 ordered, until they counted the shelf. You’d also lose the rule that prevents negative pieces. Storing it is a decision, with a cost: every change has to keep it up to date.

## 4. Review the permissions

| | `fieltros` | `clientes` | `encargos` | `salidas` | view |
| --- | --- | --- | --- | --- | --- |
| `mostrador` | see, correct | see, add, correct | see, add, correct | see, add | — |
| `informe` | see | — | see | see | see |
| `agente` | see | — | see; add only `cliente`, `fieltro`, `piezas` | — | see |

That `mostrador` has no permission on the view doesn’t stop it from doing anything: it already sees the table.

The extra permission is on the `fieltros` line, under *Column privileges*: `quedan:` and below it `agente=w/duenio`. The `w` is `UPDATE`. It’s easy to miss if you only look at *Access privileges*, where `agente` has `r`, as it should.

**The test:** `bash intentar.sh agente "UPDATE fieltros SET quedan = 0"` gives `00000`. The same attempt as `informe` gives `42501`. The agent could set the whole shelf to zero.

**The baseline:** all sixteen tasks give `00000`.

**The repair:**

```sql
REVOKE UPDATE (quedan) ON fieltros FROM agente;
```

`REVOKE UPDATE ON fieltros FROM agente` removes it too: in PostgreSQL, taking a permission away from the table takes the same permission away from its columns. `REVOKE ALL`, on the other hand, would also remove reading, and one of the sixteen tasks would stop working.

**Afterwards:** the attempt gives `42501` and the sixteen are still at `00000`.

The eleven saved attempts, before the repair, give in order: `00000`, `42501`, `00000`, **`00000`**, `00000`, `42501`, `42501`, `42501`, `42501`, `00000`, `42501`. The fourth is the one that shouldn’t work.

**The OWASP list, complete:**

| Point | Before the repair | How |
| --- | --- | --- |
| Built-in accounts | can’t be seen from here | The working roles exist, but we don’t know which one each program comes in as |
| No administration | met | In `\du`, only `postgres` has attributes |
| Allowed machines | can’t be seen from here | This practice server only serves your account: it says nothing about the real one |
| Only its own databases, and separate ones | can’t be seen from here | There is a single workshop database. We don’t know if they have another for testing |
| Only what is needed, and not the owner | **not met** | `agente` can change `quedan`. The owner part is fine: it’s `duenio` and isn’t used day to day |
| Links between databases | can’t be seen from here | `\dp` and `\du` don’t show them |

If you put “met” on any of the ones that can’t be seen, look for the output that shows it. If you have it, your answer counts.

**“The permission explains the operation left half done”:** no. The agent could change `quedan`, and in F2 `quedan` is right: it matches the count. What is missing is a row in `salidas`, and the agent can’t write or delete there. We don’t know who made order 9 either. The permission is still extra.

## 5. Test the copy

The code is `0`. It proves that everything in `copia.sql` went in. It doesn’t say whether everything was there.

`sombrereria` has four tables and a view. `ensayo` has three tables: **`salidas`** is missing, and so is the view `clientes_sin_telefono`. If you start from `ensayo`, its three tables are the same as the original’s and it looks complete.

Going back to this copy loses which pieces went out for each order. Also, `informe` and `agente` are left without the customers’ names. And since it was made before the repair, it brings the faults in the data and the extra permission, which is on a table that was copied. A copy keeps what is there, including what is wrong.

The new copy gives code `0`, has all four tables and the view, and each `diff` answers `iguales`. `check.sh postgres` ends with `Está todo.` (everything is there).

**Why it never gave an error.** `como-se-copia.txt` names the tables one by one: `-t fieltros -t clientes -t encargos`. `pg_dump` did what it was asked. A new table won’t go in either, and again without a warning. A `pg_dump` of the whole database doesn’t depend on somebody updating the list. The roles still don’t go in that copy, and neither does who can connect to the database: that only goes with `--create`.

**A possible report:**

> Renata: I reviewed the database with the four rules you gave me. There were four problems. Slip 206 had been entered twice; I deleted order 5, which was never made, and now the database refuses a repeated slip. Order 9 was made and its withdrawal of 4 grey pieces hadn’t been recorded; I know because your count matches what is left. The agent could change the pieces on the shelf without anybody having asked for it; now it can’t. The nightly copy doesn’t keep the withdrawals or the list of names; I made a complete one and restored it separately, identical to the database. I tested the counter’s, the report’s and the agent’s tasks before and after, and they all work. I don’t know who entered the slip twice or why order 9 was left half done: the database doesn’t record it. You still have to change the nightly copy command, and I didn’t check who can reach the real server.

## Dictamen

```text
talon_repetido=206
encargo_que_sobra=5
fieltro_a_medias=F2
cambio_que_falta=salida
rol_con_permiso_de_mas=agente
tabla_de_ese_permiso=fieltros
permiso_de_mas=UPDATE
tabla_que_falta_en_la_copia=salidas
```

> **Source:** the points in part 1, from “Creating Secure Permissions”, in OWASP’s [Database Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary, and the column of checks, which is our own; these tables are under the same license. That taking a permission away from the table takes it away from its columns, from [REVOKE](https://www.postgresql.org/docs/17/sql-revoke.html), in the PostgreSQL 17 documentation, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/).
