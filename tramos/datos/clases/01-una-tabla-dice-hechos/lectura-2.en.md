---
original: be165c166431
---
# Two rows are enough to rule out a key

## What a key is

For the database to recognize a repeated row, you have to tell it what distinguishes one row from another. That’s a **key**: one column, or several together, whose values aren’t repeated in two rows. If you know the key, you know which row you’re talking about.

When several columns are needed, it’s a **composite key** and you look at the whole combination. In (frasco, jurado), 14 can be repeated and Inés can be repeated. What can’t be repeated is “14, Inés”.

The one chosen for the table is called the **primary key**.

## A worked case

We’ll go on with the four scores from the fictional contest. We number the rows only so we can name them:

| row | frasco | jurado | puntaje |
| --- | --- | --- | --- |
| 1 | 14 | Inés | 8 |
| 2 | 14 | Omar | 8 |
| 3 | 21 | Inés | 6 |
| 4 | 21 | Omar | 9 |

To test a key, look for **two different rows that have the same values in all the key’s columns**. If you find them, the key is ruled out, and there’s no need to go on.

- `frasco`: rows 1 and 2 have 14. Ruled out.
- `jurado`: rows 1 and 3 have Inés. Ruled out.
- (frasco, puntaje): rows 1 and 2 have “14, 8”. Ruled out.
- (frasco, jurado): “14, Inés”, “14, Omar”, “21, Inés”, “21, Omar”. None is repeated.

For (frasco, jurado) we didn’t find that pair of rows. Write it down like this, **“I didn’t rule it out with this data”**, and not “it’s the key”. The difference is the subject of the next reading.

## What the database does

When you create the table, you add one line. Here, on purpose, with a key we already know doesn’t work:

```sql
CREATE TABLE puntajes (
  frasco   INTEGER NOT NULL,
  jurado   TEXT NOT NULL,
  puntaje  INTEGER NOT NULL,
  PRIMARY KEY (frasco)
) STRICT;
```

After that come the same four `INSERT`s, on lines 8 to 11, and at the end a `SELECT` that counts the rows. The output (`filas que entraron` means “rows that got in”):

```text
Runtime error near line 9: UNIQUE constraint failed: puntajes.frasco (19)
Runtime error near line 11: UNIQUE constraint failed: puntajes.frasco (19)
14|Inés|8
21|Inés|6
filas que entraron|2
```

`UNIQUE constraint failed: puntajes.frasco` means that value of `frasco` was already there. The row on line 9 is the one for Omar and jar 14; the one on line 11 is for Omar and jar 21.

There are three things to look at:

1. **The database compares each row with the ones that already got in.** For each value of the key, the first one gets in, and the ones that repeat it are rejected. That’s why 2 were left: there are two different jars.
2. **The shell carried on after each message.** Reaching the end doesn’t mean everything was loaded. You have to count: 2 out of 4 got in.
3. **The rejected rows weren’t false.** Omar did give those two scores. What’s wrong is the key, and the consequence is a table with true facts missing.

## For you to complete: bookings for a court

Fictional case. A club writes down who uses each court:

| row | court | day | time | person |
| --- | --- | --- | --- | --- |
| 1 | north | Monday | 18:00 | Fede |
| 2 | north | Monday | 19:00 | Gala |
| 3 | south | Monday | 18:00 | Gala |
| 4 | north | Tuesday | 18:00 | Fede |

Someone proposes three keys. Complete the table on paper:

| Key | Two rows that rule it out | How many would get in |
| --- | --- | --- |
| `court` | 1 and 2 | 2: north and south |
| (court, time) | … | … |
| (court, day, time) | … | … |

The check asks you about the second one.

> **Source:** the idea of a key, a composite key and a primary key, adapted from [Database Design, 2nd edition, chapter 8, “Types of Keys”](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.08%3A_The_Entity_Relationship_Data_Model), by Adrienne Watt, under a CC BY license (the page doesn’t give the version). Changes: translation, shortening and our own examples. What `PRIMARY KEY` requires, from §3.5 of [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), and the fact that the shell carries on after an error, from the `.bail` option in [Command Line Shell For SQLite](https://www.sqlite.org/cli.html), both in the public domain. All in English. The output is real, from SQLite 3.51.0.
