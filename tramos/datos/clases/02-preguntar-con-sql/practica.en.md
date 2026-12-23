---
original: 1e2a92625895
---
# Twelve devices in view

**Help allowed: documentation** in parts 1, 3, 4 and 5: the class readings, the Software Carpentry lesson and the SQLite documentation. It’s for looking up how something is written, not for getting the result. In parts 2 and 6, **no help**. Everything is free and needs no account.

It’s 155 minutes in six parts. You can stop at the end of any of them and go on another day with what you kept in “To pick up later”.

**Before running** a query, write down which rows you expect. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

The case is fictional. The database is a file on your machine: no program opens a connection.

**What you need.** Python 3, the SQLite console (`sqlite3 --version`) and a copy of this path, with `git clone https://github.com/pathsto/ciberseguridad`. macOS already comes with `sqlite3`. On Debian or Ubuntu, install it with `sudo apt install sqlite3`. You can also use the virtual machine from the Architecture stage.

The lab keeps its Spanish names and messages; its README is also in English and explains each message.

**If something fails:**

- **You don’t have the console.** With Python 3.12 or newer you can run each query like this: `python3 -m sqlite3 trabajo/funicular.db "SELECT id, nombre FROM equipos;"`. It shows the same rows in parentheses and without the column names.
- **`...>` appears and nothing happens.** The semicolon is missing. Type `;` and Enter.
- **`no such column`.** Check the column name and that the texts are in single quotes.
- **`no such table`.** You opened another file: if the name doesn’t exist, `sqlite3` starts an empty database. Leave with `.quit`, go back to the lab folder and open the database again.
- **The output doesn’t look the same.** Newer versions align the columns differently and may show other text instead of `sqlite>`. Compare the rows and the values.
- **Your prediction and the output don’t match.** Don’t change the prediction: find the row where they part ways and evaluate the condition there.

## 1. Follow the “Filtering” examples (25 min)

The lesson uses data from an expedition to Antarctica.

