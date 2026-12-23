---
original: dbf8893deaf6
---
# What distinguishes one loan from another

**Help allowed: documentation** in parts 1 to 4: the class texts, the linked book and the SQLite documentation. It’s for understanding a word or a command, not for getting the answer. In part 5, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. You work on paper first; the database comes in later.

**What you need.** For parts 1, 2 and 5, paper. For part 3, SQLite 3.37 or newer; for part 4, also Bash and Python 3. macOS already comes with SQLite. On Debian or Ubuntu you install it with `sudo apt install sqlite3`. For Windows there’s a program on the [SQLite download page](https://www.sqlite.org/download.html), or you can use the virtual machine from Architecture. If you can’t install it, part 3 has the saved outputs and part 4 has a printed round.

It’s 115 minutes in five parts. You can stop at the end of any of them and go on another day.

The lab keeps its Spanish names and messages: `prestamos` (loans), `recibo` (receipt), `socio` (member), `herramienta` (tool), `salida` (date out), `vence` (due date), `filas que entraron` (rows that got in), `ninguno` (none), `bien` (fine), `MAL` (wrong).

**The sheet.** Fictional case. A tool library lends gouges, clamps and planes to luthiers, the people who make and repair stringed instruments. Each line is a loan:

| recibo | socio | herramienta | salida | vence |
| --- | --- | --- | --- | --- |
| 201 | Ema | gubia-2 | 2026-03-03 | 2026-03-10 |
| 202 | Ema | prensa-1 | 2026-03-03 | 2026-03-10 |
| 203 | Bruno | cepillo-1 | 2026-03-03 | 2026-03-10 |
| 204 | Dalia | gubia-2 | 2026-03-11 | 2026-03-18 |
| 205 | Ema | cepillo-1 | 2026-03-11 | 2026-03-18 |
| 206 | Bruno | prensa-1 | 2026-03-12 | 2026-03-19 |
| 207 | Ema | gubia-2 | 2026-03-20 | 2026-03-27 |
| 208 | Dalia | formon-1 | 2026-03-20 | 2026-03-27 |

`salida` is the day the tool was taken and `vence` is the last day to return it. In the tool labels, `gubia` is a gouge, `prensa` a clamp, `cepillo` a plane and `formon` a chisel.

## 1. The book’s words (20 min)

1. In [Database Design, chapter 7](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.07%3A_The_Relational_Data_Model), in English, read “Column”, “Domain” and “Records”, and the first two lines of “Properties of a Table”. You can skip the formula in “Relation”.
2. Write in your own words what *row*, *column* and *domain* are, and next to each one, an example from the loan sheet.
3. For `herramienta`, `salida` and `vence`, write the domain and a value that has the right type (text) and is still outside the domain.
4. The book says that a table has no duplicate rows. What have you seen SQLite do if nobody gives it a key? Write down the difference.

If the page doesn’t open, do points 2 to 4 with the first reading and note that you couldn’t compare with the book.

**To pick up later:** keep your three definitions.

## 2. On paper (25 min)

1. Write the sentence with blanks that you read in each row. Then write out in full the ones for receipts 201, 204 and 207.
2. Write down two things someone might want to know about those loans and that no row says.
3. Six people propose six keys. For each one, look for two rows that rule it out. If you don’t find them after looking at all the rows, write “none”.

| Proposed key | Two receipts that rule it out | How many rows would get in |
| --- | --- | --- |
| `socio` | | |
| `herramienta` | | |
| (socio, salida) | | |
| (socio, herramienta) | | |
| (herramienta, salida) | | |
| `recibo` | | |

4. Complete the last column: for each value of the key, the first row that has it gets in, in the order of the sheet.
5. Without looking at the rows, answer: can (socio, herramienta, salida) be repeated? How do you know?

**To pick up later:** keep the table. It’s your prediction for part 3.

## 3. Let the database say it (25 min)

1. Download the material with `git clone https://github.com/pathsto/ciberseguridad.git`, if you don’t have it yet. From the `ciberseguridad` folder:

   ```sh
   cd tramos/datos/labs/01-claves
   bash preparar.sh
   sqlite3 --version
   ```

   `preparar.sh` needs Bash and Python 3. If you’re missing either one, create the folder and copy the sheet by hand; that’s enough for this whole part:

   ```sh
   mkdir trabajo
   cp prestamos.sql trabajo/
   ```

2. Open `trabajo/prestamos.sql` with a text editor. Find the line `PRIMARY KEY (socio)`: it’s the only one you’ll change. The eight rows are already written.
3. Load the sheet with that first key:

   ```sh
   sqlite3 :memory: < trabajo/prestamos.sql
   ```

   `:memory:` asks for a database that lives in memory and disappears when it finishes. That way you start from zero each time and there’s nothing to delete. In PowerShell you write `sqlite3 :memory: ".read trabajo/prestamos.sql"`.

4. For each message, find the line it names in the file and write down the receipt. Then write down the number of “filas que entraron”.
5. Change what’s in parentheses to the next key, with a comma if there are two columns: `PRIMARY KEY (socio, salida)`. Save and load again. Repeat until you’ve tried all six.
6. Compare with your table. If something doesn’t match, first find **which row you misread** and only then correct it.
7. (socio, salida) and (socio, herramienta) let in the same number. Are they equally bad for the same reason? Say which loan is lost with each one.

**If something fails:**

- `no such table: prestamos`: the table wasn’t created. Look at the first message, further up: it’s usually a parenthesis, a comma or a column name.
- A message that names `STRICT`: your SQLite is older than 3.37. Delete that word and leave `);`. Keys behave the same way in this practice.
- `trabajo` already exists: you have a practice under way. Go on with that one, or rename the folder.

**Without SQLite:** compare with **listing A**, at the end. Those are the real outputs of the six loads.

**To pick up later:** keep the table with what you predicted and what happened.

## 4. A new round (20 min)

`preparar.sh` also built `trabajo/ronda.sql`, with nine loans drawn at random. Yours are different from anyone else’s.

1. Read the rows and, **without loading them**, complete `trabajo/respuestas.txt`: for five keys, how many rows get in and two receipts that rule it out, or `ninguno`.
2. Write down which key you have most doubts about, and why.
3. Run `bash check.sh`. It says what doesn’t match, but not the answer.
4. Load the round with one of the keys you marked `ninguno`, or with the one you doubted most, and compare.

The checker compares your answers with those nine rows. It doesn’t know whether a key is good: that’s part 5.

**Without Python:** solve **listing B** on paper. The results are in the solution: don’t open it before saving yours.

**To pick up later:** keep `respuestas.txt`.

## 5. The rules (25 min)

No help: neither texts nor documentation. The SQLite shell is fine.

You got hold of the library’s rules:

> - Each tool has its own label: `gubia-1` and `gubia-2` are two different gouges.
> - No two members in the register have the same name.
> - A person can take several tools on the same day.
> - A tool that comes back can be lent again on the same day, to whoever asks for it, including the person who returned it.
> - Each loan of one tool uses the next receipt from a single receipt book. The books come numbered from the factory and each one carries on where the previous one ended.

1. Two keys from part 2 weren’t ruled out. For each one, write which rule supports it or which permitted case breaks it.
2. Add receipts 209 and 210 to `trabajo/prestamos.sql`, before the `SELECT`s: two loans that the rules permit, chosen so that one of those two keys rejects the second. Predict what happens with each key and load the file with both.
3. Now add receipt 211, with the same data as 210 in the other four columns. With the key `recibo`, what does the database do? Is it the same loan written down twice or two loans? Who can know?
4. **A new case**, also fictional. An astronomy group lends out its two telescopes. These are the April bookings, which will stay in the same table with those of the months to come (`persona` is the person, `telescopio` the telescope, `noche` the night, `norte` north and `sur` south):

| id | persona | telescopio | noche |
| --- | --- | --- | --- |
| 1 | Nadia | norte | 2026-04-10 |
| 2 | Nadia | norte | 2026-04-11 |
| 3 | Ciro | norte | 2026-04-12 |
| 4 | Nadia | sur | 2026-04-12 |
| 5 | Ciro | sur | 2026-04-13 |
| 6 | Tobías | sur | 2026-04-14 |

Ciro wrote: “The key is `id`. That’s what it’s for, it isn’t repeated in any row and it’s a number.” The group’s rules:

> - Each telescope has its own booking pad, which started at 1 and never repeats a number.
> - Each night, each telescope is booked for one person only. If someone cancels, the row is deleted.
> - A person can book both telescopes on the same night, to compare.

Hand in your verdict on what Ciro wrote, the key you would use with the rule that supports it, a row that the rules permit and Ciro’s key rejects, and one that the rules forbid and yours rejects. More than one key has a rule that supports it: choose one, and also show a row that the rules forbid and that your key would let in.

**To pick up later:** save your verdict before opening the solution.

## Listings

**Listing A.** Real outputs from SQLite 3.51.0 with each key from part 3. The rows shown by `SELECT * FROM prestamos` have been left out; the messages and the count remain. Line 11 of the file is the one for receipt 201, line 12 the one for 202, and so on up to line 18, for 208.

```text
PRIMARY KEY (socio)
Runtime error near line 12: UNIQUE constraint failed: prestamos.socio (19)
Runtime error near line 15: UNIQUE constraint failed: prestamos.socio (19)
Runtime error near line 16: UNIQUE constraint failed: prestamos.socio (19)
Runtime error near line 17: UNIQUE constraint failed: prestamos.socio (19)
Runtime error near line 18: UNIQUE constraint failed: prestamos.socio (19)
filas que entraron|3

PRIMARY KEY (herramienta)
Runtime error near line 14: UNIQUE constraint failed: prestamos.herramienta (19)
Runtime error near line 15: UNIQUE constraint failed: prestamos.herramienta (19)
Runtime error near line 16: UNIQUE constraint failed: prestamos.herramienta (19)
Runtime error near line 17: UNIQUE constraint failed: prestamos.herramienta (19)
filas que entraron|4

PRIMARY KEY (socio, salida)
Runtime error near line 12: UNIQUE constraint failed: prestamos.socio, prestamos.salida (19)
filas que entraron|7

PRIMARY KEY (socio, herramienta)
Runtime error near line 17: UNIQUE constraint failed: prestamos.socio, prestamos.herramienta (19)
filas que entraron|7

PRIMARY KEY (herramienta, salida)
filas que entraron|8

PRIMARY KEY (recibo)
filas que entraron|8
```

**Listing B.** Printed round. It’s the one built by `bash preparar.sh 1`.

| recibo | socio | herramienta | salida | vence |
| --- | --- | --- | --- | --- |
| 840 | Hugo | cuchilla-1 | 2026-04-01 | 2026-04-08 |
| 841 | Hugo | prensa-2 | 2026-04-04 | 2026-04-11 |
| 842 | Hugo | cuchilla-1 | 2026-04-04 | 2026-04-11 |
| 843 | Vera | cuchilla-1 | 2026-04-05 | 2026-04-12 |
| 844 | Hugo | prensa-2 | 2026-04-05 | 2026-04-12 |
| 845 | Nilda | lima-4 | 2026-04-05 | 2026-04-12 |
| 846 | Hugo | prensa-2 | 2026-04-08 | 2026-04-15 |
| 847 | Ciro | lima-4 | 2026-04-09 | 2026-04-16 |
| 848 | Vera | cuchilla-1 | 2026-04-12 | 2026-04-19 |

The five keys: `socio`, `herramienta`, (socio, salida), (socio, herramienta) and (herramienta, salida).

> **Source:** the reading in part 1 is from [Database Design, 2nd edition](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)), by Adrienne Watt, in English, under a CC BY license (the page doesn’t give the version). The commands come from [Command Line Shell For SQLite](https://www.sqlite.org/cli.html), in the public domain. The instructions, the sheets and the cases are our own.
