---
original: ca0696be30f9
---
# Two versions of the code, two databases and a way back

## Who gets along with whom

The seed bank’s database already has `origen`. The page doesn’t show it yet: the new code does that. While the change lasts there are two versions of the code and two databases, and they can cross.

**The old code with the new database.** It does this:

```sql
SELECT id, especie, cantidad FROM sobres ORDER BY id;
INSERT INTO sobres (especie, cantidad) VALUES (?, ?);
```

Both work. The first asks for the columns it knows. The second doesn’t name `origen`, and the database puts in the default value. But if the insert were written without the column names, `INSERT INTO sobres VALUES (NULL, ?, ?)`, it would fail: `table sobres has 4 columns but 3 values were supplied`.

**The new code with the old database.** It asks for `origen`, which isn’t there: `no such column: origen`. Whoever opens the page sees an error.

The order comes from there. **The new code must never meet the old database:**

1. close the application;
2. run the migration, which makes the copy;
3. compare the rows before and after;
4. start the new code.

If the old code gets along with the new database, after step 3 you can reopen with that one and leave the new one for another day. If it doesn’t, the old code is corrected first, or the application stays closed until the end.

## Two ways of going back

Something went wrong and you have to go back. Back to what? It isn’t a single question.

**Going back to the old code.** The old page is put back and the database stays migrated. It’s possible if they get along. No data are lost: the column is still there, even if nobody shows it.

**Going back to the copy.** The database from before is used. Everything that happened after the copy isn’t there:

- the rows added afterwards;
- the **changes** to rows that were already there, such as a corrected quantity;
- whatever someone wrote in the new column.

And it calls for going back to the old code too, because the copy is an old database.

If what fails is a page, the first is enough. The copy is for when the migration ruined the data and there’s no smaller way of correcting them. With every hour of use, going back to it costs more.

## How much is lost

Counting rows helps, and doesn’t show everything. If the copy has 3 packets and the database 5, 2 would be missing. But if someone corrected the quantity of squash, both have that row and no count changes. You have to compare in two steps: which `id`s aren’t in the copy, and which rows are in both and don’t say the same.

When going back, the copy is moved to **a new file**. The migrated database is kept aside: it’s the only place where what’s missing was left, and it can be rescued from there.

## To decide without help

Fictional case. A neighbourhood orchestra keeps its loaned instruments in a database. Decide what you’d do in each situation and what you’d look at to check it. The reading doesn’t solve it.

- The migration added `estuche` (case) with `DEFAULT 'con estuche'` (with a case). A week later, someone notices that many old violins are listed with a case and don’t have one.
- They started the new code and only then the migration, which took ten minutes. There were complaints in those ten minutes.
- The migration was cut twice and worked the third time. There are three copies, and between one attempt and another the application was open.

## To take with you

- A new column speaks for all the old rows. Decide what it says, and test it with rows.
- The copy goes first, with another name on each attempt. Then the column and the number in a single transaction, which you open yourself.
- The new code must not meet the old database. The order comes from there.
- Going back to the old code loses no data; going back to the copy does. Count new rows, and changes as well.

> **Source:** that an insert that doesn’t name a column gets its default value, from [INSERT](https://www.sqlite.org/lang_insert.html), and that `VACUUM INTO` gives a copy of one moment, from [VACUUM](https://www.sqlite.org/lang_vacuum.html), both from the SQLite project, in the public domain; changes: translation, summary and our own examples. The crossings between code and databases, the messages and the counts were checked in the lab’s test. The order of the steps and the two ways of going back are our own work, based on those tests.
