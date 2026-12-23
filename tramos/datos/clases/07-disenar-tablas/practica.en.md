---
original: a63924511968
---
# Split a spreadsheet and join it again

**Help allowed: documentation** in parts 1 to 4: the class texts, the source in part 1 and the SQLite documentation. It’s for looking up how something is written, not for being given the tables ready-made. In part 5, **no help**. Everything is free and needs no account.

It’s 180 minutes in five parts. You can stop after any of them and go on another day with what you saved under “To pick up later.”

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**What you need.** Paper, the `sqlite3` console, Python 3.9 or later and the lab folder. If you don’t have the repository, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/datos/labs/07-disenar-tablas
sqlite3 --version
python3 revisar.py preparar
```

The last command creates `trabajo/` (work), with two files to complete. An SQLite database is a file: everything you do stays in that folder.

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `sqlite3` isn’t found, install it from your system’s packages or from sqlite.org. If `python3` isn’t found, install Python from your system’s packages or from python.org.
- If the console shows `...>`, the statement is missing its final `;`. Type it and press Enter.
- If it says that a table `already exists`, you’re running a file for the second time on the same database. Delete that `.db` file from `trabajo/` and build it again.
- If you don’t have Bash, use `python3 revisar.py comprobar club` instead of `bash check.sh`.

## 1. The three forms in the source (20 min)

1. In [Database Design, chapter 12](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.12%3A_Normalization), follow the `Student_Grade_Report` example from “First Normal Form” to the end of “Third Normal Form.” PK is the primary key; a *repeating group* is the list inside a row. At each step, write down which columns leave, for which table and with which key.
2. Under “Second Normal Form,” the chapter explains what is required when the key has several columns. But its glossary, under “Key Terms and Abbreviations,” defines second normal form like this: “the relation must be in 1NF and the PK comprises a single attribute.” In the example, look for a table that is in second normal form and doesn’t meet that definition. Which part of the definition shouldn’t be there, and what should it ask for instead?
3. Choose one of the three problems the chapter names in first normal form and write a made-up row that shows it.

If the page doesn’t open, do step 1 with the radio station from reading 2 and write down that steps 2 and 3 were left unchecked.

**To pick up later:** save the example’s four final tables, with their keys.

## 2. The club’s spreadsheet, on paper (35 min)

Fictional case. A birdwatching club organizes walks. It writes everything down in a spreadsheet, with one row per person and per walk. The columns are in Spanish: `recorrida` is the walk, `fecha` the date, `sitio` the site, `contacto` the contact, `socio` the member number, `nombre` the name, `telefono` the phone number, `tarea` the task and `trae` what they bring.

| recorrida | fecha | sitio | contacto | socio | nombre | telefono | tarea | trae |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | 2027-03-06 | Loma | Irma | 12 | Nadia | 555-0112 | registro | telescopio, trípode |
| R1 | 2027-03-06 | Loma | Irma | 15 | Omar | 555-0115 | mapa | binoculares |
| R2 | 2027-03-20 | Laguna | Raúl | 12 | Nadia | 555-0112 | registro | telescopio |
| R2 | 2027-03-20 | Laguna | Raúl | 21 | Sofía | 555-0121 | recepción | binoculares, manta |
| R3 | 2027-04-10 | Loma | Irma | 15 | Omar | 555-0115 | mapa | binoculares, cuaderno |
| R3 | 2027-04-10 | Loma | Irma | 21 | Sofía | 555-0121 | recepción | manta |
| R3 | 2027-04-10 | Loma | Irma | 33 | Nadia | 555-0133 | mapa | telescopio |
| R4 | 2027-04-24 | Cantera | Delia | 33 | Nadia | 555-0133 | mapa | telescopio, trípode |

The tasks are `registro` (log), `mapa` (map) and `recepción` (reception). They bring `telescopio` (telescope), `trípode` (tripod), `binoculares` (binoculars), `manta` (blanket) and `cuaderno` (notebook).

These are the club’s rules:

1. Each walk has a code, a date and a site. There can be two walks on the same date.
2. Each site has a single contact person, who keeps the key to the gate. One person can be the contact for several sites. The current one is written down: the club doesn’t keep who it was before.
3. Each member has a number that isn’t repeated, a name and a phone number. Two members can have the same name or share a phone number.
4. On each walk, each member signed up has a single task. On another walk they can have another.
5. Each member signed up brings at least one thing. They can bring several, and several people can bring the same thing.

Without a computer:

1. Take the spreadsheet to first normal form. Write the new rows for R1 and R4 and count how many there are in total. What’s the key now?
2. For each of these columns, write down which column or columns determine it, as few as possible, and by which rule: `fecha`, `sitio`, `contacto`, `nombre`, `telefono`, `tarea`.
3. These four arrows don’t hold: `nombre → telefono`, `fecha → recorrida`, `socio → tarea`, `sitio → recorrida`. For each one, say whether the rows already rule it out, and which ones, or whether only a rule does.
4. Write which tables you would split it into, with the key of each one. Next to each column you move, say whether it depended on a part of the key or on another column.

**To pick up later:** save the list of arrows and your design. Don’t open part 4 yet.

## 3. Three problems with specific rows (25 min)

`club.sql` loads the same spreadsheet in first normal form, into a table called `planilla` (spreadsheet). Use a test database, so you can break it safely:

```sh
sqlite3 -bail trabajo/prueba.db ".read club.sql"
sqlite3 trabajo/prueba.db
```

The second command opens the console. Type `.headers on` and `.mode column` there, to see the names of the columns. To leave, `.quit`.

1. `SELECT count(*) FROM planilla;` Does it give what you counted on paper?
2. **A change half done.** From now on, Bruno has the gate key for Loma. Someone takes care of the next walk at that site, R3, and corrects only that one. Predict how many rows the second statement will show:

   ```sql
   UPDATE planilla SET contacto = 'Bruno' WHERE recorrida = 'R3';
   SELECT DISTINCT sitio, contacto FROM planilla WHERE sitio = 'Loma';
   ```

   Which rows contradict each other? Can the database say which one holds?
3. **A fact that doesn’t go in.** The club gets a new site, Molino, with Tito as its contact. There’s no walk there yet. Predict what this answers:

   ```sql
   INSERT INTO planilla (sitio, contacto) VALUES ('Molino', 'Tito');
   ```

   The table was created with `NOT NULL` on its columns: it doesn’t accept a missing value. If you took that away, the row would go in. What would that row say, and which walk would it be?
4. **A fact that is lost.** R4 is called off and has to be deleted. Before doing it, write down what will be lost besides that walk. Then:

   ```sql
   DELETE FROM planilla WHERE recorrida = 'R4';
   SELECT DISTINCT sitio, contacto FROM planilla;
   ```

   Was member 33 lost too? Why?

**To pick up later:** save the three outputs with the row that shows each problem.

## 4. Split, join and compare (55 min)

1. Open `trabajo/partir-club.sql` with your editor. Its comments are in Spanish: they say that the first table is solved, that the others and the join are yours, and that you should keep the names of the spreadsheet’s columns. The table `socios` (members) is already done: use it as a model. Keep the type of each column too: `INTEGER` for `socio`, `precio` and `cantidad`, and `TEXT` for the rest. If you change the type, the same row can appear under both `Faltan` and `Sobran`: to SQLite, the number 12 and the text “12” are different. Write the others following your design, each with its `PRIMARY KEY` and its `INSERT ... SELECT DISTINCT`. A two-column key is written at the end, like this: `PRIMARY KEY (recorrida, socio)`.
2. At the end, write the join. `CREATE VIEW unida AS` followed by a `SELECT` saves the query under that name, and you can then use it as if it were a table. It has to give the nine columns and come from your tables, not from `planilla`.
3. Predict how many rows each table will have and how many `unida` (joined) will give. Build a new database and run your file:

   ```sh
   sqlite3 -bail trabajo/club.db ".read club.sql"
   sqlite3 -bail trabajo/club.db ".read trabajo/partir-club.sql"
   sqlite3 -bail trabajo/club.db ".read comparar-club.sql"
   ```

   The last one shows both counts, the rows that are missing (`Faltan`) and the extra ones (`Sobran`). If you correct your file, delete `trabajo/club.db` and repeat all three.
4. **A loose join.** In `sqlite3 trabajo/club.db`, count what happens if you join the tasks with what each person brings **only by `socio`**, without the walk. Replace the names with those of your tables:

   ```sql
   SELECT count(*) FROM traen JOIN tareas ON tareas.socio = traen.socio;
   ```

   Predict the number. If that join were in `unida`, with the walk always taken from `traen`, in the column and in the other joins, would anything appear under `Sobran`? Look at what each extra row contains before answering.
5. **The three problems, again.** In the same database, change Loma’s contact to Bruno, enter the site Molino with Tito and delete R4 from the tables where it appears. Before each one, write how many rows you’re going to touch. After each one, show with a query that the problem from part 3 is gone.
6. Run `bash check.sh`. It does three checks, in a separate database in memory: it joins your tables and compares them with the spreadsheet; it repeats the same with another 30 made-up spreadsheets that follow the club’s rules; and it looks for any fact that is still repeated. Predict which one can fail even if the first is fine.

The output of `check.sh` is in Spanish. `Faltan … y sobran …` counts missing and extra rows. The second line says whether other spreadsheets with the same rules also give the same rows (`salen las mismas filas`) or not (`no`). `Cada dato en un solo lugar` is “each fact in one place,” with `sí` or `no`. `se repite … depende solo de` is “is repeated: it depends only on,” `no alcanza para decir` is “isn’t enough to tell,” `no tiene PRIMARY KEY` is “has no primary key,” `la clave tiene columnas de más` is “the key has columns to spare,” and `una fila que la planilla no dice` is “a row the spreadsheet doesn’t state.” `Está bien` is “it’s right” and `Todavía no`, “not yet.”

If `check.sh` doesn’t understand your design because you added columns of your own, such as a code for each site, that doesn’t mean it’s wrong. Write down why you added them and compare with the solution.

**To pick up later:** save `partir-club.sql`, the comparison and the output of `check.sh`.

## 5. The club’s sales (45 min)

**No help**, and without running anything until step 4. The same fictional club sells field guides and accessories. This is its spreadsheet, with one row per item in each sale. It’s in `ventas.sql`. `venta` is the sale, `articulo` the item, `detalle` its description, `precio` the price and `cantidad` the quantity.

| venta | fecha | socio | nombre | articulo | detalle | precio | cantidad |
| --- | --- | --- | --- | --- | --- | --- | --- |
| V1 | 2027-03-06 | 12 | Nadia | A1 | guía de aves | 3000 | 1 |
| V1 | 2027-03-06 | 12 | Nadia | A2 | gorra | 5000 | 1 |
| V2 | 2027-03-20 | | | A1 | guía de aves | 3000 | 2 |
| V3 | 2027-03-20 | 33 | Nadia | A3 | póster del humedal | 4000 | 1 |
| V4 | 2027-04-10 | 15 | Omar | A1 | guía de aves | 3000 | 1 |
| V4 | 2027-04-10 | 15 | Omar | A2 | gorra | 5000 | 2 |
| V5 | 2027-04-24 | | | A2 | gorra | 5000 | 1 |
| V5 | 2027-04-24 | | | A3 | póster del humedal | 4000 | 1 |

The rules:

1. Each sale has a code and a date. If a member bought, their number is written down. If someone from outside bought, the number and the name are left empty.
2. Each member has a single name. Two members can have the same name.
3. Each item has a code and a single description.
4. In a sale, each item appears only once, with the quantity and the price per unit that was charged.
5. The club changes prices whenever it likes. A sale already made doesn’t change.

Someone proposed this design:

> `articulos(articulo, detalle, precio)`, `ventas(venta, fecha, socio, nombre)` and `renglones(venta, articulo, cantidad)`. I joined it with `JOIN` and got the 8 rows, none missing and none extra. It’s split correctly.

1. Write a verdict: what that comparison proves, what is wrong all the same and which rule shows it. For each thing, say what would happen with a specific change.
2. Design your tables, with the key of each one.
3. Predict how many rows your join gives if you use only `JOIN`. If it isn’t 8, say which ones are missing and what you do so they aren’t.
4. Only now, write `trabajo/partir-ventas.sql`, with the tables and the view `unida`. Run the same three steps from part 4 with `trabajo/ventas.db`, `ventas.sql`, `trabajo/partir-ventas.sql` and `comparar-ventas.sql`. Look at the rows of each table too: does any of them say something the spreadsheet didn’t?
5. Run `bash check.sh ventas`. If something doesn’t match your prediction, explain why before correcting it.
6. Write which evidence would make you change your design, and what you can’t know from these eight rows.

**To pick up later:** save your verdict and your first design, even if you corrected it, before opening the solution.

> **Source:** the example in part 1, from chapter [12](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.12%3A_Normalization) of *Database Design*, 2nd edition, by Adrienne Watt, CC BY (the page doesn’t say which version); one sentence is quoted. The console commands, from [Command Line Shell For SQLite](https://www.sqlite.org/cli.html), in the public domain. The cases, the spreadsheets and the programs are our own.
