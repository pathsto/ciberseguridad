---
original: a2d6e3e18d08
---
# A spreadsheet that contradicts itself

## The radio station’s spreadsheet

Fictional case. A neighborhood radio station writes down who does each show. There is one row per person and per show. The names of the columns and the data are in Spanish, as in the lab: `programa` is the show, `estudio` the studio, `piso` the floor, `persona` the person, `telefono` the phone number and `funcion` the role; `conduce` is “hosts” and `opera` is “runs the desk.”

| programa | estudio | piso | persona | telefono | funcion |
| --- | --- | --- | --- | --- | --- |
| Faro | A | 1 | Lía | 555-0131 | conduce |
| Faro | A | 1 | Beto | 555-0132 | opera |
| Mareas | B | 2 | Lía | 555-0131 | conduce |
| Mareas | B | 2 | Ciro | 555-0133 | opera |
| Ronda | A | 1 | Beto | 555-0132 | opera |

It reads well and has no mistakes. But some facts are written several times: that studio A is on floor 1 appears in three rows. That brings three problems.

**1. A change is left half done.** Lía’s phone number changes and someone corrects the Faro row. If you then ask for Lía’s phone number in a database with that spreadsheet, SQLite answers this:

```text
persona  telefono
-------  --------
Lía      555-0139
Lía      555-0131
```

Both rows look equally good. Nothing in the spreadsheet says which one holds.

**2. A fact can’t be entered.** The station sets up studio C on floor 3. It has no shows yet. There is nowhere to write it down: each row is about a person in a show, and here there isn’t one.

**3. A fact is lost on deletion.** Mareas ends and its two rows are deleted. With them goes the only thing that said that studio B is on floor 2 and what Ciro’s phone number is. Nobody meant to delete that.

All three have the same cause: a row that is about one thing, who takes part in a show, also carries facts about others: the studio and the person.

## Who determines whom

To know what is superfluous in each row you need one question: **if I know this value, is that other one settled?** When the answer is yes, we say that one column **determines** the other, or that there is a **functional dependency**. It’s written with an arrow: `persona → telefono`.

It’s the same idea as a function: each input gets a single output. It doesn’t have to work the other way around. Two people can share a phone number and the arrow still holds.

The answer doesn’t come from looking at the rows. It comes from the **rules** of whoever uses the data. These are the station’s:

1. Each show is always made in the same studio. A studio can have several shows.
2. Each studio is on one floor.
3. Each person has a name that isn’t repeated at the station and a single phone number.
4. In each show, each person has a single role. In another show they can have another.

With the rules, the arrows look like this:

| Arrow | Does it hold? | Why |
| --- | --- | --- |
| `programa → estudio` | Yes | Rule 1 |
| `estudio → piso` | Yes | Rule 2 |
| `persona → telefono` | Yes | Rule 3 |
| `programa, persona → funcion` | Yes | Rule 4: you need both |
| `estudio → programa` | No | Faro and Ronda are made in A: the rows already show it |
| `persona → funcion` | No | Rule 4 allows it to change |

Look at the last one. In the five rows, Lía always hosts and Beto always runs the desk. From the rows alone you would say yes. **Rows can rule out an arrow, but they can’t prove it**: they show what has happened so far, and the rule says what can happen tomorrow.

The **key** of a table is the column, or group of columns, that identifies each row. Here it’s `programa, persona`: with both you know which row you’re talking about, and with only one you don’t.

> **Source:** what a functional dependency is and the three problems (changing, adding and deleting), adapted from chapters [11](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.11%3A_Functional_Dependencies) and [12](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.12%3A_Normalization) of *Database Design*, 2nd edition, by Adrienne Watt, CC BY (the page doesn’t say which version). Changes: translation, summary and a case of our own. The spreadsheet, the rules and the distinction between ruling out and proving are our own.
