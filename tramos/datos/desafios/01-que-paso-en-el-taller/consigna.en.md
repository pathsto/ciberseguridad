---
original: 94ea1f0ff17e
---

**`otros-datos.sql` (“other data”) is for the end.** It has another week of the same workshop, to try your queries on once you have finished them. `datos.sql` is enough to solve the challenge.

You get four small tables and four questions. You write the queries, use a count to show that nothing was lost or repeated, and correct someone else’s conclusion.

<!-- con-niveles
**The essential classes are enough.** Class 1 helps, but it is to go deeper: you do not need it.
-->

- **Help allowed: documentation.** The class readings and the [SQLite documentation](https://www.sqlite.org/lang_select.html) are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** In SQLite, on your computer, with the same tools you used in the classes.
- **At your own pace.** You can stop at the end of any part and there is no limit on attempts.

## The case

Fictional case. A workshop shares machines. Each machine starts when someone holds a key tag to it, and the database records the use. To use a machine, a person has to be authorized on that machine. The data covers one week. Table and column names are in Spanish, as in the classes.

**`personas`** (people): `legajo` is the number that identifies the person. Two of them are called Inés.

| legajo | nombre |
| --- | --- |
| 1 | Ema |
| 2 | Fabio |
| 3 | Inés |
| 4 | Inés |
| 5 | Tadeo |
| 6 | Zulma |

**`llaveros`** (key tags): who each tag, `numero`, belongs to. A person can have more than one. `NULL` means nobody wrote down who it was given to.

| numero | legajo |
| --- | --- |
| L1 | 1 |
| L2 | 2 |
| L3 | 3 |
| L4 | 4 |
| L5 | 1 |
| L6 | NULL |
| L7 | 5 |

**`habilitaciones`** (authorizations): the day from which (`desde`) each person can use a machine (`maquina`). It is valid from that same day and does not expire. Sometimes it is renewed, and there is another row for the same person and the same machine. The machines are `torno` (lathe), `sierra` (saw) and `láser` (laser cutter).

| legajo | maquina | desde |
| --- | --- | --- |
| 1 | torno | 2027-03-01 |
| 1 | torno | 2027-08-20 |
| 1 | sierra | 2027-09-07 |
| 2 | sierra | 2027-05-10 |
| 3 | torno | 2027-06-02 |
| 4 | láser | 2027-04-15 |
| 5 | torno | 2027-01-20 |
| 6 | sierra | 2027-02-11 |

**`usos`** (uses): each row is one time someone started a machine, on a day (`dia`), with a tag (`llavero`). `minutos` is `NULL` if nobody recorded how long it took. A tag that is not in the `llaveros` table can appear.

| id | dia | llavero | maquina | minutos |
| --- | --- | --- | --- | --- |
| 1 | 2027-09-06 | L1 | torno | 50 |
| 2 | 2027-09-06 | L1 | sierra | 20 |
| 3 | 2027-09-06 | L2 | sierra | 45 |
| 4 | 2027-09-06 | L6 | sierra | 35 |
| 5 | 2027-09-07 | L3 | torno | 40 |
| 6 | 2027-09-07 | L4 | torno | 30 |
| 7 | 2027-09-07 | L5 | torno | NULL |
| 8 | 2027-09-07 | L5 | sierra | 25 |
| 9 | 2027-09-08 | L9 | láser | 60 |
| 10 | 2027-09-08 | L4 | láser | 55 |
| 11 | 2027-09-08 | L2 | láser | 15 |
| 12 | 2027-09-08 | L6 | torno | NULL |
| 13 | 2027-09-09 | L1 | torno | 50 |
| 14 | 2027-09-09 | L3 | torno | 70 |

## Set up the database

The four tables are in [`datos.sql`](datos.sql). Download it to a new folder, from here or from “Working files”, and open the terminal there:

```sh
sqlite3 taller.db < datos.sql
sqlite3 -box -nullvalue NULL taller.db
```

The second command opens the console. If you would rather not use the file from the terminal, open it in a text editor, copy everything and paste it into a newly opened SQLite console.

- **You do not have `sqlite3`.** With Python 3.12 or newer, `python3 -m sqlite3 taller.db` opens another console: paste the text of `datos.sql` there. On Windows, where it says `python3` try `py`.
- **You use PowerShell.** `<` does not work there. The first command is `sqlite3 taller.db ".read datos.sql"`.
- **`table personas already exists`.** You had already loaded it. Carry on, or delete `taller.db` and start again.

## What to do

**1. Each use with its person.** One row for each use, with `id`, `maquina`, `legajo` and `nombre`. When it is not known who it was, the use still appears, with those two values empty.

**2. Was the person using the machine authorized that day?** Split the uses into three groups, with one query for each or however you prefer. Showing the `id` is enough:

- the person was authorized on that machine that day;
- it is known who it was and they were not authorized that day;
- it is not known, because there is no telling whose tag it is.

**3. One line per person.** For all six, including those who used nothing: `legajo`, `nombre`, number of uses, sum of the recorded minutes and how many of their uses have no minutes.

**4. The busiest machines.** Which machine added up, on a single day, to **more than 100** recorded minutes: `dia`, `maquina` and minutes. All uses count, whether or not it is known who it was.

**5. A check for each query.** For 1, 2, 3 and 4 write two things: what a row of the result stands for, and a count with numbers that would warn you if something was lost or repeated.

**6. Fabio’s conclusion.** Fabio wanted to know who has no key tag and ran this:

```sql
SELECT legajo, nombre FROM personas
WHERE legajo NOT IN (SELECT legajo FROM llaveros);
```

No rows came out. He wrote: “Everyone has a key tag”. Explain why the query returns nothing, write one that answers what he wanted to know, and say what can and cannot be claimed about the person or people who come out.

Your queries have to be right **with any other week of the workshop**, not only with this one. The rules are those of the case: the `numero` of a tag is not repeated, every `legajo` that appears in another table exists in `personas`, and in `usos` only the minutes can be missing.

## What you hand in

A single text with the six parts: the queries, what they returned with `datos.sql`, the checks and the answer about Fabio.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the results with both sets of data, the most common faults and a solution.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It goes first through the data you got, then through another week’s, and last through the checks and the answer to Fabio. It says what each objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A use in a group:** look up the tag, the person, the machine and the day in the tables on this page.
   - **A line of a summary:** choose a person or a machine and add up its minutes by hand in the `usos` table.
   - **A check:** compare it with the total of the source table.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all three objectives are “achieved”** and you have checked one fact for each. You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished, because it has results inside, and before you open the solution. A free one will do.

- **When it asks for your work,** paste your six parts in a single message, without personal data.
- **For each objective it answers** “achieved” or “not yet”, with specific rows. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can make up an output, say it ran something it did not run, or call something achieved when it is not. Do not believe it without looking:

- **If it says a query fails,** ask for the data it fails with and the row that is missing or extra. Load that data into another database and run your query.
- **If it says a query works,** try it yourself with [`otros-datos.sql`](otros-datos.sql). The results are in “Compare your solution”, part 2.
- **If it disagrees about which group a use belongs to,** look it up in the tables, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **Query 1 gives fewer than fourteen rows.** Some join throws away what finds no match. Go back to [reading 2 of class 4](../../clases/04-unir-tablas/lectura-2.en.md).
- **A use comes out twice.** Look at how many rows of the other table it joins with. Go back to [reading 3 of class 4](../../clases/04-unir-tablas/lectura-3.en.md).
- **You do not know how to find those who were not authorized.** Start with those who were. Then think about what happens to a use in a `LEFT JOIN` when no authorization meets the condition, and which part of the condition goes in `ON`.
- **In query 3 people are missing, or the minutes grew.** Say out loud what a row is before grouping. Go back to [reading 3 of class 5](../../clases/05-contar-y-resumir/lectura-3.en.md).
- **Fabio’s query makes no sense to you.** Run the part in parentheses on its own and look at every value. Go back to [reading 3 of class 3](../../clases/03-lo-que-no-se-sabe/lectura-3.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only part 1.

> **Source:** the case, the data and the queries are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
