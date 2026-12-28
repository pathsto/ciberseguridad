---
original: a23253928091
---

# Cases to validate yourself in Data and databases

Two cases, each with its variant. All of them are **fictional** and none comes from the classes: they mix what you saw from class 1 to 16. No case tells you which class applies. Choosing it is part of the work.

<!-- con-niveles
**If you're doing only the essential classes:** choose either pair, A and A2 or B and B2. The parts marked “to go deeper” are optional and don't hold back any box.
-->

**They are solved on paper.** The tables, logs and outputs are **prepared**: we wrote them for the case and they do not come from a server we used. They are trimmed. You do not need to open a terminal. The databases are PostgreSQL, with its default options.

## How to use them

1. **Answer.** Choose a case (A or B) and answer it **without notes, without searching and without help**, in writing or out loud while recording yourself. Keep what you answered, including the calculations. Allow between 60 and 80 minutes to answer and about 20 to compare; this is an estimate, not a limit. You can take a break after question 3.
2. **Write down your confidence.** Before comparing, put from 1 (very little) to 5 (a lot) on each question.
3. **Compare and tick.** In “To compare”, first read only the new fact. Stop there and write whether you were right, why, and what that fact does not show. Then read the rest and tick the [checklist](lista.md) with your sentence, calculation or statement next to each box.
4. **Another day, the variant.** Without looking at the earlier work, solve the variant of the same case (A2 or B2) and repeat steps 2 and 3. The way the parts relate to each other changes: do not expect the same answer.

If a criterion stays at “not yet”, the checklist says what to review and how to go on. The [examiner](examinador.md) is optional: a text to paste into your own assistant, which gives you a practice oral with new cases and does not decide whether you passed.

Each case has six questions, one per criterion on the checklist, and two short ones from earlier stages, which have no box. In the SQL you write, a missing semicolon or a miscopied name does not count against you. What counts is that it does what you say.

**To read the privileges.** `r` is `SELECT`; `a`, `INSERT`; `w`, `UPDATE`; and `d`, `DELETE`. A line with no name before the `=` belongs to `PUBLIC`: it applies to every role. A privilege granted on the whole table covers all its columns. In every case, `duenia` (the owner) created the tables and views, and a trigger of hers records the changes in `cambios`, where the other roles cannot write.

Tables, columns and values keep their Spanish names. Each case explains the ones you need.

---

## Case A · The payments that are gone

A cooperative has an olive oil mill. Producers book a turn in a batch, bring their crates of olives and pay 100 per crate, in one payment or several. This is the database as printed on **Friday 9 April at 18:00**:

```text
productores                      tandas
id | nombre | telefono           id | dia        | cajones | libres
 1 | Abel   | 555-0171           21 | 2027-04-10 |      40 |      9
 2 | Brisa  | 555-0172           22 | 2027-04-17 |      40 |     28
 3 | Corina | 555-0173
 4 | Darío  | 555-0174

turnos                                            pagos
id | productor | tanda | cajones | estado         id | turno | monto | cuando
61 |         1 |    21 |       8 | confirmado      1 |    61 |   800 | Wed 07 09:20
62 |         2 |    21 |      14 | confirmado      2 |    62 |   500 | Wed 07 10:05
63 |      NULL |    21 |       5 | pedido          3 |    62 |   500 | Thu 08 11:30
64 |         3 |    21 |       9 | confirmado      4 |    64 |   900 | Thu 08 12:10
65 |         1 |    22 |      12 | confirmado      5 |    65 |   600 | Fri 09 08:40
66 |         2 |    22 |       7 | pedido          6 |    62 |   400 | Fri 09 17:15
67 |         3 |    22 |       6 | confirmado      7 |    65 |   600 | Fri 09 17:40
```

`productores` are producers; `tandas`, batches; `turnos`, turns; and `pagos`, payments. `cajones` are crates, `monto` is the amount and `cuando`, when. A turn is `pedido` (requested) or `confirmado` (confirmed).

`turnos.productor` and `pagos.turno` are foreign keys; `productor` may be missing, when the agent records a message without knowing whose it is. In `tandas`, `cajones` is the capacity and `libres`, what is left.

**Confirming a turn is three changes that go together:** setting it to `confirmado`, taking its crates off `libres` and recording the first payment. The front desk program does this, and nothing else:

```sql
UPDATE turnos SET estado = 'confirmado', cajones = 6 WHERE id = 67;
UPDATE tandas SET libres = libres - 6 WHERE id = 22;
INSERT INTO pagos (turno, monto) VALUES (67, 600);
```

Corina, who owns turn 67, says: “On Thursday morning it was 8 crates. Now it says 6”. This is what `cambios` says about that turn (`antes` is before; `despues`, after):

```text
id | cuando       | rol       | operacion | turno | cajones_antes | cajones_despues | estado_antes | estado_despues
88 | Tue 06 10:05 | agente    | INSERT    |    67 |          NULL |               3 | NULL         | pedido
91 | Wed 07 18:30 | mostrador | UPDATE    |    67 |             3 |               8 | pedido       | pedido
95 | Fri 09 10:12 | mostrador | UPDATE    |    67 |             5 |               6 | pedido       | confirmado
```

And these are the privileges on `turnos`. There are no column privileges. `mostrador` is the front desk; `lectura`, read-only; and `agente`, the agent:

