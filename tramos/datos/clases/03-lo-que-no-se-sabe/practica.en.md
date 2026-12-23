---
original: ea1efdaf76da
---
# Three queries that add up to the total

**Help allowed: documentation** in parts 1 to 3: the class’s texts, the lab’s `README.en.md` and the page from part 1. It’s for looking up how something is written, not for being given the finished query. In part 4, **no help**. Everything is free and needs no account.

It’s 125 minutes in four parts. You can stop at the end of any of them and carry on another day with what you saved under “To pick up again.”

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**What you need.** Paper, Python 3.9 or later, the SQLite console and the lab folder. macOS usually comes with the console. On Debian it is installed with `sudo apt install sqlite3`. On Windows, use your Linux virtual machine. If you don’t have the path, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/datos/labs/03-lo-que-no-se-sabe
bash preparar.sh
sqlite3 -readonly trabajo/ejemplo.db
```

The last command opens the console with the table from the readings. `-readonly` keeps you from changing the data by accident. Every time you open the console, first type these two lines:

```text
.mode column
.nullvalue -null-
```

The commands that start with a dot belong to the console and take no semicolon. Queries **end with a semicolon**. Try `SELECT * FROM mediciones;` and compare with reading 1. Depending on the version, numbers may come out aligned to the right and the `sqlite>` shown before each line may change. `.quit` closes the console.

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `...>` appears, the query is missing its semicolon. Type it and press Enter. If it keeps appearing, a quote was never closed: type `';`, press Enter and start the query again.
- If it says `unable to open database`, you are not in the lab folder or `bash preparar.sh` hasn’t been run.
- If it says `no such table`, you opened another database. Leave with `.quit` and check the name.
- If it says `no such column`, check the column’s name and that texts are in single quotes, like `'Vera'`.
- If you can’t install the console and you have Python 3.12 or later, each query can be run like this: `python3 -m sqlite3 trabajo/ejemplo.db "SELECT * FROM mediciones;"`. It shows `None` where the console shows `-null-`.
- If `preparar.sh` says there is already a `trabajo/` folder, rename it: your queries are there.

The programs’ messages are in Spanish. In `check.sh`, `bien` means right and `MAL` means wrong; `faltan` is how many rows are missing and `sobran`, how many are extra.

## 1. The source and the truth table (30 min)

Read [Missing Data](https://swcarpentry.github.io/sql-novice-survey/05-null.html), by Software Carpentry, all of it. It is one page. It uses another database, with measurements from an expedition: you don’t need to download it.

1. For each idea, copy the words that support it or contradict it. **Two of the five don’t hold up:**
   - a) `WHERE` keeps only the rows where the condition is true.
   - b) `dated != NULL` brings the rows that have a date (`!=` is another way of writing `<>`).
   - c) The functions that combine several values, such as the average, leave out the NULLs.
   - d) NULL is another way of writing an empty text.
   - e) Whether the doubtful rows go into the result or not has to be decided in each case.
2. **By hand**, fill in this table with T, F or U (unknown). Use the method from reading 2: try both values.

   | A | B | A `AND` B | A `OR` B |
   | --- | --- | --- | --- |
   | T | T | | |
   | T | F | | |
   | T | U | | |
   | F | T | | |
   | F | F | | |
   | F | U | | |
   | U | T | | |
   | U | F | | |
   | U | U | | |

   And separately, `NOT` T, `NOT` F and `NOT` U.
3. Check it in the console. T is `1`, F is `0` and U is `NULL`. For example, `SELECT 1 AND NULL, 0 AND NULL, NULL AND NULL;` gives three cells together. If one doesn’t match, write what you took for granted.

If the page doesn’t open, look for the five ideas in the readings and write down what was left unchecked.

**To pick up again:** save the truth table. You will use it in part 3.

## 2. Vera approved it, someone else approved it, not known (40 min)

Fictional case. The butterfly house reviews who can enter each place. Each row of `accesos` (accesses) is a permission already given, and `aprobo` (approved by) says who approved it, when someone wrote it down. The places are the incubator (`incubadora`), the storeroom (`depósito`), the garden (`jardín`) and the office (`oficina`):

```text
id  persona  lugar       aprobo
--  -------  ----------  ------
1   Bruno    incubadora  Vera
2   Carla    depósito    Nico
3   Dante    incubadora  -null-
4   Elsa     jardín      Vera
5   Bruno    oficina     Olga
6   Farid    depósito    Vera
7   Carla    incubadora  -null-
8   Gina     jardín      Nico
9   Dante    oficina     Vera
10  Elsa     oficina     -null-
11  Farid    jardín      Olga
12  Gina     incubadora  Vera
13  Hugo     jardín      -null-
14  Hugo     incubadora  Nico
15  Irma     depósito    Olga
```