1. In [Selecting Data](https://swcarpentry.github.io/sql-novice-survey/01-select.html), find the tables `Site`, `Visited` and `Survey`. Leave it open: it’s your data.
2. In [Filtering](https://swcarpentry.github.io/sql-novice-survey/03-filter.html), read from the beginning to the example with the parentheses. In these three queries, cover the output and first write down which rows you expect:
   - the `id` of the visits to site `DR-1`;
   - the salinity (`sal`) readings by `lake` or by `roe`, without parentheses;
   - the same one, with parentheses. Which row separates the two?
3. In “Fix This Query”, before opening the solution, evaluate the wrong condition on the three sites. Then look for a latitude that the condition leaves out.

`IN`, `LIKE` and `DISTINCT` also come up. Read them, but you don’t need them for what follows.

If the page doesn’t open, go on to part 2, which uses only the readings, and note that part 1 was left undone.

**To pick up later:** keep your three predictions and the answer about the latitude.

## 2. Six queries by hand (30 min)

No help and no computer. These are the funicular’s twelve devices. `nombre` is the name and `lugar`, the place; `expuesto` says whether the device can be reached from the internet, `si` (yes) or `no`; `actualizado` is the date of its last update; `criticidad` (criticality) goes from 1 to 3, and 3 is the highest.

| id | nombre | lugar | expuesto | actualizado | criticidad |
| --- | --- | --- | --- | --- | --- |
| 1 | motor | base | no | 2025-11-20 | 3 |
| 2 | consola | base | si | 2026-01-15 | 3 |
| 3 | altavoces | base | no | 2026-02-10 | 2 |
| 4 | boletera | media | si | 2025-12-03 | 3 |
| 5 | molinete | media | no | 2025-10-08 | 2 |
| 6 | pantalla | media | si | 2026-02-21 | 1 |
| 7 | camaras | taller | si | 2025-09-30 | 2 |
| 8 | impresora | taller | no | 2026-01-27 | 1 |
| 9 | mirador | cima | si | 2026-02-02 | 2 |
| 10 | meteo | cima | si | 2025-12-19 | 1 |
| 11 | respaldo | taller | no | 2025-12-28 | 3 |
| 12 | calefactor | base | no | 2026-01-09 | 1 |

The places are `base` (base station), `media` (middle station), `taller` (workshop) and `cima` (summit).

For each query, write down the `id` values that come out. In E and F the order matters; in the others it doesn’t.

- **A.** `SELECT id, nombre, lugar FROM equipos WHERE expuesto = 'si' AND criticidad >= 2;`
- **B.** `SELECT id, nombre FROM equipos WHERE lugar = 'taller' OR lugar = 'cima';`
- **C.** `SELECT id, nombre, actualizado FROM equipos WHERE NOT expuesto = 'si' AND actualizado < '2026-01-01';`
- **D.** `SELECT id, nombre FROM equipos WHERE NOT (lugar = 'base' OR criticidad = 1);`
- **E.** `SELECT id, nombre, criticidad, actualizado FROM equipos WHERE expuesto = 'si' ORDER BY criticidad DESC, actualizado;`
- **F.** `SELECT id, nombre, actualizado FROM equipos WHERE lugar = 'media' OR lugar = 'base' AND criticidad = 3 ORDER BY actualizado LIMIT 3;`

For F, also write down which rows got through the filter before the cut.

**To pick up later:** keep the six predictions without correcting them.

## 3. Run them and compare (25 min)

1. Prepare the lab and open the database:

   ```sh
   cd ciberseguridad/tramos/datos/labs/02-preguntar-con-sql
   bash preparar.sh
   sqlite3 -header -column trabajo/funicular.db
   ```

   `-header` shows the column names and `-column` aligns them.
2. Type `.tables` to see which tables there are and `SELECT * FROM equipos ORDER BY id;` to check that they’re the twelve devices from part 2. What starts with a dot is an order for the console, not a query, and takes no semicolon.
3. Run the six queries. For each one fill in: what I expected, what came out and, if it doesn’t match, in which row I went wrong and which part of the condition I misread.
4. In C, take out the `NOT` and put it in front of a pair of parentheses that covers both conditions. Predict which rows are added before running it.
5. Leave with `.quit`.

**To pick up later:** keep the comparison table.

## 4. The list with extra rows (20 min)

Irene asked: “Send me the exposed devices with criticality 1 or 2”. Bruno wrote:

```sql
SELECT id, nombre, expuesto, criticidad FROM equipos
WHERE expuesto = 'si' AND criticidad = 1 OR criticidad = 2;
```

1. By hand, mark which rows it returns and which ones shouldn’t be there. Then run it.
2. Write the condition with the parentheses SQLite put in on its own.
3. Bruno tries changing the order: `criticidad = 1 OR criticidad = 2 AND expuesto = 'si'`. Predict the result and check it. Did it fix anything?
4. Correct the query. Before running it, write down which rows you expect.
5. Answer: what would have happened if Irene had the first list reviewed? Which rows would have to be missing from the table for the mistake not to show?

**To pick up later:** keep the three queries, their outputs and your answer.

## 5. Any three devices (20 min)

1. Open the database and run `SELECT nombre FROM equipos LIMIT 3;`. Write down the three.
2. Run `SELECT * FROM equipos ORDER BY id;` and copy the output to a file.
3. Create an **index**: a separate structure the database builds to find rows faster. It doesn’t add, remove or change rows in `equipos`.

   ```sql
   CREATE INDEX por_nombre ON equipos (nombre);
   ```

4. Before going on, write down what you expect from each of the two earlier queries. Then repeat them and compare.
5. Explain what changed, what didn’t, and why neither of the two answers to `LIMIT 3` is wrong. If the same three came out in your version, note it and answer: is that enough to promise that they’ll come out the same tomorrow?
6. Irene wants “the three most critical devices”. How many have criticality 3? Write a query that says by what rule to choose among them. Write down that rule and which device is left out.
7. Delete the index with `DROP INDEX por_nombre;`, repeat your query from item 6 and compare. Leave with `.quit`.

**To pick up later:** keep the two `LIMIT 3` outputs, the one of the whole table and your query with the rule.

## 6. Four new requests (35 min)

No help. Each request is answered with **one** query on `equipos` that shows `id` and `nombre`, in that order. Write them with an editor in `trabajo/p1.sql`, `p2.sql`, `p3.sql` and `p4.sql`, below the line they already have. What follows `--` is a comment: SQLite doesn’t read it.

1. “The devices in the workshop and the ones at the summit that can be reached from the internet”. The internet condition applies to both places.
2. “From the full list, take out the ones that are at the base and are also not exposed. Show me all the others”.
3. “Of the exposed ones, the three that have gone longest without an update, the most overdue first. If two have the same date, the one with the lower `id` goes first”.
4. “The ones with criticality 3, exposed or not. Also the exposed ones whose last update is from before 2026. In no case show me devices at the summit: another company takes care of those”.

For each one, first write down by hand which `id` values you expect with the twelve devices. Then run the query:

```sh
sqlite3 -header -column trabajo/funicular.db < trabajo/p1.sql
```

When all four give what you expected, run the checker. Before that, write down which ones you think will pass:

```sh
bash check.sh
```

The checker tests each query with the twelve devices and with a 96-row table, which has every combination of place, exposure and criticality with four different dates. If it says it’s right with the twelve and wrong with the large table, it shows an example row: evaluate your condition on that row before changing anything.

**To pick up later:** keep the four queries, your predictions and what the checker answered, also if it failed at first.

---

When you finish, paste your predictions, the comparison table, the queries and what you explained in parts 4 and 5. Then you can open the reference solution.