```text
duenia=arwdDxtm/duenia
mostrador=arw/duenia
lectura=r/duenia
agente=arw/duenia
```

What is intended for `agente`: reading the turns and adding new ones with producer, batch and crates, which start as `pedido` (the default value). It does not confirm or correct.

On Friday at 20:00, someone with the role `duenia` ran `DROP TABLE pagos`. Every day at 13:00 a full backup is made with `pg_dump`. There are three: Thursday, Friday and Saturday. On Saturday morning the front desk added turn 68: Darío, batch 22, 4 crates, `pedido`. It is now Saturday, 15:00.

At the cooperative they say:

- Elsa: “Before the deletion I took the list of turns with name and amount. There are seven turns and seven rows came out: they are all there”. Her query:

  ```sql
  SELECT t.id, p.nombre, g.monto
  FROM turnos AS t
  JOIN productores AS p ON p.id = t.productor
  JOIN pagos AS g ON g.turno = t.id;
  ```

- Fabián: “Each producer has at most one turn per batch. Let's add `UNIQUE (productor, tanda, cajones)`”.
- Gabriel: “With `REVOKE UPDATE ON turnos FROM agente`, the agent can no longer confirm”.
- Hilda: “Let's restore Saturday's backup, which is the newest, over the database in use”.

1. **Query.** With Friday's database: which turns come out in Elsa's seven rows, how many times each, and which are missing? Write a query that shows **all** the turns, the name of whoever booked it and how much they paid in total. How many rows must it give, and why?
2. **Add a rule.** What does Fabián's rule let through? Write the right one, a row it accepts and another it rejects. What does yours still let through?
3. **All or nothing.** With Friday's database: at what point did the confirmation of turn 67 stop? Say which data tells you. Rewrite the program so that it cannot be left halfway. If it is cut off after the second change, what is left with yours, and what would you look at to show it?
4. **Reconstruct.** How many crates did turn 67 have on Wednesday at 19:00, and how many on Thursday morning? What does the log prove and what does it not? Who could have done it? What else in the case would narrow the doubt?
5. **Grant and revoke.** What stops working with Gabriel's change and what does not? Leave the privileges as intended. Write two attempts that must fail and one that must work, with the role and the code you expect.
6. **Recover.** Which backup do you use, where do you restore it and how does `pagos` get back into the database in use? Before reading “To compare”, write how many payments the restored database will have, which ones were lost and how many rows your query from question 1 will give when you finish.
7. **From other stages.** A script runs `copiar && avisar` (copy and notify). When does `avisar` not run? And: “if a turn is confirmed, it has a payment”. Which turn disproves that sentence, and which does not disprove it even though it has no payments?

### To compare (A)

**New fact, also prepared.** They restored Friday's backup into a new database, `ensayo`, and Thursday's into another, `jueves`:

```text
ensayo:  pagos, 5 rows, 3300 in total. turnos, 7 rows.
jueves:  turn 67, 5 crates, status pedido.
```

They moved `pagos` from `ensayo` to the database in use and entered by hand two payments that were on the printed sheet. The corrected query gave 8 rows.

Were you right? Explain the match or the difference, and what these facts do not show. **Write it before reading on.**

- **Query.** 61 comes out once, 62 three times, 64 once and 65 twice: 1 + 3 + 1 + 2 = 7. Missing are 63, which has no producer or payments, and 66 and 67, which have no payments. Three missing and three extra repeats: the total matches by chance. A query that works:

  ```sql
  SELECT t.id, p.nombre, SUM(g.monto) AS pagado
  FROM turnos AS t
  LEFT JOIN productores AS p ON p.id = t.productor
  LEFT JOIN pagos AS g ON g.turno = t.id
  GROUP BY t.id, p.nombre;
  ```

  It gives 7 rows: `LEFT JOIN` keeps every turn, the `id` of `productores` is not repeated, and `GROUP BY` gathers the payments of each turn again. 63, 66 and 67 are left with `NULL` in `pagado` (paid). Summing the payments separately, or making two queries, also counts. Classes 3, 4 and 5.
- **Add a rule.** Fabián's lets Abel into batch 21 twice, if the crates are different: adding columns makes it more tolerant. The right one: `UNIQUE (productor, tanda)`. It accepts (4, 21, 3), because Darío has no turn in that batch. It rejects (1, 21, 3). It can be added now, because no pair is repeated. It still lets through several turns with no producer in the same batch, because two `NULL`s do not count as equal: here that is needed, and someone has to check those turns once it is known whose they are. Classes 3, 1 and 8.
- **All or nothing.** Only the first change was made. The turn says `confirmado`; batch 22 has 28 left, which is 40 − 12, without the 6 taken off; and there is no payment for 67. It is what a cut after the first `UPDATE` would leave. That it was a cut is a deduction: someone may have changed the status by hand. The corrected program starts with `BEGIN`, ends with `COMMIT` only if all three went well and otherwise with `ROLLBACK`; it also checks that each `UPDATE` changed one row. Cut off after the second change, what was there before is left: `pedido`, 28 left and no payment. To show it you look at **all three** places from another connection. To repair it you need to know whether Corina paid: completing it or going back to `pedido` both leave the tables in agreement, and only one tells what happened. Classes 9 and 16.
- **Reconstruct.** On Wednesday at 19:00 it had 8, the new value in 91. On Thursday morning the log does not say: 8, 5 or another number, if more than one change is missing. 91 left it at 8 and 95 found it at 5. That proves that at least one change is missing, or that someone touched the log. It does not prove who or when, within that stretch. That leaves `duenia` and whoever administers the server: the others cannot turn the trigger off or write in `cambios`. The missing `id` numbers prove nothing: they may belong to other turns or to a `ROLLBACK`. Thursday's backup narrows the doubt. The new fact says 5: whatever was not recorded happened between Wednesday at 18:30 and Thursday at 13:00. Corina may have been right that morning. Class 15.
- **Grant and revoke.** It can no longer change turns that are already there. It still reads, and it still adds turns with any value: it can enter one that is **already confirmed**. What was intended:

  ```sql
  REVOKE INSERT, UPDATE ON turnos FROM agente;
  GRANT INSERT (productor, tanda, cajones) ON turnos TO agente;
  ```

  As `agente`, changing the status of 66 and adding a turn that gives `estado` must return `42501`. Adding one with the three intended columns must return `00000`. The same two failing attempts must work with `mostrador`: that is how you know the statement is well written. If you test the last one with (1, 21, 3) after adding the rule, you get an error from the rule, and that does not say the privilege is missing. Classes 14 and 13.
