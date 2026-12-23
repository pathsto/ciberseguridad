---
original: ca02bf0f8bd3
---
# The last drill

**Help allowed: documentation** in parts 1 to 5: the class texts and the PostgreSQL documentation. It's for looking up how to write something, not for getting the prediction done for you. In part 6, **no help**. Everything is free and needs no account.

It takes 150 minutes in six parts. You can stop at the end of any of them and go on another day with what you saved under “To pick up again”.

**Choose a route** and write it down:

- **With a virtual machine:** a Linux of your own with PostgreSQL and two windows open. The steps are written for Debian 13. You do everything.
- **Without a virtual machine:** you write the same predictions and the same fixes. Where it says “run”, you read the saved transcript named there. They are real sessions, run with this lab. Write “read in a transcript”, not “run”.

**Before running anything or opening a transcript**, write what you expect. **Afterwards**, compare and explain the difference.

## 1. Follow “Read Committed Isolation Level” (20 min)

Open [§13.2.1 of the PostgreSQL documentation](https://www.postgresql.org/docs/17/transaction-iso.html#XACT-READ-COMMITTED). Read the first two paragraphs and the one that starts with “Because Read Committed mode starts each command with a new snapshot”. You don't need the ones about `INSERT ... ON CONFLICT` or `MERGE`.

1. Which sentence says that two `SELECT`s in the same transaction can give different results? Copy it and tell it in your own words.
2. The second paragraph talks about a “second updater”. What does it do if the first one cancels? And if it commits?
3. Which part of the statement is checked again, and on which version of the row?
4. What does it say that whoever used `SELECT FOR UPDATE` and had to wait gets?

If the page doesn't open, use the three readings to answer and write that down.

**To pick up again:** save the four answers.

## 2. Predict step by step (20 min)

On paper. Fictional case: it's the same caving group. There is **one** drill left, item 1, and the table `prestamos` (loans) is empty. Ema asks for it in window A and Ciro, in B. Both type the same thing: look, subtract, record the loan and commit.

Complete the table. Under “waits”, write yes or no.

| Step | Window | Statement | What it answers | Waits? |
| --- | --- | --- | --- | --- |
| 1 | A | `BEGIN;` | | |
| 2 | A | `SELECT disponibles FROM equipos WHERE id = 1;` | | |
| 3 | B | `BEGIN;` | | |
| 4 | B | `SELECT disponibles FROM equipos WHERE id = 1;` | | |
| 5 | A | `UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 1;` | | |
| 6 | A | the same `SELECT` | | |
| 7 | B | the same `SELECT` | | |
| 8 | A | `INSERT INTO prestamos VALUES (1, 'Ema');` | | |
| 9 | B | `UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 1;` | | |
| 10 | A | `COMMIT;` | | |
| 11 | B | the same `SELECT` | | |
| 12 | B | `INSERT INTO prestamos VALUES (1, 'Ciro');` | | |
| 13 | B | `COMMIT;` | | |

Then write:

1. What `disponibles` is going to say and how many rows `prestamos` is going to have.
2. Which number B decided with, and in which step it stopped being valid.
3. The control count: available + loans has to give 1. What is it going to give?

**To pick up again:** save the table without correcting it. Corrections go next to it.

## 3. Run the failure (40 min)

**With a virtual machine.** In the virtual machine, with a user who can use `sudo`:

```sh
sudo apt update
sudo apt install postgresql git python3
git clone https://github.com/pathsto/ciberseguridad.git
cd ciberseguridad/tramos/datos/labs/10-dos-sesiones
bash preparar.sh
bash base.sh arrancar
```

You need the `git clone` only if you don't have the path there yet. `base.sh` creates a database of your own inside `trabajo/`, with your user and without opening network ports. It doesn't use the general database that Debian leaves running when PostgreSQL is installed.

Open two windows in that folder. On a machine with no desktop, you can go from one screen to another with [left Alt and F1 to F6](https://www.debian.org/doc/manuals/debian-reference/ch01.en.html#_virtual_consoles): log in with your user on two of them. In the first one run `bash base.sh consola A` and in the second, `bash base.sh consola B`.

1. Do the thirteen steps of your table, one at a time, in that order and in the window it says. Write down each answer before going to the next one.
2. When you finish, in either of them: `SELECT * FROM equipos;` and `SELECT * FROM prestamos;`.
3. Compare with your prediction and do the control count. Is that count enough to notice the failure? If not, what other value shows it?
4. Run `bash base.sh de-nuevo` in a third window, or leave a console with `\q` and go back in. Repeat everything with a single change: in steps 5 and 9 type `UPDATE equipos SET disponibles = 0 WHERE id = 1;`. It's what a program does when it read 1, subtracted on its own and saves the result. **Before that**, write what is going to change at the end. Which of the two failures is harder to notice, and why?

**If something fails, don't go on to the next step:**

- A window doesn't answer and it isn't step 9: the other one has an open transaction on that row. Close it there with `ROLLBACK;`. You can also cut the wait with Ctrl+C.
- The prompt shows `A!>`: there was an error and the transaction accepts nothing else. Type `ROLLBACK;`, run `de-nuevo` and start again from step 1.
- The prompt ends in `..>`, for example `A*..>`: the semicolon is missing. Type it and press Enter. If nothing changes, a quote was left open: press Ctrl+C and type the command again.
- `de-nuevo` says it couldn't (`No pude`): there is an open transaction. Type `ROLLBACK;` in both windows.
- `base.sh` can't find PostgreSQL or can't start the database: read the message and the end of `trabajo/base.log`. If you can't solve it, go on without a virtual machine and write that down.

**Without a virtual machine.** Compare your table with `1-falla.txt` and point 4 with `2-numero-calculado.txt`. They are in [guardado/](https://github.com/pathsto/ciberseguridad/tree/main/tramos/datos/labs/10-dos-sesiones/guardado), inside the lab.

**To pick up again:** save the answers and the two control counts. Close the consoles with `\q` and stop the database with `bash base.sh apagar`. Another day, `bash base.sh arrancar` starts it as you left it.

## 4. First fix: the condition in the change (25 min)

1. Write a single `UPDATE` that takes one drill off **if any is left**. If you follow the virtual machine route, save it in `trabajo/1-condicion.sql`.
2. Write what each window is going to do when it reads the answer: what comes next if it changed one row and what comes next if it changed zero.
3. Predict, and then run, these two endings. Put the tables back to the start before each one:
   - A subtracts, B subtracts, A records and commits;
   - A subtracts, B subtracts, A cancels with `ROLLBACK;`.
4. In each ending, finish B's transaction according to what it answered and check how many rows `prestamos` has.

**Without a virtual machine:** compare with `3-condicion.txt` and `4-condicion-y-la-primera-cancela.txt`.

**To pick up again:** save your statement, what B was answered in each ending and the control count.

## 5. Second fix: read and reserve (25 min)

1. Write a single `SELECT` that reads `disponibles` for the drill and reserves its row. Save it in `trabajo/2-bloqueo.sql`.
2. Predict in which step B waits now and which number it gets. Then run the sequence: both read with your `SELECT`; A subtracts, records and commits; B decides.
3. Go back to the start and try what happens if **only A** reserves and B reads with a plain `SELECT`. Send B's `UPDATE` before A commits. Write first what you expect.
4. Compare the two fixes: in which statement B waits in each one and what it has to look at to know there is no drill.
5. Write what you expect from `bash check.sh`, and run it. It tests your two files with two real sessions, in a separate database: with one drill, with three, with none and with the first session cancelling. It doesn't give you the answer: it says what was lent too much or too little.

**Without a virtual machine:** compare with `5-bloqueo.txt` and `6-uno-reserva-y-el-otro-no.txt`. `check.sh` needs PostgreSQL: instead, review your two statements with this list. They pick only row 1; the `UPDATE` checks the amount and subtracts from the value in the row; the `SELECT` brings `disponibles` and reserves.

**To pick up again:** save the two statements, the output of `check.sh` and your comparison.

## 6. New case: places for the cave (20 min)

**No help, and on paper.** The rules of the case are the ones you already know, but the decision doesn't come out of a column.

Trip 1 has a limit of 3 people, written in the column `cupo` of the table `salidas` (trips). The table `anotados` (signed up) has one row per person, and there are already two: Nora and Iván. Ema and Ciro sign up at the same time. `count(*)` counts rows. `INSERT ... SELECT ... WHERE` adds the row only if the condition is met. An agent proposed three ways of not going over, and each session follows the same one:

> **Proposal 1.** Everything in one statement, as in the first fix:
> `INSERT INTO anotados SELECT 1, 'Ema' WHERE (SELECT count(*) FROM anotados WHERE salida = 1) < 3;`
> and then `COMMIT;`.
>
> **Proposal 2.** Reserve the people signed up, as in the second fix:
> `SELECT persona FROM anotados WHERE salida = 1 FOR UPDATE;`
> If fewer than 3 rows come, the `INSERT` and `COMMIT;`.
>
> **Proposal 3.** Reserve the trip:
> `SELECT cupo FROM salidas WHERE id = 1 FOR UPDATE;`
> Only then, `SELECT count(*) FROM anotados WHERE salida = 1;`. If it gives less than the limit, the `INSERT` and `COMMIT;`.

For each proposal, hand in:

- whether 4 people can end up signed up;
- if they can, an order of steps between the two windows that shows it; if not, in which step B waits and what it sees when its turn comes;
- the row both sessions go through, or why there isn't one.

Finish with which one you would choose and what any other program that signs people up would have to do.

Only then check it with `7-cupo-propuesta-1.txt`, `8-cupo-propuesta-2.txt` and `9-cupo-propuesta-3.txt`. If you have the virtual machine and want to, repeat one in your two windows.

**To pick up again:** save your verdict before opening the solution. If you used the database, stop it with `bash base.sh apagar`.

> **Source:** part 1 follows [PostgreSQL 17, §13.2.1](https://www.postgresql.org/docs/17/transaction-iso.html#XACT-READ-COMMITTED), Copyright © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Changes: our own questions. The screens with Alt and F1 to F6, from [Debian Reference, §1.1.6](https://www.debian.org/doc/manuals/debian-reference/ch01.en.html#_virtual_consoles), link only. The case, the tables and the programs are our own.
