---
original: ae3d79359305
---
# Predict, join and control

**Help allowed: documentation** in parts 1 to 4: the class texts, the source for part 1 and the SQLite documentation. It’s for looking up how something is written, not for being given the finished prediction. In part 5, **no help**. Everything is free and needs no account.

It’s 135 minutes in five parts. You can stop at the end of any part and carry on another day with what you saved under “To pick up again”.

**Before running** each query, write down how many rows you expect. **Afterwards**, compare and explain the difference.

## 1. Follow “Combining Data” (20 min)

Open [Combining Data](https://swcarpentry.github.io/sql-novice-survey/07-join.html), by Software Carpentry. Read from the start to the query that chooses three columns (`Site.lat`, `Site.long` and `Visited.dated`). `Site` holds the places where measurements were taken and `Visited`, the visits to each place. You don’t need to run anything.

1. The first join has no condition. What calculation gives its 24 rows?
2. With the 24 rows in view, cover the second table and count how many meet `Site.name = Visited.site`. Then check it.
3. Visit 752 has an empty date and still comes out in the join. Why didn’t that `NULL` leave it out?
4. Was any visit or any place lost? Write down how you know.
5. The page says that in its queries `ON` and `WHERE` can be used interchangeably. With which kind of join from reading 2 does that stop being true?

If the page doesn’t open, go to part 2 and note that this one was left undone: nothing that follows depends on it.

**To pick up again:** save the five answers.

## 2. Arrows before queries (25 min)

On paper, with no computer. Fictional case: it’s the same astronomy group, some time later. Copy the two tables side by side. The `anotado` column holds the name someone wrote by hand when lending: you’ll use it in part 4.

`prestamos`:

| id | equipo | socio | anotado |
| --- | --- | --- | --- |
| 101 | Reflector 130 | 21 | Lucía |
| 102 | Refractor 80 | 22 | Martín |
| 103 | Binoculares | 21 | Lucía |
| 104 | Reflector 200 | `NULL` | Iván |
| 105 | Refractor 102 | 24 | Martín |
| 106 | Montura | 29 | Saúl |
| 107 | Cámara | 23 | Olga |
| 108 | Ocular 25 mm | 21 | Lucía |
| 109 | Trípode | `NULL` | Renata |

`socios` (`barrio` is the neighbourhood):

| numero | nombre | barrio |
| --- | --- | --- |
| 21 | Lucía | Norte |
| 22 | Martín | Centro |
| 23 | Olga | `NULL` |
| 24 | Martín | Sur |
| 25 | Tobías | Centro |
| 26 | Renata | Norte |

1. Draw an arrow from each loan to its member, with the condition `p.socio = s.numero`.
2. Circle the loans with no arrow and put a square around the members with no arrow. Next to each circled loan, note why it has none.
3. Fill in the middle column. The last one is for part 3.

| Query | Rows I predict | Rows it gave |
| --- | --- | --- |
| Every pair, without `ON` | | |
| INNER JOIN | | |
| LEFT JOIN from loans | | |
| LEFT JOIN from members | | |
| Only loans without a member | | |
| Only members without loans | | |

4. Write down which loans and which members are **not** seen in each of the two LEFT JOIN queries.

**To pick up again:** save the drawing and the table with your predictions. Don’t correct them after running: note the correction beside them.

## 3. Run them and explain (35 min)

**What you need.** Python 3.8 or newer, and the `sqlite3` shell if you have it. If you don’t have the path, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/datos/labs/04-unir-tablas
bash preparar.sh
sqlite3 --version
```

`preparar.sh` creates the `trabajo/` folder with three databases and five files, one per query. Each file starts with a comment, in Spanish, that says what is asked for, with the columns in this order:

- `1-con-socio.sql`: the loans that find a member: loan `id`, `equipo`, member’s `nombre`.
- `2-todos-los-prestamos.sql`: all the loans, with or without a member: `id`, `equipo`, member’s `nombre`.
- `3-todos-los-socios.sql`: all the members, with or without loans: `numero`, `nombre`, `equipo`.
- `4-prestamos-sin-socio.sql`: only the loans that find no member: `id`, `equipo`, the `socio` column.
- `5-socios-sin-prestamos.sql`: only the members without loans: `numero`, `nombre`.

**Choose one route** for running them and use it for the whole practice:

- **With the shell**, if the last command showed version 3.33 or newer:

  ```sh
  sqlite3 -readonly -box -nullvalue NULL trabajo/agrupacion.db < trabajo/1-con-socio.sql
  ```

- **With Python**, if you don’t have it or if you use PowerShell, where `<` doesn’t work:

  ```sh
  python3 uniones.py correr trabajo/agrupacion.db trabajo/1-con-socio.sql
  ```

Both show the same rows and open the database read-only. The Python route also counts them (`filas` means rows).

**If something fails, don’t go on to the next step:**

- `command not found` or similar: carry on with the Python route. If Python is missing, install it from your system’s packages or from python.org. On Windows it may be called `py`, and `py uniones.py preparar` and `py uniones.py comprobar` replace the two Bash scripts.
- The shell shows nothing: the file has no query yet, or the query returns no rows. If you expected rows, open it and check that you saved it.
- `syntax error`: SQLite says near which word. Look for an extra comma, or a `WHERE` written before the `ON`.
- `no such column`: check the name and the letter before the dot.
- `unable to open database file`: you’re in another folder or you didn’t run `preparar.sh`.
- You want to start again: move `trabajo/` somewhere else and run `preparar.sh` again.

1. In `trabajo/1-con-socio.sql`, below the comment, write the INNER JOIN. Run it, count the rows and note the number in your table from part 2.
2. Do the same with the other four files. The order of the rows may differ from your paper: without `ORDER BY`, SQLite doesn’t promise any. For the “Every pair” row, write the join without `ON` in a new file inside `trabajo/` and run it too.
3. Write down what you expect `bash check.sh` to say, and run it. It tests your five queries with these tables and with similar ones it makes up on each run. `bien` means correct. If one says `MAL` (wrong), the number of rows missing (`faltan`) and extra (`sobran`) helps you see where to look in your drawing.
4. Using the drawing, explain these three differences in one sentence each: between the INNER JOIN and the LEFT JOIN from loans, between the INNER JOIN and the LEFT JOIN from members, and between the two LEFT JOINs.
5. In a copy of your file 4, change the column in the `WHERE` to `s.barrio`. Predict what changes, run it and explain where the extra row comes from.

**To pick up again:** save the completed table, the output of `check.sh` and the explanations.

## 4. Joining on the wrong column (25 min)

Someone in the group prefers to join by the name written down, “because the number is sometimes missing”. The query is in `por-nombre.sql`.

1. Go back to paper and draw the new arrows, with the condition `p.anotado = s.nombre`. Predict how many rows the INNER JOIN gives and which loans come out more than once.
2. Run `por-nombre.sql` on `trabajo/agrupacion.db`. Compare.
3. The person who wrote it says: “There are nine loans and nine rows come out. It’s complete.” Write and run the query that shows the loans that did **not** find a member by name, in a new file inside `trabajo/`. Do the control count for both joins and fill in:

| Join | With member | Without member | Sum | Loans | Does it balance? |
| --- | --- | --- | --- | --- | --- |
| By number | | | | | |
| By name | | | | | |

4. To make it balance, someone suggests `SELECT DISTINCT p.id, p.equipo, s.nombre` with the same join by name. Predict how many rows it gives, run it and redo the count. Is it fixed? Looking only at that result, can you say who to ask to return the item in loan 102?
5. Loan 109 has no member number and by name it finds Renata. What would you do with that fact before assigning Renata the loan?

**To pick up again:** save the two control counts and your answer to point 4.

## 5. The access report (30 min)

**No help**, and without running anything until the end. Fictional case.

A candle factory controls its furnaces from a panel. The `accesos` table records who got in on one day, with the time (`hora`) and the account (`cuenta`). The account names mean: `mesa`, desk; `soporte`, support; `prueba`, test; `archivo`, archive.

| id | hora | cuenta |
| --- | --- | --- |
| 1 | 08:02 | pilar |
| 2 | 08:15 | mesa |
| 3 | 09:40 | soporte |
| 4 | 10:05 | dario |
| 5 | 13:20 | pilar |
| 6 | 22:47 | prueba |
| 7 | 23:10 | mesa |

The `responsables` table says which person (`persona`) each account belongs to:

| cuenta | persona |
| --- | --- |
| pilar | Pilar |
| dario | Darío |
| mesa | Elena |
| mesa | Gustavo |
| archivo | Noemí |

Someone ran this query and wrote the report below:

```sql
SELECT a.id, a.hora, a.cuenta, r.persona
FROM accesos AS a
JOIN responsables AS r ON a.cuenta = r.cuenta;
```

> 1. There were 7 accesses and the result has 7 rows: they’re all there.
> 2. No row was left without a person, so no unknown account got in.
> 3. At 23:10 Elena and Gustavo got in.
> 4. The `archivo` account doesn’t appear: nobody uses it and it can be deleted.

Submit:

- the rows that query gives, written by hand;
- a verdict on each point: what the evidence supports and what it doesn’t;
- the control count, and what it tells you about these tables;
- whether the repeated rows can be fixed by joining on another column, as in part 4, and why;
- the queries needed so that the report hides nothing, with the rows you expect from each;
- what would have to be found out outside the database, and which access you would start with.

Only then write your queries in new files inside `trabajo/` and run them on `trabajo/accesos.db`. `check.sh` doesn’t review this part: compare with the rows you wrote by hand and then with the solution.

**To pick up again:** save your verdict before opening the solution.

> **Source:** part 1 follows [Combining Data](https://swcarpentry.github.io/sql-novice-survey/07-join.html), by Software Carpentry, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: our own questions. The shell options, from [Command Line Shell For SQLite](https://www.sqlite.org/cli.html), SQLite documentation, public domain. The cases, the tables and the program are our own.