- **Recover.** Friday's: it is the newest one from **before** the deletion. Saturday's does not have `pagos`. It is restored into a new database and only that table is brought over, for example with `pg_dump -t pagos` from `ensayo`. Replacing the whole database would lose turn 68 and everything else that happened since Friday at 13:00. The payments come back with 5 rows: 800 + 500 + 500 + 900 + 600 = 3300. Payments 6 and 7 are missing, 1000 in total, and they are on the printed sheet. The query gives 8 rows, because there are now 8 turns. You also have to check that the table's foreign key and privileges came back. **It does not show** that there was no payment between 18:00 and 20:00 on Friday: it would be neither in the backup nor on the sheet. Class 14.
- **From other stages.** `avisar` does not run if `copiar` ends with a code other than 0. 67 disproves it, confirmed and with no payment. 63 and 66 do not: they are not confirmed, and the sentence does not talk about them.

---

## Case A2 · Variant (another day)

A rug laundry has two machines. Each one uses water from a 400-litre tank. This is its database on **Tuesday 4 May at 9:00**:

```text
clientes                    alfombras                 maquinas
id | nombre | telefono      id | cliente | metros     id | tanque | agua
 1 | Ema    | 555-0181      31 |       1 |      6     M1 |    400 |  210
 2 | Félix  | 555-0182      32 |       1 |      4     M2 |    400 |  220
 3 | Ema    | 555-0183      33 |       2 |      9
 4 | Gina   | 555-0184      34 |       3 |      5
                            35 |       4 |      7

lavados
 id | alfombra | maquina | litros | estado    | inicio    | fin
701 |       31 | M1      |     60 | terminado | Mon 09:30 | Mon 10:20
702 |       33 | M1      |     90 | terminado | Mon 10:40 | Mon 12:10
703 |       31 | M2      |     60 | terminado | Mon 11:00 | Mon 11:45
704 |       34 | M2      |     50 | en curso  | Tue 08:30 | NULL
705 |       32 | M1      |     40 | en curso  | Tue 08:35 | NULL
706 |       35 | M2      |     70 | terminado | Mon 15:00 | NULL
```

`clientes` are customers; `alfombras`, rugs, with their size in `metros`; `maquinas`, machines, with the water left in `agua`; and `lavados`, washes, with their start (`inicio`) and end (`fin`). A wash is `en curso` (under way) or `terminado` (finished).

The columns that name another table (`cliente`, `alfombra`, `maquina`) are foreign keys and cannot be missing. **Starting a wash is two changes that go together:** taking the litres off `agua` and recording the wash.

Today, at 8:50, a script tried to start a wash with `psql -f empezar.sql`, with no other options. This is its output:

```text
BEGIN
UPDATE 1
psql:empezar.sql:3: ERROR:  insert or update on table "lavados" violates foreign key constraint "lavados_alfombra_fkey"
DETAIL:  Key (alfombra)=(39) is not present in table "alfombras".
ROLLBACK
```

The file had four statements: `BEGIN`, an `UPDATE` that takes 60 off the water of `M1`, an `INSERT` of the wash and `COMMIT`. `psql` ended with code 0.

The Ema with number 3 says that her rug, 34, measures 8 metres and not 5. This is what `cambios` says about 34 (`antes` is before; `despues`, after). Whatever is done from the web page comes in with the role `web`, whoever it is:

```text
id | cuando    | rol | operacion | alfombra | metros_antes | metros_despues
12 | Mon 09:00 | web | INSERT    |       34 |         NULL |              8
14 | Mon 16:40 | web | UPDATE    |       34 |            8 |              3
15 | Tue 08:15 | web | UPDATE    |       34 |            3 |              5
```

Privileges: `web=arw` on the four tables and `etiquetas=r` on `clientes`, `alfombras` and `clientes_sin_telefono` (customers without phone), a view with `id` and `nombre`. The role `etiquetas` prints labels with the size and the name. It must not see phone numbers.

This afternoon they are moving the database to a new server. They made a backup with `pg_dump` on Monday at 22:00 and, as a rehearsal, they are going to restore it on that server, into an empty database, with `psql -X -d ensayo < copia.sql`. On the new server only the role `postgres`, the superuser, exists.

