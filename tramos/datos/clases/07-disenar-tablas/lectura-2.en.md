---
original: a91ed2911b09
---
# Three questions for splitting a spreadsheet

Splitting a spreadsheet so that each fact is in a single place is called **normalization**. It’s done in steps. Each step is called a **normal form**, and each one answers a question. We’ll go on with the radio station, which is fictional.

## First: is there a single value in each cell?

The station’s original spreadsheet wasn’t the one you saw. It was like this, with a column `equipo`, the team:

| programa | estudio | piso | equipo |
| --- | --- | --- | --- |
| Faro | A | 1 | Lía (conduce), Beto (opera) |
| Mareas | B | 2 | Lía (conduce), Ciro (opera) |
| Ronda | A | 1 | Beto (opera) |

In `equipo` there is a list. A person understands it, but to know which shows Beto is in you have to read inside the text of each cell.

**First normal form** (1NF) asks for a single value in each cell. You get there by writing one row for each item in the list. Three rows become five, and the key becomes `programa, persona`. It’s the spreadsheet from the previous block.

Having `persona1`, `persona2` and `persona3` doesn’t fix it. It’s the same list, laid on its side: you have to look for Beto in three columns, and the fourth person doesn’t fit.

## Second: does each column depend on the whole key?

This question matters when the key has more than one column. In the five-row spreadsheet, the key is `programa, persona`. Let’s look at the others, one at a time:

| Column | What do you need in order to know it? | The whole key? |
| --- | --- | --- |
| `funcion` | `programa` and `persona` | Yes: it stays |
| `telefono` | `persona` | No, a part: it goes |
| `estudio` | `programa` | No, a part: it goes |
| `piso` | `programa`, through `estudio` | No, a part: it goes |

**Second normal form** (2NF) asks that no column depend on only a part of the key. The one that fails goes to another table, **together with a copy of the part that determines it**. That part is the key of the new table:

- `personas(persona, telefono)`, with key `persona`;
- `programas(programa, estudio, piso)`, with key `programa`;
- `equipo(programa, persona, funcion)`, with key `programa, persona`.

`persona` doesn’t disappear from `equipo`. It has to stay: it’s what lets you find the phone number again.

## Third: does any column depend on another one that isn’t the key?

Something is still repeated. This is `programas`:

| programa | estudio | piso |
| --- | --- | --- |
| Faro | A | 1 |
| Mareas | B | 2 |
| Ronda | A | 1 |

The key is a single column, so the second question is already answered. But that A is on floor 1 is still written twice. The path is `programa → estudio → piso`: you get to the floor by going through the studio.

**Third normal form** (3NF) asks that no column outside the key depend on another one that is also outside it.

**To complete.** Use the same thing as in the previous step: the column that fails goes, together with a copy of the one that determines it.

| Question | Your answer |
| --- | --- |
| Which column leaves `programas`? | … |
| Which one does it go with, and which of the two is the key of the new table? | … |
| What stays in `programas`, and why can’t `estudio` be taken out? | … |
| Where do you now write down studio C, on floor 3, which has no shows? | … |

## Which repetitions stay

After splitting, `Lía` is still written more than once: in `personas` and in each row of `equipo` where she takes part. That isn’t a repeated fact. Each row of `equipo` says something different: that she’s in Faro, that she’s in Mareas. If you delete one, a fact is lost.

The test is this: **is there anything that, if it changes, has to be corrected in two places?** The phone number, before, yes. Now it doesn’t.

> **Source:** the three normal forms, adapted from chapter [12](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.12%3A_Normalization) of *Database Design*, 2nd edition, by Adrienne Watt, CC BY (the page doesn’t say which version). Changes: translation, summary, the definitions as questions and a case of our own. The Spanish names, from [Normalización de bases de datos](https://es.wikipedia.org/wiki/Normalizaci%C3%B3n_de_bases_de_datos), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en).
