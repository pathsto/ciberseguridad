---
original: 96389cabbdca
---
# Access failures, counted

**Help allowed: documentation** in parts 1 to 4: the class texts, the Software Carpentry lesson and the SQLite documentation. It’s for looking up how something is written, not for getting the result. In part 5, **no help**. Everything is free and needs no account.

It’s 150 minutes in five parts: you can stop at the end of any of them and go on another day with what you kept in “To pick up later”.

The first count is done **by hand**. SQL comes in afterwards, to compare. **Before running each query**, write down what you expect to see. **Afterwards**, compare and explain the difference.

Everything is fictional: the workshop, the accounts and the logs. You work with files on your computer, without opening any connection.

**What you need.**

- Python 3.7 or newer (`python3 --version`; on Windows it may be `py --version`).
- The SQLite console (`sqlite3 --version`). macOS comes with it. On Debian and Ubuntu you install it with `sudo apt install sqlite3`. For Windows it’s on the [SQLite download page](https://www.sqlite.org/download.html). If you don’t have it, you don’t need to install it: see the first item in “If something fails”.
- A copy of this path: `git clone https://github.com/pathsto/ciberseguridad`.

The lab keeps its Spanish names and messages: `intentos` (attempts), `momento` (moment), `cuenta` (account), `resultado` (result), `bien` (fine), `falla` (failure), `equipo` (device), `permisos` (permissions), `planos` (blueprints), `clientes` (customers), `repuestos` (parts), `rechazos` (rejections), `desde` (since), `tarjeta` (card), `veces` (times), `turnos` (shifts), `suplente` (substitute), `mañana` (morning), `tarde` (afternoon), `MAL` (wrong). Its README is also in English: it explains the messages and what each file asks for.

**If something fails:**

- If you don’t have the console, write each query in a file, for example `trabajo/prueba.sql`, and run `python3 taller.py consulta trabajo/prueba.sql`. It shows the same rows.
- If the console says `unable to open database file`, you’re not in the lab folder or you still have to run `preparar`.
- If it says `no such column`, check the name and that texts are in single quotes, like `'falla'`. If it says `ambiguous column name`, the column is in both tables: write which one, like `intentos.cuenta`.
- If you press Enter and the console shows neither rows nor an error, just another line to keep typing on, the final semicolon is missing. Type it and press Enter.
- If your count by hand and the query don’t match, don’t change either of them yet: look for a row that one counts and the other doesn’t.

## 1. Read and prepare (30 min)

1. In [“Aggregation”](https://swcarpentry.github.io/sql-novice-survey/06-agg.html), read up to and including the “Averaging with NULL” challenge. Answer:
   - The text says `count(*)` could have been used instead of `count(reading)`. What does it depend on for them to give the same result?
   - Why does `lake` appear next to the 7, if there are readings by more than one person?
   - What do you add so you don’t end up with a name picked at random?

   If the page doesn’t open, go on with what you saw in the readings and note that this item was left undone.
2. Prepare the lab and open the database in read-only mode:

   ```sh
   cd ciberseguridad/tramos/datos/labs/05-contar-y-resumir
   python3 taller.py preparar
   sqlite3 -readonly -box -nullvalue NULL trabajo/taller.db
   ```

3. In the console, `.tables` shows the tables and `.quit` leaves. Repeat the summary of visits by tower from the first reading and check that it gives the same result.

In `trabajo/` there are six `.sql` files, one per request. Each one says what’s being asked and which columns it has to return. Write the query under the comments. From the console you run it with `.read trabajo/por-cuenta.sql`.

**To pick up later:** keep the three answers.

## 2. By hand and with GROUP BY (35 min)

The workshop’s system logs every attempt to get in, in the `intentos` table. `cuenta` keeps what was typed, whether or not that account exists. `equipo` is left as `NULL` if the system didn’t recognize where the attempt came from.

1. Run `SELECT * FROM intentos;`. There are 24 rows. On paper, count the ones that say `falla`:
   - by account;
   - by hour of each day, for example “September 14, from 9 to 10”.

   Both tables have to add up to the same number. If they don’t, recount before going on.
2. Complete `por-cuenta.sql` and `por-hora.sql`. Run both and compare them with the paper, row by row.
3. Which account is in `intentos` and doesn’t appear in `por-cuenta`? Why doesn’t it come out with a 0?
4. In the console, run your query by hour using only `%H`. First, predict how many rows it gives and what they add up to. Does the sum match the total number of failures? Is that summary any use for knowing at what moment there were most?
5. In another terminal, in the same folder, check both:

   ```sh
   python3 taller.py comprobar por-cuenta
   python3 taller.py comprobar por-hora
   ```

   The program counts without SQL and compares. It uses this data first and then other data: if you wrote the numbers instead of a query that works them out, you’ll see it.

**To pick up later:** keep the two tables made by hand and the two queries.

## 3. Three or more, and what COUNT counts (30 min)

1. With your table made by hand, find which accounts failed three times or more **in the same hour of the same day**. Then complete `tres-o-mas.sql` and check it.
2. The failures in that result don’t add up to 14. Show where the missing ones are without using `HAVING`.
3. A colleague wants an alert with another rule: accounts with four failures or more in total. Who does it show? Who does it stop showing, compared with yours? Say which question each rule answers.
4. Predict `COUNT(*)`, `COUNT(equipo)` and `COUNT(DISTINCT equipo)` for the `admin` account and for `deposito`, over all their attempts. Complete `equipos.sql` with all the accounts and check it.
5. If someone counts the failures with `COUNT(equipo)`, how many do they report? Which account is left at 0, and why does that matter in an access log?
6. About the three `admin` failures, write one thing the log shows and two it doesn’t.

**To pick up later:** keep the two queries and answers 3 and 6.

## 4. Fourteen failures that turn into twenty (30 min)

The `permisos` table has one row for each area an account can open. Look at it with `SELECT * FROM permisos;`. Someone presented this report of failures by area:

```sql
SELECT area, COUNT(*) AS fallos
FROM intentos
JOIN permisos ON permisos.cuenta = intentos.cuenta
WHERE resultado = 'falla'
GROUP BY area;
```

1. Without running it, use your table by account to work out how many rows are left after joining. Do it account by account.
2. Run the query and add up the three areas. Explain the difference from 14 in two parts: which accounts add too much and which one disappeared.
3. Are the numbers by area wrong? Write what the one for `repuestos` means and what you can’t do with the three of them.
4. What total would it give with `LEFT JOIN`? Predict it and check it.
5. Complete `con-areas.sql`: by account, how many failures and how many areas it can open. The failures have to add up to 14 again. Check it.

**To pick up later:** keep the query and the explanation from item 2.

## 5. The storeroom door (25 min)

No help. You can use the console and your earlier queries.

The storeroom door opens with a card. The system keeps the rejections in the `rechazos` table: when the same card is rejected several times in the same minute, it puts them together in a single row, with the time of the first one in `desde` and the number in `veces`. The `turnos` table has one row for each shift a person works.

Delfina presented this report:

> On October 3 the door rejected cards 15 times: 9 on the morning shift and 6 on the afternoon shift. I joined `rechazos` with `turnos` and checked it: before and after joining there are 9 rows, and both times they add up to 15. Nothing was lost or repeated. I propose checking the reader in the morning, which is when it fails most.

Hand in a verdict of no more than ten lines: which part of the report holds up, which part doesn’t, the evidence for each thing and what information you’d ask for before touching the reader. Include the correct count of rejections by card in `puerta.sql`.

When you finish, check the six files:

```sh
python3 taller.py comprobar
```

**To pick up later:** keep the verdict and the six queries.

---

When you finish, paste your tables made by hand, the six queries, what the program answered and your verdict. Then you can open the reference solution.