At the laundry they say:

- Hugo: “In the list of washes with the customer's name, Ema comes out four times. Use `SELECT DISTINCT` and that's it”.
- Iris: “So that nobody enters absurd times: `CHECK (fin > inicio)`”.
- Hugo: “The script ended with code 0 and it had its `COMMIT`: the water was taken off”.
- Iris: “Number 13 is missing in `cambios`. Someone deleted an entry”.
- Juana: “Let's take `SELECT` on `clientes` away from `etiquetas`, and `SELECT` on `lavados` away from `web`: `web` only writes there”.

1. **Query.** The list of washes that shows metres and name joins `lavados`, `alfombras` and `clientes`. How many rows does it give and why? What happens with Hugo's idea, if the columns are only `nombre` and `metros`? Then write a new query: per **customer**, how many finished washes they have, including whoever has none. How many rows must it give?
2. **Add a rule.** The laundry's rule: a `terminado` wash has its end time, later than the start time, and one that is `en curso` has none. `estado` admits only those two values. `estado` and `inicio` already have `NOT NULL`. What does Iris's idea let through? Write the rule, a row it accepts and another it rejects. Can it be added today?
3. **All or nothing.** How much water did `M1` have after the script, if it had 210 before? Which part of the output says so? And if the file had had no `BEGIN` or `COMMIT`? What would you look at to show it was not left halfway?
4. **Reconstruct.** What did 34 say on Monday at 12:00 and at 20:00? What do you answer about number 13? Can you know who put 3, and how big the rug is?
5. **Grant and revoke.** Say what stops working and what does not with each of Juana's two changes. Which would you make? Write one attempt that must fail and one that must work, with the role and the code you expect.
6. **Recover.** Before reading “To compare”, write what will happen in the rehearsal: which code it ends with, what will be right and what will not, how many metres 34 will say and what `etiquetas` will get when it asks for the names. Then they create the roles on the new server and `etiquetas` tries again **in the same database** `ensayo`: what does it get now? How would you do it properly?
7. **From other stages.** A file has permissions `-rw-r-----`, and an account is neither its owner nor in its group. Can it read it? And: a Python function returns `False` when it fails and the program does not look at that value. Which part of the 8:50 script is like that?

### To compare (A2)

**New fact, also prepared.** The rehearsal:

```text
$ psql -X -d ensayo < copia.sql
...
ERROR:  role "duenia" does not exist
ERROR:  role "web" does not exist
ERROR:  role "etiquetas" does not exist
...
exit code: 0

as postgres:   clientes 4, alfombras 5, maquinas 2, lavados 4; rug 34, 3 metres
as etiquetas:  FATAL:  role "etiquetas" does not exist

(they create the roles)
as etiquetas:  ERROR:  permission denied for view clientes_sin_telefono
```

Were you right? Explain the match or the difference, and what these facts do not show. **Write it before reading on.**

- **Query.** It gives 6, one per wash: each wash has a single rug, which exists, and each rug, a single customer. Ema comes out four times and that is right: they are three washes for number 1 and one for number 3. With `DISTINCT` on `nombre` and `metros`, 5 come out: 701 and 703 become a single one, and you still cannot see that there are two Emas. What is missing is the customer's `id`. The new query:

  ```sql
  SELECT c.id, c.nombre, COUNT(l.id) AS terminados
  FROM clientes AS c
  LEFT JOIN alfombras AS a ON a.cliente = c.id
  LEFT JOIN lavados AS l ON l.alfombra = a.id AND l.estado = 'terminado'
  GROUP BY c.id, c.nombre;
  ```

  It gives 4 rows, one per customer: Ema (1), 2; Félix, 1; Ema (3), 0; Gina, 1. With the status condition in `WHERE`, Ema 3 is lost. With `COUNT(*)` she shows up with 1. Grouping only by `nombre` gives 3 rows and mixes two people. Check: 2 + 1 + 0 + 1 = 4 finished washes. Classes 4 and 5.
- **Add a rule.** Iris's idea lets through a `terminado` with no end, because the comparison with `NULL` is not false, and an `en curso` with an end. One way to write it:

  ```sql
  CHECK ((estado = 'en curso' AND fin IS NULL)
      OR (estado = 'terminado' AND fin IS NOT NULL AND fin > inicio))
  ```

  It accepts a wash under way with no end. It rejects a finished one with no end, or one that ends before it starts. It cannot be added today: row 706 does not meet it and the database rejects the change. First you have to find out what time it finished. Making up a time leaves the rule happy and the table false. Classes 3, 8 and 16.
