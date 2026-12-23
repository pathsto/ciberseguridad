---
original: d28daa137b03
---
# What’s missing when WHERE is missing

## Six rows instead of two

The props from the start, once more. Request: “The Circo things go to box 6”. The `SELECT` shows two rows, the hoop and the Circo bucket. Then the person writes the change from memory:

```text
sqlite> UPDATE utileria SET caja = 6 RETURNING *;
id  objeto          obra     caja  cantidad
--  --------------  -------  ----  --------
1   farol de chapa  Faroles  6     3
2   escalera corta  Faroles  6     1
3   luna de tela    Luna     6     1
4   balde           Luna     6     2
5   aro             Circo    6     4
6   balde           Circo    6     1
```

`WHERE` was missing, and without `WHERE` an `UPDATE` touches every row. A `DELETE` deletes them all. SQLite doesn’t ask or warn: to it, this is a correct statement.

The boxes for Faroles and Luna are no longer in this database. `RETURNING` showed six and the `SELECT` had shown two, so the difference is visible. But it’s visible **late**.

## What stops it before and what warns afterwards

The person did run the `SELECT`, and it didn’t save them. They wrote it properly and then wrote **something else**. The earlier `SELECT` stops a mistake only if the change is built from it:

1. Write the `SELECT` and adjust it until it shows the rows in the request.
2. Copy its whole `WHERE` line. Don’t write it again.
3. Write the change over several lines and add the `;` only at the end.

```text
sqlite> UPDATE utileria SET caja = 6
   ...> WHERE obra = 'Circo'
   ...> RETURNING *;
```

As long as there’s no `;`, the shell waits: Enter doesn’t run anything. That’s the moment to read whether the `WHERE` is there and whether it’s the same one. If you change your mind, `#;` and Enter: `#` isn’t valid SQL, so it gives an error and runs nothing. If a quote was left open, it’s `'#;`. Ctrl+C doesn’t erase what you wrote, and Ctrl+D is worse: it closes the shell and **runs** what was there, even without the `;`.

If the `SELECT` has no `WHERE` either, it still helps: it shows six rows and the request was about the Circo ones. For that you have to know, **before** looking, how many you expect, or at least which ones shouldn’t be there.

`RETURNING` and the comparison with the copy warn you afterwards. They stop nothing, but without them nobody finds out.

## If it already happened

- **Stop.** Another change on top makes it harder to tell what each one did.
- **Don’t “reverse it” by eye.** `SET caja = 3` for all of them doesn’t bring back what was there: each row had its own value.
- **Go back to the copy from before.** In this class you always work on a copy, so it’s enough to discard it and start again. In a database in use, going back to the copy also loses the good changes made since: there, only the damaged rows are recovered.

There’s another safety net, which has its own class: a **transaction** lets you make a change, look at it and undo it before confirming it. It doesn’t replace any of the checks: it gives you the chance to go back if you do them in time.

## What these counts don’t see

- **Someone else in between.** If another person writes to the database between your `SELECT` and your `UPDATE`, the numbers may differ without you having made a mistake, or match with different rows. In the practice, the copy is yours alone.
- **Changes the database makes by itself.** A database can have rules that, when a row is deleted, delete or change others. `RETURNING` reports only the ones your statement touched. The comparison with the copy does show them, if you also compare those other tables.
- **Rows left dangling.** If another table names the row you deleted, it may be left pointing at nothing. The count will come out right anyway.

## Decide without help

Fictional case. A club has an `accesos` table with the credentials that open the storeroom. Request: “The three people on the night shift no longer get in: remove their credentials”. The `SELECT` with `turno = 'noche'` (night shift) shows four rows.

Before the check, write down: whether you would delete, what you would look at in those four rows, whom you would ask and what you would save before touching anything. The reading doesn’t solve it.

## To take away

- Before changing anything, a `SELECT` with the same condition. Note down how many rows and which ones.
- The change is built by copying that `WHERE`, not from memory.
- `RETURNING` says what was touched. The copy from before says what was different. They are two answers.
- Numbers that match don’t say that they are the rows in the request.

> **Source:** what happens without `WHERE`, from §2 of [UPDATE](https://www.sqlite.org/lang_update.html) and §1 of [DELETE](https://www.sqlite.org/lang_delete.html); that `RETURNING` doesn’t report changes made by a trigger or a foreign key, from §2 of [RETURNING](https://www.sqlite.org/lang_returning.html); all three by the SQLite project, in the [public domain](https://www.sqlite.org/copyright.html); changes: summary, translation and our own examples. The row left pointing at nothing, adapted from [Databases and SQL: Creating and Modifying Data](https://swcarpentry.github.io/sql-novice-survey/09-create.html), by The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); changes: summary and our own example. The output is from SQLite 3.51.0. What `#;`, Ctrl+C and Ctrl+D do was tested in the 3.51.0 and 3.53.4 shells, on macOS.
