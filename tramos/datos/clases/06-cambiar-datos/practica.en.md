---
original: e7a4a27ac4a6
---
# Five requests on a copy

**Help allowed: documentation** in parts 1 to 4: the readings, the lab’s `README.md` and the SQLite pages that are named. It’s for looking up how to write something, not for being given the finished statement. In part 5, **no help**. Everything is free and needs no account.

It’s 120 minutes in five parts. You can stop at the end of any of them and carry on another day with what you saved under “To pick up again”. The best place to stop is after part 3: counting the whole class, that leaves about 2 h 10 min before and 1 h 50 min after.

**Before each change** write what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**What you need.** Paper, Python 3.9 or newer, the `sqlite3` shell in version 3.35 or newer, and the lab folder. If you don’t have the path, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/datos/labs/06-cambiar-datos
sqlite3 --version
bash preparar.sh
```

The last command builds `trabajo/` with five databases. `original.db` is read-only: you won’t change it, and it’s what everything is compared against.

**If something fails, don’t go on to the next step.** Note down the command and the message.

- If `sqlite3` doesn’t show up or is older than 3.35, `README.md` says how to get it and what to use instead. Also if you don’t have Bash.
- If the shell shows `...>` and nothing happens, the `;` is missing. Type it and press Enter. If you changed your mind, type `#;` and Enter: it gives an error and runs nothing. If `;` and `#;` do nothing, a quote was left open: type `'#;` and Enter, and start that statement again. Don’t leave with Ctrl+D: the shell runs whatever was left half written.
- If it says `no such table`, you opened another file or you’re in another folder. The shell creates an empty database when the name doesn’t exist. Leave with `.quit` and check the path.
- If you got a change wrong, don’t fix it with another one. Leave the shell, rename `copia.db`, run `python3 titeres.py copiar trabajo/original.db trabajo/copia.db` and repeat the earlier requests. For that, save every statement that worked in a text file.

## 1. What the documentation says (20 min)

Open these three pages. They have a long diagram at the top: skip it and read only what is indicated.