- **All or nothing.** It had 210. The `INSERT` failed and left the transaction aborted; the final `COMMIT` replied `ROLLBACK`, and that also undid the `UPDATE 1`. Without `BEGIN` or `COMMIT`, each statement is saved on its own: 150 litres and no wash would be left. Code 0 says that `psql` reached the end of the file. To show it you look at both places: 210 in `maquinas` and no new wash. There is one more check: 400 − 60 − 90 − 40 = 210, so the water agrees with the washes recorded. Classes 9 and 14.
- **Reconstruct.** At 12:00, 8; at 20:00, 3. The three entries fit together and with today's 5. The 13 does not prove a deletion: it may belong to another rug, because this is only the part about 34, or to a change that ended in `ROLLBACK`. You know that the 3 came in with the role `web`, not which person wrote it. And the log says what was entered, not how big the rug is: for that you have to measure it. The fact that everything fits does not prove that everything is there either. Class 15.
- **Grant and revoke.** Taking the `clientes` table away from `etiquetas` is right. It stops reading the phone numbers; it still sees the names through the view, which reads with `duenia`'s privileges. If one of its programs queries the table directly, it breaks: you have to check that first. Taking `SELECT` on `lavados` away from `web` breaks its work: `UPDATE lavados SET estado = 'terminado' WHERE id = 704` gives `42501`, because finding the row means reading `id`. Adding a new wash still works, and so does an `UPDATE` with no `WHERE` that reads nothing, which is precisely the most dangerous one. A pair that works, as `etiquetas`: `SELECT telefono FROM clientes`, `42501`; `SELECT nombre FROM clientes_sin_telefono`, `00000`. Classes 14 and 13.
- **Recover.** It ends with code 0 even though there were errors. The rows are there and so are the tables' rules. There is no owner and there are no privileges, because those commands name roles that do not exist. The tables say what was there on Monday at 22:00: 4 washes, because 704 and 705 are from Tuesday, and 34 with 3 metres, which is what the log said for 20:00. They are two different routes that agree. `etiquetas` cannot log in. Creating the role afterwards changes the error and does not fix it: the commands that failed are not repeated. Done properly: create the roles first, restore into another empty database with `-v ON_ERROR_STOP=1 -1`, and test with each role. And for the real move, a new backup, made with the programs stopped. **It does not show** how long the move will take or that today's backup is any good. Class 14.
- **From other stages.** It cannot: it gets the last three permissions, which are empty. Code 0 is like that: the script carries on if nobody looks at the output.

---

## Case B · Everything has been delivered

A pasta factory takes orders in two ways. At the front desk a person enters them. Messages are entered by an agent, which records the message number: **each message is a single order**. Each order reserves its kilos, which are taken off `quedan`; if it is cancelled, they go back. This is the database on **Thursday 10 June at 11:00**:

```text
clientes                   fideos
id | nombre | telefono     id | tipo      | hechos | quedan
 1 | Lalo   | 555-0191     F1 | tirabuzón |     40 |     15
 2 | Mirta  | 555-0192     F2 | moño      |     20 |      8
 3 | Nino   | 555-0193     F3 | cinta     |     12 |      4
 4 | Olga   | 555-0194

pedidos                                                    entregas
 id | mensaje | cliente | fideo | kilos | estado           id | pedido | dia
401 |    9001 |       1 | F1    |    10 | reservado         1 |    401 | Wed 09
402 |    9002 |       2 | F2    |     6 | reservado         2 |    403 | Wed 09
403 |    NULL |       2 | F2    |     6 | reservado         3 |   NULL | Wed 09
404 |    9001 |       1 | F1    |    10 | reservado
405 |    NULL |       3 | F3    |     8 | anulado
406 |    9005 |       4 | F3    |     8 | reservado
407 |    NULL |       1 | F1    |     5 | reservado
```

`clientes` are customers; `fideos`, types of pasta, with the kilos made (`hechos`) and left (`quedan`); `pedidos`, orders; and `entregas`, deliveries. An order is `reservado` (reserved) or `anulado` (cancelled).

Everything that names another table is a foreign key. `entregas.pedido` may be missing, if whoever delivers did not write the number down. Mirta confirms that she placed two equal orders: one by message and another at the front desk.

The agent records like this, inside a transaction. The values are those of each message:

```sql
BEGIN;
UPDATE fideos SET quedan = quedan - 3 WHERE id = 'F3' AND quedan >= 3;
INSERT INTO pedidos (mensaje, cliente, fideo, kilos) VALUES (9011, 1, 'F3', 3);
COMMIT;
```

If any statement gives an error, it runs `ROLLBACK`. It looks at nothing else.

This is what `cambios` says about orders 402 and 406 (`antes` is before; `despues`, after):

```text
id | cuando       | rol       | operacion | pedido | kilos_antes | kilos_despues
47 | Tue 08 09:10 | agente    | INSERT    |    402 |        NULL |             4
49 | Tue 08 15:25 | mostrador | UPDATE    |    402 |           4 |             9
52 | Wed 09 08:05 | agente    | INSERT    |    406 |        NULL |             8
54 | Wed 09 13:30 | agente    | UPDATE    |    402 |           9 |             6
```

Privileges on `clientes`. `mostrador` is the front desk; `agente`, the agent:

```text
duenia=arwdDxtm/duenia
mostrador=arw/duenia
agente=r/duenia
=r/duenia
```

What is intended: `agente` and `lectura` (read-only) see the names and not the phone numbers. That is what the view `clientes_sin_telefono` (customers without phone) is for, and both already have `SELECT` on it.

At the factory they say:

- Nora: “I looked for reserved orders still to be delivered and nothing came out. Everything has been delivered”. Her query:

  ```sql
  SELECT id FROM pedidos
  WHERE estado = 'reservado' AND id NOT IN (SELECT pedido FROM entregas);
  ```

- Otto: “401 and 404 are the same message, entered twice. With `UNIQUE (cliente, fideo, kilos)` it won't happen again”.
- Otto: “With `quedan >= 3` in the `UPDATE`, you can't reserve too much”.
- Olga, on the phone: “I ordered 5 kilos, not 8. Someone changed it on me”.
- Pilar: “`REVOKE SELECT ON clientes FROM agente`, and the agent stops seeing phone numbers”.