1. **On paper**, split the fifteen `id` numbers into three groups: Vera approved it, someone else approved it, not known. Count each group.
2. Write the three queries in `trabajo/vera.sql`, `trabajo/otra.sql` (someone else) and `trabajo/no-se-sabe.sql` (not known), with any text editor. They have to show the `id` column. The line each file already has starts with `--`: it is a comment and the database doesn’t read it.
3. Open the database with `sqlite3 -readonly trabajo/accesos.db`, type the usual two lines and run each file with `.read trabajo/vera.sql`. **Count the rows that come out**, by hand: counting with SQL comes later.
4. Do the control count: the three amounts have to add up to 15. Compare the `id` numbers with your paper too. The sum working out is not enough.
5. Leave the console with `.quit` and run `bash check.sh tres`. It tests your queries with this database and with others put together at random. It says how many rows are missing or extra, not which ones.
6. Now a request with two parts: **the accesses to the incubator where it is not on record that Vera approved them**. Mark them on paper first. Write the query in `trabajo/revisar.sql` (to review), compare it with your paper and run `bash check.sh revisar`.

If a query comes out wrong, don’t change it at random. Choose a row that is missing or extra and look at what your condition gives on that row, as in reading 1.

**To pick up again:** save the four queries, their counts and the first version of the ones you corrected.

## 3. The query that brings nobody (25 min)

The `equipo` (team) table has the five people who can approve an access: Vera, Nico, Olga, Ramiro and Delfina. Someone wanted to know which of them don’t appear in any row of `accesos` as the approver. `trabajo/sin-aprobar.sql` has their query; `nombre` is the name:

```sql
SELECT nombre
FROM equipo
WHERE nombre NOT IN (SELECT aprobo FROM accesos);
```

What goes between parentheses is another query. The database resolves it and uses the column it returns as the list.

1. Look at the listing in part 2 and write who should come out.
2. Run the query. What would someone who only looks at the screen say about it?
3. Run the inner query on its own, `SELECT aprobo FROM accesos;`, and read the whole list.
4. Choose a person who should come out and one who shouldn’t. Write, with your truth table, what the condition gives for each one. Check it by adding the condition as a column.
5. Correct the query in `trabajo/sin-aprobar.sql` and run `bash check.sh sin-aprobar`.
6. Write in one sentence what you can state about the people who come out. Then look in `accesos` for the rows that keep you from saying “they never approved an access.”

If after 15 minutes you haven’t found the cause, go back to the section “A NULL inside the list” in reading 3 and repeat step 3.

**To pick up again:** save the corrected query and your sentence.

## 4. The keys of the workshop (30 min)

**No help** and without going back to the readings. `check.sh` doesn’t review this part: you check it yourself.

Fictional case. A shared instrument-making workshop writes down who authorized each key. Until last year it was written straight into the database. Now it is entered with a form. The data are in `trabajo/taller.db`: the `llaves` (keys) table has 12 rows, with `id`, `persona`, `lugar` and `autorizo` (authorized by), and the `responsables` table has, in `nombre`, the four people who can authorize a key. Whoever reviewed the keys left this report:

> 1. Iris authorized 4 keys (`autorizo = 'Iris'`).
> 2. Someone else authorized 5 (`autorizo <> 'Iris'`).
> 3. For 3 it is not known who authorized them (`autorizo IS NULL`).
> 4. 4 + 5 + 3 = 12. The sum gives the total, so each key is in the group it belongs to.
> 5. I looked for people in charge who don’t appear on any key, with `NOT IN`, and nobody came out. All four authorized at least one.
> 6. I propose filling in the 3 missing ones with “Iris,” who authorizes the most keys. That way the list is closed.

Hand in:

- a verdict on each point: what the data support and what they don’t, with the query that shows it and the whole rows it brings;
- the corrected queries, their counts and your control count;
- why the report’s sum gave no warning;
- what you would do with the keys where it is not known who authorized them, and what is lost if point 6 is done;
- something you can’t know with what is in this database.

**To pick up again:** save your verdict before opening the solution.

> **Source:** the reading in part 1 is [Missing Data](https://swcarpentry.github.io/sql-novice-survey/05-null.html), by The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The cases, the tables, the report and the programs are our own.