- [UPDATE](https://www.sqlite.org/lang_update.html): the first paragraph of §2.
- [DELETE](https://www.sqlite.org/lang_delete.html): the text of §1, below the diagram.
- [RETURNING](https://www.sqlite.org/lang_returning.html): §2, without going into §2.1, and in §3, the two paragraphs on the order of the rows.

For each question, copy the five or six words that answer it and say it in your own:

1. Which rows does an `UPDATE` without `WHERE` touch? And a `DELETE`?
2. If no row meets the condition of an `UPDATE`, is that an error?
3. A `DELETE` has a condition, and for one row that condition gives NULL, that is, “not known”. Does it delete the row or leave it?
4. Does `RETURNING` show the values from before or from after? In which statement does the answer change?
5. In what order do the `RETURNING` rows come out?
6. Which changes to the database does `RETURNING` **not** report?

Using answer 4, write down which statement would let you rebuild a row by looking only at what `RETURNING *` gave back.

If a page doesn’t open, answer from the readings and note down what was left unchecked.

**To pick up again:** save the six answers. You’ll need number 3 in request 5.

## 2. The first two requests (25 min)

Fictional case. It’s the same company’s puppet inventory. The table is called `titeres` (puppets):

| Column | What it holds |
| --- | --- |
| `id` | each puppet’s number; SQLite fills it in if you don’t give one |
| `nombre` | the character’s name; it can repeat across shows |
| `obra` | the show: `Faroles`, `Luna` or `Circo` |
| `tecnica` | how it’s worked: `guante` (glove), `varilla` (rod) or `hilo` (string) |
| `caja` | the number of the box where it’s kept |
| `estado` | `listo` (ready), `a reparar` (to be repaired), `prestado` (on loan), or NULL if nobody wrote it down |

1. Open the copy and look at the whole table. Copy it or keep it in view:

   ```text
   sqlite3 trabajo/copia.db
   .mode column
   .nullvalue NULL
   SELECT * FROM titeres;
   ```

2. The requests are carried out **in order**. The first two:

   > 1. A new puppet has arrived for Faroles: Lechuza. It’s a rod puppet, goes in box 3 and is to be repaired.
   > 2. Everything from Luna that is ready goes to box 7.

3. For each request, this is the cycle:
   - on paper, mark on the table which rows you expect to touch;
   - write the `SELECT` and note down how many rows it gives and what their `id` is. In request 1, search by name and show to see whether it was already there;
   - build the change with the same `WHERE`, end it with `RETURNING *` and reread it before the `;`;
   - compare the `id`s with the ones you noted down;
   - predict what the comparison with the original will show and run `.read comparar.sql`.

4. `comparar.sql` asks both questions from reading 2 together. It puts `antes` (before) on the rows of the original that are no longer the same and `despues` (after) on the ones in your copy that weren’t like that. Read it: it’s a short file. It always compares with the original, so **it adds up**: at the end of request 2 it also shows what request 1 did.

5. Write each request on one line of `trabajo/cuentas.txt`, with five numbers: the request; the rows from your **last** `SELECT`, the one with the same `WHERE` as the change; the ones `RETURNING` gave back; and how many `despues` and how many `antes` rows `comparar.sql` shows. In request 1, the `SELECT` is the one that checks whether it was already there.

In request 2, do all the rows that `RETURNING` gave back appear in the comparison? If one is missing, explain why before going on.

**To pick up again:** save your statements and `cuentas.txt`.

## 3. The other three (30 min)

> 3. Bruno is back from the workshop: he’s ready.
> 4. The glove puppets and the rod puppets from Faroles go to box 2, whatever state they’re in.
> 5. From Circo we’re donating the ones that aren’t on loan: those rows leave the table. If it isn’t known whether one is on loan, don’t remove it and let us know.

The same cycle, with two more things:

- If the `SELECT` shows more rows or fewer than you marked on paper, **don’t change anything**. First find out whether the condition or your mark is wrong.
- In request 5, after deleting, look at what is left of Circo. Write the notice the request asks for and why your condition left that row in without you naming it.

When you finish, a control count. Your copy must have the 16 rows from the start, plus the `despues` ones, minus the `antes` ones. Predict the number and count the rows.

Write down how many things you expect to have wrong and run, outside the shell:

```sh
bash check.sh pedidos
```

It says which row or which number to review. It doesn’t say how to fix it. If a row is still wrong after three attempts, write down what you tried: that counts as submitted work too.

**To pick up again:** save the statements, the counts and the notice from request 5.

## 4. Without WHERE, on purpose (15 min)

On **another** copy, which is discarded afterwards:

```sh
python3 titeres.py copiar trabajo/original.db trabajo/sin-where.db
sqlite3 trabajo/sin-where.db
```

1. Take request 2 again. Write down how many rows you expect to touch if you take the `WHERE` out of the `UPDATE`, and how many will end up different from the original. They don’t have to be the same number.
2. Run the `UPDATE` without `WHERE`, with `RETURNING *`, and then `.read comparar.sql`. Compare with what you wrote.
3. Looking **only** at `sin-where.db` and at what `RETURNING` gave back, can you tell which box Nube was in? Where is that piece of data?
4. Finish the sentence: “Before pressing Enter, this would have been stopped by…”. Then explain why a well-made `SELECT` might **not** have stopped it.

**To pick up again:** save the two numbers and your sentence.

## 5. The museum’s report (30 min)

**No help.** You can look at the readings and your saved statements; nothing else. Fictional case. A neighborhood museum records its radios in the `radios` table: `id`, `tipo` (type), `sala` (room) and `estado` (state: `funciona`, works; `no funciona`, doesn’t work; or `en taller`, in the workshop). There were three requests:

> 1. There’s no electricity in room 4: all the ones in that room are set to `no funciona`.
> 2. 3, 4 and 7 are back from the workshop. They work.
> 3. Rooms 2 and 3 swap their radios.

Whoever carried them out submitted this report:

> I ran all the SELECTs at the start, so I could work without rushing.
>
> 1. `SELECT` with `sala = 4`: 2 rows. `UPDATE radios SET estado = 'no funciona' WHERE sala = 4 RETURNING *;` gave back 2. When I compared with the copy, only 12 changed. **One is missing: it has to be run again.**
> 2. `SELECT` with `estado = 'en taller'`: 3 rows. `UPDATE radios SET estado = 'funciona' WHERE estado = 'en taller' RETURNING *;` gave back 3. **Three and three: it’s right.**
> 3. `SELECT` with `sala = 2`: 3 rows. With `sala = 3`: 4 rows. `UPDATE radios SET sala = 3 WHERE sala = 2 RETURNING *;` gave back 3. `UPDATE radios SET sala = 2 WHERE sala = 3 RETURNING *;` gave back 7. **That’s 3 plus 4: it adds up.**

`trabajo/caso-antes.db` is the database before the requests and `trabajo/caso-despues.db`, how it ended up. Both are read-only.

1. Before opening them, write down which of the report’s conclusions convince you and which don’t.
2. Open `caso-despues.db` and compare it with the other one. `comparar.sql` is no use here: it’s about another table. Write the `ATTACH` and the two `EXCEPT`s yourself.
3. Give your verdict on each point: what the evidence supports and what it doesn’t. List the radios that ended up wrong. Which of them **don’t** appear in the comparison, and why?
4. Make a copy of `caso-antes.db` named `trabajo/caso-corregido.db`, with `titeres.py copiar`, and carry out the three requests there with the whole cycle.
5. Only then run `bash check.sh caso`.
6. Write down what can’t be known from what is here.

**To pick up again:** save your verdict before opening the solution.

> **Source:** the pages [UPDATE](https://www.sqlite.org/lang_update.html), [DELETE](https://www.sqlite.org/lang_delete.html) and [RETURNING](https://www.sqlite.org/lang_returning.html), by the SQLite project, in the [public domain](https://www.sqlite.org/copyright.html). The cases, the tables, the requests, the report and the programs are our own.