1. **Query.** Why does Nora's query return nothing? Write one that shows the reserved orders with no delivery recorded, with the customer's name and the type of pasta. How many rows must it give, and which ones? What can you not claim about them?
2. **Add a rule.** What is wrong with Otto's rule? Write the right one, a row it accepts and another it rejects. What has to be done before adding it, with which of the two orders, and which number in another table changes?
3. **All or nothing.** There are 4 kilos of `F3` left. Two copies of the agent handle messages 9011 and 9012 at the same time, 3 kilos each. The second one reaches the `UPDATE` before the first commits. In PostgreSQL, the second `UPDATE` waits for the first to finish and checks its condition again. Tell step by step what each one gets and what is saved. Which calculation shows that it is wrong? What is the program missing? And if the first one is cut off just before its `COMMIT`, what is left?
4. **Reconstruct.** How many kilos did 402 have on Tuesday at 18:00, and who left it at 6? What do you answer Olga with the log? Nora says that on Wednesday at 11:00 she lowered 402 to 2, saw `UPDATE 1`, and that the log “swallowed it”: what may have happened?
5. **Grant and revoke.** What does Pilar's change do? Write what is needed to get to what was intended. What stops working and what does not? Write one attempt that must fail and one that must work, with the role and the code you expect.
6. **Recover.** At 12:00 they put the repeated order, the rule and the privileges right. At 15:00 they record the delivery of 407. At 16:00, by mistake, they delete the table `entregas`. The last full backup is from today at 2:00, and nobody had changed anything from last night until 12:00. Nora proposes replacing the database in use with that backup. Before reading “To compare”, write what the backup will have when you restore it into a new database: deliveries, orders, `quedan` for `F1`, what happens if message 9001 is entered again and whether the agent sees phone numbers. What would you do?
7. **From other stages.** An agent gets a timeout, does not know whether its request went in and sends it again. What should the request have so that repeating it does no harm? And: what was affected by the repeated order, confidentiality, integrity or availability?

### To compare (B)

**New fact, also prepared.** They restored the 2:00 backup into `ensayo`:

```text
entregas 3, pedidos 7, F1: 15 left
INSERT with message 9001, as agente:       INSERT 0 1
SELECT telefono FROM clientes, as agente:  4 rows
```

They brought only `entregas` to the database in use and recorded the delivery of 407 again. There, the same `INSERT` gives `23505` (repeated value) and the same `SELECT`, `42501`.

Were you right? Explain the match or the difference, and what these facts do not show. **Write it before reading on.**

- **Query.** The list from `entregas` has a `NULL`. For 402, “it is not in the list” stays at “unknown”, and `WHERE` lets through only what is true. With that list no row can come out. One that works:

  ```sql
  SELECT p.id, c.nombre, f.tipo
  FROM pedidos AS p
  JOIN clientes AS c ON c.id = p.cliente
  JOIN fideos AS f ON f.id = p.fideo
  LEFT JOIN entregas AS e ON e.pedido = p.id
  WHERE p.estado = 'reservado' AND e.pedido IS NULL;
  ```

  They are 4: 402, 404, 406 and 407. The calculation: 7 orders, minus 1 cancelled, minus 2 with a delivery. The joins with `clientes` and `fideos` neither add nor remove rows: each order has one of each. You cannot claim that all four are undelivered: delivery 3 belongs to some order and nobody knows which. Classes 3, 4 and 16.
- **Add a rule.** Otto's would reject Mirta's two orders, which are legitimate. Besides, it cannot be added today, because of those two and the repeated one. The right one: `UNIQUE (mensaje)`. It accepts another front desk order, with no message, and rejects another with 9001. First the repeated one has to be sorted out. It is best to delete 404: 401 has the delivery. Cancelling it is not enough, because the row still has 9001. And 10 kilos go back to `F1`: from 15 to 25, because the repeated entry had taken them off too. All in one transaction. The rule does not stop a message that the person repeated under another number. Classes 3, 1, 8 and 16.
- **All or nothing.** The first one takes its kilos off and 1 is left. The second one waits. When the first commits, the database checks the condition again: 1 does not reach 3, and it replies `UPDATE 0`. That is not an error, so the program goes on, records the order and commits. That leaves 1 kilo and **two** orders of 3. The calculation: 12 made, and 1 + 8 + 3 + 3 = 15. Otto is half right: `quedan` does not drop too far, and too much is reserved all the same. What is missing is looking at how many rows the `UPDATE` changed and, if it was not one, `ROLLBACK`. If the first is cut off before the `COMMIT`, nothing of it is left; the second gets `UPDATE 1` and reserves correctly. Classes 9 and 10.
- **Reconstruct.** On Tuesday at 18:00, 9. A connection with the role `agente` left it at 6; the reason is not there. To Olga: the order came in with 8 and nobody changed it afterwards, according to the log. The fact that it came in with 8 does not say that she ordered 8: you have to read message 9005. Nora may have ended in `ROLLBACK`, or closed without `COMMIT`: the `UPDATE 1` and the entry were undone together. The 53, which is missing and falls at that time, may be that or the change to another order: it does not prove it. The chain has no gaps: 54 found 9, which is what 49 had left. Classes 9 and 15.
- **Grant and revoke.** It changes nothing: the agent still reads through the `PUBLIC` line. `REVOKE SELECT ON clientes FROM PUBLIC` is needed too. With both, `agente` and `lectura` stop reading the table and still see the names through the view. `mostrador` loses nothing, because it has its own privilege. Any other role that read the table through `PUBLIC` no longer can, and you have to see whether one of them needed it. As `agente`: `SELECT telefono FROM clientes`, `42501`; `SELECT nombre FROM clientes_sin_telefono`, `00000`. The same `SELECT telefono`, with `mostrador`, must work. Classes 14 and 13.
- **Recover.** The backup is from before the repairs and undoes them: 404, the 15 kilos and the `PUBLIC` privilege come back, and the rule is not there. That is why 9001 gets in again and the agent sees the phone numbers. It has 3 deliveries; the one for 407 is later. It is best to restore into a new database, bring over only `entregas` and record the one for 407 again. The three rows get in, because orders 401 and 403 are still there. **It does not show** that no other delivery made between 2:00 and 16:00 is missing: you have to ask whoever delivers. Afterwards it pays to make a new backup, with the repairs inside. Classes 14 and 16.
- **From other stages.** An identifier of its own, the same in both attempts: the message number, if the database does not let it repeat. Integrity was affected: the database states an order that never existed.

