---
original: 02e8dfa17d06
---

# Challenge 1 · Use queries to answer what happened in a fictional organization, without losing or repeating rows

It covers classes 1 to 5 and can be solved with what you have seen up to class 5.

**The essential classes are enough.** Class 1 helps, but it is to go deeper: you do not need it.

You get four small tables and four questions. You write the queries, use a count to show that nothing was lost or repeated, and correct someone else’s conclusion. You validate your work with an agent or with the results for comparing. You do not have to wait for anyone.

- **Help allowed: documentation.** The class readings and the [SQLite documentation](https://www.sqlite.org/lang_select.html) are fine. The assistant comes in only to validate.
- **Where to do it.** In SQLite, on your computer, with the same tools you used in the classes.
- **How long it takes.** Between an hour and a half and two hours. It is an estimate: we have not measured it yet. You can stop at the end of any part and there is no limit on attempts.
- **It blocks nothing.** You can go on to class 6 or to another stage even if you have not finished it.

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

The four tables are in [`datos.sql`](datos.sql). With a copy of the path, from this challenge’s folder:

```sh
sqlite3 taller.db < datos.sql
sqlite3 -box -nullvalue NULL taller.db
```

The second command opens the console. If you would rather not copy the repository, open `datos.sql`, copy the text and paste it into a newly opened SQLite console.

- **You do not have `sqlite3`.** With Python 3.12 or newer, `python3 -m sqlite3 taller.db` opens another console: paste the text of `datos.sql` there. On Windows, where it says `python3` try `py`.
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

## What you have to achieve

1. **The uses are all there, once each.** Queries 1 and 2 do not lose or repeat any, and each use falls in the group it belongs to.
2. **The summaries count what is asked.** Queries 3 and 4 are also right with people who have no uses, repeated names and missing minutes.
3. **You know what each result shows.** The checks match the source total, and Fabio’s conclusion is explained, corrected and does not claim too much.

## What you hand in

A single text with the six parts: the queries, what they returned with `datos.sql`, the checks and the answer about Fabio.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished:** the results are inside.
2. Paste it into the assistant you use. A free one will do. When it asks for your work, paste your six parts, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”**, with specific rows. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**The agent can be wrong**, even when it sounds sure: it can make up an output, say it ran something it did not run, or approve too much. Do not believe it without looking:

- **If it says a query fails,** ask for the data it fails with and the row that is missing or extra. Load that data into another database and run your query.
- **If it says a query works,** try it yourself with [`otros-datos.sql`](otros-datos.sql), which has another week of the same workshop. The results are in `comparar.en.md`.
- **If it disagrees about which group a use belongs to,** look up the tag, the person, the machine and the day in the tables on this page.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the results with both sets of data, the most common faults and a solution. It is enough to complete the challenge. Open it once your work is finished.

## When it is complete

You decide. It is complete when **all three objectives are “achieved”** and, for each one, you have the specific fact that shows it and you have checked it. There is no averaging: if one is “not yet”, fix it and validate again.

## If you get stuck

- **Query 1 gives fewer than fourteen rows.** Some join throws away what finds no match. Go back to [reading 2 of class 4](../../clases/04-unir-tablas/lectura-2.en.md).
- **A use comes out twice.** Look at how many rows of the other table it joins with. Go back to [reading 3 of class 4](../../clases/04-unir-tablas/lectura-3.en.md).
- **You do not know how to find those who were not authorized.** Start with those who were. Then think about what happens to a use in a `LEFT JOIN` when no authorization meets the condition, and which part of the condition goes in `ON`.
- **In query 3 people are missing, or the minutes grew.** Say out loud what a row is before grouping. Go back to [reading 3 of class 5](../../clases/05-contar-y-resumir/lectura-3.en.md).
- **Fabio’s query makes no sense to you.** Run the part in parentheses on its own and look at every value. Go back to [reading 3 of class 3](../../clases/03-lo-que-no-se-sabe/lectura-3.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case, the data and the queries are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
