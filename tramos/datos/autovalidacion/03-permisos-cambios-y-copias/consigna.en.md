---
original: 9aab6be437e6
---

# Challenge 3 · Review who can change what, reconstruct a change and recover the data from a backup

It covers classes 13 to 15 and can be solved with what you have seen up to class 15.

**If you did only the essential classes, there is a shorter version.** Part 1 uses class 13, and parts 2 and 3 use class 15. They are to go deeper: you can skip them. Do part 4, the one about Thursday's copy. Validate with “essential”.

In a gliding club someone changed the inspection date of all the gliders at once. You review the permissions, reconstruct what each date said, repair the table without losing the later work and decide whether a backup is any good. You validate your work with an agent or with the solution for comparing. You do not have to wait for anyone.

- **Help allowed: documentation.** The class readings and the documentation of [PostgreSQL](https://www.postgresql.org/docs/17/ddl-priv.html) and [SQLite](https://www.sqlite.org/lang.html) are fine. The assistant comes in only to validate.
- **Where to do it.** Parts 1 and 4, by reading saved PostgreSQL output. Parts 2 and 3, in SQLite. You do not need a virtual machine.
- **How long it takes.** Between two and three hours. It is an estimate: we have not measured it yet. You can stop at the end of any part and there is no limit on attempts.
- **It blocks nothing.** You can go on to class 16 or to the project even if you have not finished it.

## The case

Fictional case. A gliding club keeps its gliders, pilots and bookings in PostgreSQL. The names are in Spanish. The column `revision` says on which day the glider is due for its next inspection at the workshop: from that day on it does not fly until it is inspected. If it is empty, it does not fly either.

| Table or view | Columns |
| --- | --- |
| `planeadores` (gliders) | `matricula` (registration), `tipo` (type), `revision` (inspection) |
| `pilotos` (pilots) | `numero`, `nombre` (name), `celular` (cell phone) |
| `pilotos_publicos` (public pilots) | view of `pilotos` with `numero` and `nombre` |
| `reservas` (bookings) | `id`, `dia` (day), `planeador`, `piloto`, `estado` (status): `pedida` (requested), the default value, or `confirmada` (confirmed) |
| `cambios` (changes) | the log: `id`, `cuando` (when), `rol` (role), `operacion`, `planeador`, `revision_antes` (before), `revision_despues` (after) |

Every time someone adds, changes or deletes a row in `planeadores`, a trigger writes an entry in `cambios`. Its function is `SECURITY DEFINER` and stores `session_user`, as in class 15. A **trigger** is a rule in the database that runs a function by itself every time a table changes. A **view** is a saved query that you read as if it were a table.

This is what each role needs:

- **`jefatura`** (management) owns everything. Nobody uses it in everyday work.
- **`torre`** (tower) is the office program, and three people use it with the same role. It reads, adds and corrects gliders and pilots, and reads the view. It reads and makes bookings, and corrects any of their data, including the status. It deletes nothing.
- **`pizarra`** (board) is the screen in the hangar. It reads gliders, bookings and the names of the pilots, through the view. It changes nothing.
- **`asistente`** (assistant) is an agent that answers messages. It reads the same as the board and makes bookings giving only the day, the glider and the pilot. It does not confirm them, neither when making them nor later, and it does not change gliders.
- **`cambios`** is written only by the trigger and read only by `jefatura`.

Today is **Friday, October 15, 2027**. Every night at 23:00 a backup is made. On Thursday they noticed that almost all the gliders had the same inspection date: 2028-09-01. The workshop did not give that date for any of them.

## The files

- [`salidas.txt`](salidas.txt) (outputs): today’s permissions, five attempts and the test of Thursday’s backup. It is output from PostgreSQL 17, in sections A, B and C. The notes are in Spanish: `rol torre:` is the role that tries, `código` is the code it gave, `iguales` means the rows are the same, and the “recorte” line says that two internal results of the backup were left out.
- [`datos.sql`](datos.sql): for SQLite. It has `planeadores` as it is today, `cambios` since Monday night and what restoring the Monday, Tuesday and Wednesday backups gave: `copia_lunes`, `copia_martes` and `copia_miercoles`.
- [`postgres.sql`](postgres.sql): **optional**. If you have the virtual machine from class 13, it builds the database so that you can test your permissions. The beginning says how to use it and how to delete it.

From this challenge’s folder:

```sh
sqlite3 aeroclub.db < datos.sql
sqlite3 -box -nullvalue NULL aeroclub.db
```

The second command opens the console. If you do not have `sqlite3`, with Python 3.12 or newer `python3 -m sqlite3 aeroclub.db` opens another one: paste the text of `datos.sql` there. On Windows, where it says `python3` try `py`. To start again, delete `aeroclub.db`.

## What to do

**1. Just the right permissions.** With section A of `salidas.txt`, compare what each role has with what it needs. Hand in:

- each difference, saying whether something is extra or missing, and in which part of the output it can be seen;
- the `GRANT` and `REVOKE` commands that leave each role with what it needs, no more and no less;
- for each difference, an attempt that shows it: the role, the statement, the code it gives today and the one it has to give afterwards;
- two attempts that work today and have to keep working.

If you cannot run them, the codes are predictions: write that down.

**2. What each date said.** With queries in SQLite:

- for each of the six gliders in the mass change, what date it had just before. Compare what the log says with what the last earlier backup gives, plus the changes recorded between that backup and that moment;
- there is one where they do not match: which one it is, what is proved and what is not;
- which role appears in the mass change, what else supports it and what cannot be claimed about who did it.

**3. Repair.** `jefatura` decided on three rules:

- a date comes back only if the two pieces of evidence from part 2 match;
- if they do not match, it is left empty (`NULL`), and the glider does not fly until the workshop looks at it;
- what `torre` changed **after** the mass change stays as it is.

Write `reparar.sql` (“repair”), which leaves `planeadores` like that and either finishes entirely or changes nothing. Show the table before and after. Also say what would be lost, and what would come back, if Tuesday’s backup replaced the whole table.

**4. Thursday’s backup.** On Thursday the backup was made with a different command, and someone tested it in a new database. It is section C of `salidas.txt`. They wrote: “All three tables have the same rows, the permissions on the tables are there and `psql` finished with code 0. We can go back to work with this backup”. Hand in:

- what is true in what they wrote;
- everything that is missing in `prueba` (test), and where it can be seen;
- two things from everyday work that would stop working or stop being recorded;
- how you would make the backup and what you would check after restoring it.

## What you have to achieve

1. **The permissions are just right.** All the differences are there, the commands correct them without breaking what each role needs, and each one has an attempt that shows it (part 1).
2. **The change is reconstructed.** Each date comes from evidence that can be looked at again, and you do not claim more than that evidence says (part 2).
3. **The repair recovers without losing.** The table ends up as the three rules ask and you know what would have happened with the whole backup (part 3).
4. **Thursday’s backup is judged correctly.** You say what it has, what it lacks and how to make one that is enough (part 4).

## What you hand in

A single text with the four parts, the commands, the queries and their results.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished:** the results are inside.
2. Paste it into the assistant you use. Fill in the line “Version I did” near the top. A free one will do. When it asks for your work, paste your four parts, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”** (or **“not applicable”**, if you did the essential version), with a specific fact. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**The agent can be wrong**, even when it sounds sure: it can misread a permission, say it tested something in PostgreSQL without having it, or approve too much. Do not believe it without looking:

- **If it disputes a permission,** ask for the letter, the role and the column of the output where it is. Look for it yourself in section A.
- **If it disputes a date,** ask for the `id` of the entry and the row of the backup. Look for them in your database.
- **If it says your repair leaves something wrong,** run your file on a freshly loaded database and look at that registration.
- **If it says “achieved” for part 1,** ask which of your commands fixes each difference.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the differences, the commands, the final table and how to decide whether your explanations are enough. It is enough to complete the challenge. Open it once your work is finished.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and, for each one, you have the specific fact that shows it and you have checked it. There is no averaging: if one is “not yet”, fix it and validate again. In the essential version, whatever is “not applicable” does not count.

## If you get stuck

- **You do not know how to read a line of the permissions.** The letters are in [reading 3 of class 13](../../clases/13-roles-y-permisos/lectura-3.en.md). Look at both permission columns, not only the first.
- **You cannot find all the differences.** Make the table of role by table with what each one needs before you look at the output again. A permission can also be missing.
- **You do not know which code to expect.** Go back to [reading 2 of class 13](../../clases/13-roles-y-permisos/lectura-2.en.md).
- **A date in the log is not in Tuesday’s backup.** See whether there is an entry between the backup and the mass change. Go back to [reading 1 of class 15](../../clases/15-registros-de-auditoria/lectura-1.en.md).
- **No entry explains the difference.** Perhaps that is what has to be said. Go back to [reading 3 of class 15](../../clases/15-registros-de-auditoria/lectura-3.en.md).
- **In part 4 everything seems fine.** Read the only line with `ERROR` and compare what there is in each database. Go back to [reading 2 of class 14](../../clases/14-copias-que-se-restauran/lectura-2.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case, the data and the tables are our own. The permission letters and the use of `GRANT` and `REVOKE`, from [§5.8](https://www.postgresql.org/docs/17/ddl-priv.html) of the PostgreSQL 17 documentation, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