---

## Case B2 · Variant (another day)

A neighbourhood organizes a carnival, with *murgas* (carnival troupes) performing on two stages. This is the database as printed on **Friday 5 February at 10:00**:

```text
murgas                     funciones                                     ventas
id | nombre | telefono     id | escenario | dia        | vendidas        id | codigo | funcion | entradas
 1 | Andén  | 555-0161     81 | plaza     | 2027-02-06 |      120         1 | V1     |      81 |       50
 2 | Bruma  | 555-0162     82 | estación  | 2027-02-06 |       60         2 | V2     |      81 |       70
 3 | Calma  | 555-0163     83 | plaza     | 2027-02-13 |        0         3 | V3     |      82 |       60

actuaciones
id | funcion | murga | minutos | estado
 1 |      81 |     1 |      30 | aprobada
 2 |      81 |     2 |      45 | aprobada
 3 |      82 |     3 |      40 | aprobada
 4 |      82 |     1 |      30 | pedida
 5 |      82 |     2 |      35 | pedida
```

`funciones` are shows, with the tickets sold in `vendidas`; `ventas`, sales, with the number of tickets in `entradas`; and `actuaciones`, performances, which are `pedida` (requested) or `aprobada` (approved).

Whatever names another table is a foreign key and cannot be missing. `codigo` is unique. **Selling is two changes that go together:** recording the sale and adding the tickets to `vendidas`.

The sales program does this, in this order: `BEGIN`, the `INSERT`, the `UPDATE`, sends an email that says “Purchase confirmed”, and `COMMIT`. Today at 9:40 the connection was cut in the middle of sale `V4`, of 20 tickets for show 82. The program does not know whether it managed to commit. The email went out.

The trigger that writes `cambios` runs with `duenia`'s privileges and, in the `rol` column, it stores `current_user`. About the minutes it says (`antes` is before; `despues`, after):

```text
 id | cuando       | rol    | operacion | actuacion | minutos_antes | minutos_despues
301 | Mon 01 11:00 | duenia | INSERT    |         4 |          NULL |              45
305 | Wed 03 17:20 | duenia | UPDATE    |         4 |            45 |              20
309 | Thu 04 19:45 | duenia | UPDATE    |         4 |            20 |              30
310 | Fri 05 09:00 | duenia | UPDATE    |         2 |            40 |              45
```

Privileges on `actuaciones`: `web=arw` and `agente=arw`. There are no column privileges. What is intended for `agente`: reading the performances and correcting the minutes. It does not add or approve.

In the organization they say:

- Quique: “I made the summary per show. Show 81 sold 240 tickets”. His query:

  ```sql
  SELECT f.id, SUM(a.minutos) AS minutos, SUM(v.entradas) AS entradas
  FROM funciones AS f
  JOIN actuaciones AS a ON a.funcion = f.id
  JOIN ventas AS v ON v.funcion = f.id
  GROUP BY f.id;
  ```

- Rita: “Two new rules: a murga performs only once per show, and the performances in a show do not add up to more than 90 minutes. Both with constraints”.
- Sergio: “If the email went out, the sale was saved”.
- Rita: “The owner changed the minutes of number 4: the log says so”.
- Quique: “With `REVOKE UPDATE (estado) ON actuaciones FROM agente`, the agent no longer approves”.

