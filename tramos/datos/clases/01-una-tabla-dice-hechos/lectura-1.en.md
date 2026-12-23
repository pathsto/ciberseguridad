---
original: 8efe6587a0b8
---
# Each row states a fact

## A small sheet

Fictional case. A jam contest has several judges. Each one tastes the jars and gives them a whole-number score, from 1 to 10. The organizer writes it down like this:

| frasco | jurado | puntaje |
| --- | --- | --- |
| 14 | Inés | 8 |
| 14 | Omar | 8 |
| 21 | Inés | 6 |
| 21 | Omar | 9 |

The names of tables and columns stay in Spanish throughout the class, as they are in the lab files: `frasco` is the jar, `jurado` the judge and `puntaje` the score.

Read the first row aloud, as a complete sentence: “Inés gave jar 14 a score of 8.” The second one: “Omar gave jar 14 a score of 8.” The data changes and the sentence is always the same:

> “___ gave jar ___ a score of ___.”

That sentence with blanks says what the sheet means. It’s worth writing it before anything else, because it does three things:

- **It tells you what each row states.** A **row**, also called a record, is a fact: the pieces of data that go together.
- **It tells you what it doesn’t state.** The row doesn’t say what day the jar was tasted, or whether Inés really tasted it. It says what someone wrote down.
- **It finds what doesn’t belong.** If there’s a row at the end that says “Total, 31”, it doesn’t fit the sentence. It isn’t a score: it’s another kind of data and goes somewhere else.

A **column**, also called a field, is one of the blanks: it always holds the same kind of data. A **table** is the set of rows you read with the same sentence. Neither the order of the rows nor the order of the columns changes what it says.

## Which values a column can have

Scores go from 1 to 10. That set of acceptable values is the column’s **domain**. The domain of `frasco` is the numbers of the jars entered in the contest. 70 is a number, but it isn’t in the domain of `puntaje`.

## The same sheet in a database

A **database** stores tables and answers questions about them. In this stage you’ll use **SQLite**, a free program that runs on your computer. You talk to it in **SQL**, a language made for that. You don’t need to write SQL today: reading it is enough.

```sql
CREATE TABLE puntajes (
  frasco   INTEGER NOT NULL,
  jurado   TEXT NOT NULL,
  puntaje  INTEGER NOT NULL
) STRICT;

INSERT INTO puntajes VALUES (14, 'Inés', 8);
INSERT INTO puntajes VALUES (14, 'Omar', 8);
INSERT INTO puntajes VALUES (21, 'Inés', 6);
INSERT INTO puntajes VALUES (21, 'Omar', 9);
INSERT INTO puntajes VALUES (14, 'Inés', 8);
INSERT INTO puntajes VALUES (30, 'Inés', 'siete');
INSERT INTO puntajes VALUES (30, 'Inés', 70);

SELECT * FROM puntajes;
```

- `CREATE TABLE` creates the table `puntajes` (scores) with its three columns. `INTEGER` is a whole number and `TEXT` is text. `NOT NULL` asks for the value not to be missing. `STRICT` asks for each column’s type to be respected.
- Each `INSERT` tries to add a row, with the values in the order of the columns.
- `SELECT * FROM puntajes` shows everything that was kept.

The last three rows weren’t in the sheet: we added them to see what the database does. `'siete'` is the word for seven. This is the output, exactly as it appears:

```text
Runtime error near line 12: cannot store TEXT value in INTEGER column puntajes.puntaje (19)
14|Inés|8
14|Omar|8
21|Inés|6
21|Omar|9
14|Inés|8
30|Inés|70
```

The first line is an error message: on line 12, the one with `'siete'`, something tried to store text in a column of integers. That row didn’t get in. The shell reported it **and carried on** with the next one. Below are the six that did get in, with their values separated by `|`.

Look at the last two. The database accepted the row for Inés and jar 14 again, identical to the first. And it accepted a 70, because it’s an integer: **the type is wider than the domain**.

The repeated row adds no fact: it says the same thing twice. But anyone adding up the scores for jar 14 will get 24 instead of 16. The same happens in an access log: if a load is repeated, attempts appear that never took place. How do you tell the database that the row was already there? That comes in the next reading.

> **Source:** the definitions of row, column, table and domain, and the fact that order doesn’t matter, adapted from [Database Design, 2nd edition, chapter 7](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.07%3A_The_Relational_Data_Model), by Adrienne Watt, under a CC BY license (the page doesn’t give the version). Changes: translation, shortening and our own example. What `STRICT` does, from [STRICT Tables](https://www.sqlite.org/stricttables.html), by SQLite, in the public domain. Both in English. The output is real, from SQLite 3.51.0; in other versions the message changes a little, for example `Error: near line 12` in 3.37 or `Error near line 12` in 3.53.
