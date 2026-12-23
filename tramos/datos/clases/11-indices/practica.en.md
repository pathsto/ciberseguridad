---
original: fb941142f28b
---
# Three hundred thousand rows

**Help allowed: documentation** in parts 1 to 4: the class’s texts, the lab’s `README.en.md` and the SQLite pages. It’s for looking up how something is written, not for being given the finished predictions. In part 5, **no help**. Everything is free and needs no account.

It’s 130 minutes in five parts. You can stop at the end of any of them. The best place to stop is after part 3.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**What you need.** Paper, Python 3.9 or later, about 100 MB free and the lab folder. If you don’t have it, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/datos/labs/11-indices
bash preparar.sh
sqlite3 --version
```

`preparar.sh` builds `trabajo/pasadas.db`, the database of the fictional cable car from the readings, with 300,000 invented rows. They always come out the same. The last command tells you whether you have the SQLite shell. The lab writes its messages in Spanish; `README.en.md` translates them.

**If you don’t have the shell**, there’s no need to install it. Wherever you see `sqlite3`, type `python3 pasadas.py sql` and leave the rest the same. It shows the same thing.

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `python3` isn’t found, install Python from your system’s packages or from python.org.
- On Windows, run the commands in Git Bash, which comes with Git and includes `diff` and `sort`. There, Python may be called `python` instead of `python3`.
- If it says `no such table`, you’re in another folder or you mistyped the name of the database: the shell creates an empty one without warning. Delete that new file and go back to the lab folder.
- If it says the index already exists, you created it earlier: look with `sqlite3 trabajo/pasadas.db ".schema"` or, without the shell, with `"SELECT sql FROM sqlite_master"`.
- To start again, rename `trabajo/` and run `bash preparar.sh`. If a script can’t find `python3`, `python pasadas.py preparar` and `python pasadas.py comprobar` do the same as the two scripts.

## 1. What the documentation says (20 min)

Open [Query Planning](https://www.sqlite.org/queryplanner.html) and read §1, from 1.1 to 1.7. The drawings tell almost everything. It uses a table of fruits, states and prices.

1. Write down which section each idea is in and copy the words that support it:
   - a) Searching by `rowid` doesn’t need to scan the table.
   - b) Indexes don’t change the answer.
   - c) With a two-column index, the one on the first column alone is redundant.
2. Figure 12 searches for `Peach` with the index on fruit and state. What does it do with the state column?
3. The page doesn’t show the opposite case: searching by state with that index and nothing else. Draw the entries of the index and explain why it can’t go to the place.

If the page doesn’t open, or the 20 minutes run out, do what’s left with readings 1 and 2 and write down what you didn’t check against it.

**To pick up again:** save the three ideas with their section.

## 2. Predicting, before the index (25 min)

Look at what the table is like and at three rows:

```sh
sqlite3 trabajo/pasadas.db "SELECT sql FROM sqlite_master"
sqlite3 trabajo/pasadas.db "SELECT * FROM pasadas LIMIT 3"
```

`sqlite_master` is the table where SQLite records which tables and indexes there are. `PRIMARY KEY` marks the column that identifies each row, with no repeats. `NOT NULL` does not allow the value to be missing. `LIMIT 3` stops after three rows. In part 4 you’ll read “en una sola transacción”, in a single transaction: all the rows are committed together, at once.

The five queries are in `consultas.sql`:

| | What it asks | Condition |
| --- | --- | --- |
| A | all the rows for one pass | `pase = 'P15582'` |
| B | that pass’s rows in July | `pase = 'P15582' AND momento BETWEEN … AND …` |
| C | who went through during three minutes on 14 July | `momento BETWEEN … AND …` |
| D | row number 150000 | `id = 150000` |
| E | how many rejections there were at turnstile M07 | `molinete = 'M07' AND resultado = 'rechazado'` |

`BETWEEN x AND y` asks for what lies between the two values, both ends included. `count(*)` counts rows instead of showing them.

1. **Without running anything**, fill in the ten predictions in `trabajo/respuestas.txt`, `SCAN` or `SEARCH`: five for the database as it is (`antes`, before) and five for when an index on `(pase, momento)` exists (`despues`, after). On paper, one reason for each.
2. Check the first five. `planes.sql` has the same queries with `EXPLAIN QUERY PLAN` in front:

   ```sh
   python3 pasadas.py sql trabajo/pasadas.db planes.sql
   ```

   If any doesn’t match, don’t erase your prediction on paper: write next to it what you missed. In the file, correct it.
3. Save the rows and count the steps, the instructions SQLite executes internally:

   ```sh
   python3 pasadas.py sql trabajo/pasadas.db consultas.sql > trabajo/antes.txt
   python3 pasadas.py pasos trabajo/pasadas.db consultas.sql
   ```

   Query A returns 18 rows. How many steps did it take for each row it returned? And D?

**To pick up again:** save `trabajo/respuestas.txt`, `trabajo/antes.txt` and the table of steps.

## 3. Creating the index and comparing (35 min)

1. Create the index. Don’t run `ANALYZE` or create another one:

   ```sh
   sqlite3 trabajo/pasadas.db "CREATE INDEX pasadas_pase_momento ON pasadas (pase, momento);"
   ```

2. Repeat `planes.sql` and compare with your other five predictions. Compare the first word, and look at what it puts in parentheses for A and for B.
3. **One query other than D stayed the same as before, even though its column is in the index.** Explain why with ten invented entries of the index, not with the rule. Which index would make it search? Don’t create it.
4. Are they the same rows? Write what you expect and compare:

   ```sh
   python3 pasadas.py sql trabajo/pasadas.db consultas.sql > trabajo/despues.txt
   diff trabajo/antes.txt trabajo/despues.txt
   ```

   `diff` shows nothing if two files are the same. If it shows something, `<` is from before and `>` is from after. **It will show something here.** Is a row missing? Is there one too many? Look at the `id`, the moment and the turnstile of the one that moved.
5. Find a comparison that doesn’t depend on the order and run it. One way: sort the lines of each file with `sort`, save each result in another file and compare those two.
6. Count the steps again. In which queries did they change, and in which are they exactly the same?
7. `bash check.sh` checks the ten plans, that the index is the one asked for and that the rows are the same. It doesn’t check your explanations.

**To pick up again:** save the plans, the two comparisons and the steps from before and after.

## 4. What it costs (20 min)

1. Predict: if the table takes up about 13 MB and the index repeats two of its five columns and the `id`, how much will it all take up together? Will inserting take the same, a bit longer or several times longer?
2. Measure it. This builds the same table in a temporary folder without the index and with it, three times each:

   ```sh
   python3 pasadas.py costo
   ```

   It takes less than a minute on an ordinary computer. If it gets cut off, run it again: it deletes its own files.
3. Are the three measurements in each row alike? If the difference between “sin” (without) and “con” (with) isn’t bigger than the one among the three in a single row, close other programs and repeat.
4. The cable car inserts about 2,500 rows a day, one at a time. This test inserted 300,000 in one go. Which part of your result can be carried over to the real case and which can’t?

**To pick up again:** save the output and your answer to point 4.

## 5. The seed bank (30 min)

**No help**, and without running anything until the end. Fictional case.

A seed bank records each opening of its cold rooms:

```sql
CREATE TABLE aperturas (
  id INTEGER PRIMARY KEY,
  momento TEXT NOT NULL,
  camara TEXT NOT NULL,
  tarjeta TEXT NOT NULL
)
```

`camara` is the cold room and `tarjeta` the access card. There are 60,000 rows from about four months, 40 cards and no index. A row comes in every three minutes. Two questions keep coming up:

- **P:** which rooms a card opened in a two-week period. The staff on duty ask it many times a day, with someone waiting.
- **Q:** all the openings on one day. It’s used by a report that runs on its own, once a month, in the small hours.

There’s room for **a single index**. The three proposals:

> 1. `(momento, tarjeta)`. “It’s the best: with it, both questions give SEARCH.”
> 2. `(tarjeta, momento)`. “Q still gives SCAN, and it doesn’t matter.”
> 3. `(tarjeta)`. “It’s enough: then you filter by date, and it takes up less.”

Hand in:

- for each proposal, which plan you expect for P and for Q, and which part of the table or of the index has to be read in each case;
- which one you choose and why, and what is true in the sentence of the other two;
- which fact in the case, if it were different, would make you choose otherwise;
- what you can’t know with what’s here.

Only then build the database with `python3 pasadas.py semillas`. Make one copy per proposal, for example `cp trabajo/semillas.db trabajo/s1.db`, create its index in each and compare plans and steps. These are P and Q:

```sql
SELECT id, momento, camara FROM aperturas WHERE tarjeta = 'T17' AND momento BETWEEN '2026-03-01 00:00:00' AND '2026-03-15 23:59:59';
SELECT id, momento, camara, tarjeta FROM aperturas WHERE momento BETWEEN '2026-03-09 00:00:00' AND '2026-03-09 23:59:59';
```

To avoid typing them each time, save them in `trabajo/semillas.sql`. In `trabajo/planes-semillas.sql` put the same two, each with `EXPLAIN QUERY PLAN` in front. Then, on each copy and with its index already created:

```sh
python3 pasadas.py sql trabajo/s1.db trabajo/planes-semillas.sql
python3 pasadas.py pasos trabajo/s1.db trabajo/semillas.sql
```

**To pick up again:** save your decision before opening the solution.

> **Source:** §1 of [Query Planning](https://www.sqlite.org/queryplanner.html) and §1.1 of [EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html), by the SQLite project, in the [public domain](https://www.sqlite.org/copyright.html). The cases, the queries, the databases and the program are our own.