1. **Query.** How many rows does Quique's join build **before** grouping, and what happens with each show? Correct the summary: per show, minutes and tickets, including the ones that have nothing. You may use more than one query. How many rows must it give and which total do you check it against? Then write one that joins three tables and shows each performance with the murga's name and the day: how many rows does it give, and why?
2. **Add a rule.** Which of Rita's two rules can be written with a constraint on these columns and which cannot? Write the one that can, a row it accepts and another it rejects. Who takes care of the other one, and how can you see whether it holds today?
3. **All or nothing.** What may have been left in the database of sale `V4`? With the 10:00 database, what was left, and which two facts show it? What has to be done before repeating it? What would you change in the program's order, and which problem stays the same?
4. **Reconstruct.** How many minutes did performance 4 have on Thursday at noon? What do you answer Rita? What would you change in the log, and what happens with what is already recorded?
5. **Grant and revoke.** What stops working with Quique's change and what does not? Leave the privileges as intended. Write two attempts that must fail and one that must work, with the role and the code you expect.
6. **Recover.** On Friday at 11:00, `web` ran `UPDATE actuaciones SET minutos = 30`, with no `WHERE`, and committed. There is a backup from 3:00 that day. Between 10:00 and 11:00 there were no other changes. The trigger records row changes, and not the dropping of a table. Before reading “To compare”, write how many minutes each performance has in the backup and which ones the log will show as the previous value of that `UPDATE`. Which one would you use to recover the minutes, and why? And if instead they had deleted the table with `DROP TABLE`?
7. **From other stages.** Someone says: “The log has a single name, so a single person did it”. Which fact would be needed to support that? And: what does `print(total)` show if `total` starts at 0 and each number in `[50, 70]` is added to it **twice**?

### To compare (B2)

**New fact, also prepared.** The minutes of the five performances, from 1 to 5:

```text
3:00 backup, restored into another database:              30, 40, 40, 30, 35
previous value in entries 311 to 315, from 11:00:         30, 45, 40, 30, 35
```

In all five entries, the new value is 30.

Were you right? Explain the match or the difference, and what these facts do not show. **Write it before reading on.**

- **Query.** It builds 7: 81 has 2 performances and 2 sales, 2 × 2 = 4; 82, 3 × 1 = 3; 83 does not come out. In 81 both sums are doubled: 150 minutes instead of 75 and 240 tickets instead of 120. In 82, the minutes come out right, 105, and the tickets are counted three times: 180 instead of 60. The sales and the performances have nothing to do with each other, and the join builds every combination. The clearest way is two queries:

  ```sql
  SELECT f.id, SUM(a.minutos) AS minutos
  FROM funciones AS f LEFT JOIN actuaciones AS a ON a.funcion = f.id
  GROUP BY f.id;

  SELECT f.id, SUM(v.entradas) AS entradas
  FROM funciones AS f LEFT JOIN ventas AS v ON v.funcion = f.id
  GROUP BY f.id;
  ```

  Each one gives 3 rows, one per show; 83, with `NULL`. The totals are checked without joining: 180 minutes in `actuaciones` and 180 tickets in `ventas`. `SUM(DISTINCT …)` does not work: it would merge two equal sales. The one with three tables joins `actuaciones` with `murgas` and with `funciones` and gives 5, one per performance, because each one has a single murga and a single show. Classes 4 and 5.
- **Add a rule.** “Only once per show” can be written: `UNIQUE (funcion, murga)`. It accepts (81, 3) and rejects (81, 1). The 90-minute one cannot: other rows have to be added up, and a `CHECK` looks only at the one coming in. The program takes care of it, inside the transaction, and it is checked with a query that groups by show and lists the ones that add up to more than 90. Today it lists 82: 40 + 30 + 35 = 105. If two sessions add at the same time, both may see that there is room: the show's row has to be locked. Changing the design so that the rule becomes a different kind of rule also counts, if you explain how. Classes 3, 8 and 10.
- **All or nothing.** Either both changes are there or neither is: it is a transaction. At 10:00 neither is there: there is no sale `V4`, and 82 has 60 sold, the same as its sales add up to. Looking at only one of the two is not enough to know that it is whole. The email proves nothing: it went out before the `COMMIT`, and `ROLLBACK` does not bring it back. Before repeating, you look for the code `V4`; since it is not there, it can be sold again with the same code. The email goes after the `COMMIT`. One problem remains: if it is cut off between the two, there is a sale and no email. That is an easier mistake to repair, because the database knows which sales there are. Classes 9 and 10.
- **Reconstruct.** On Thursday at noon, 20: 305 left it there and 309 found it there. Rita's claim does not hold: with `current_user`, the function always records `duenia`, whose privileges it runs with. It could have been anyone with the privilege: `web`, `agente` or `duenia` herself. `session_user` has to be stored. What is already recorded cannot be fixed: that fact was not kept, and changing it by hand would be making it up. The before and after values are still useful. Class 15.
- **Grant and revoke.** Nothing stops working. The privilege is granted on the whole table, and taking away one column does not shrink it: the agent still approves. What was intended:

  ```sql
  REVOKE INSERT, UPDATE ON actuaciones FROM agente;
  GRANT UPDATE (minutos) ON actuaciones TO agente;
  ```

  It keeps `SELECT`, which it needs to find the row. As `agente`, changing the `estado` of 4 and adding a performance must give `42501`; changing the minutes of 4 must give `00000`. With `web` all three work. Classes 14 and 13.
- **Recover.** The backup says 40 for number 2, because the change to 45 is from 9:00. The log says 45: it kept what was there just before. The log is the better choice: with the backup the 9:00 change is lost. The other four agree by two different routes, and that gives confidence. The repair touches `minutos` in one transaction, and the two performances that already had 30 do not change. With `DROP TABLE` the trigger records nothing, because it fires on row changes: you would need the backup, restored into another database, and then to redo the 9:00 change from entry 310. **It does not show** that those minutes are the ones each murga asked for. Classes 14, 15 and 16.
- **From other stages.** Each person would have to log in with their own account and the log would have to store that account: neither is the case here. It shows 240, like Quique's sum.
