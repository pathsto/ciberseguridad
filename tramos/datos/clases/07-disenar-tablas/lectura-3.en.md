---
original: 37275cf82511
---
# Joining again and counting

## Splitting is a promise

Whoever splits a spreadsheet promises that nothing was lost. You check it backwards: you join the tables and compare the result with the spreadsheet. You have to get **the same rows, not one more and not one fewer**.

This is how the radio station, which is fictional, ended up: `personas(persona, telefono)`, `estudios(estudio, piso)`, `programas(programa, estudio)` and `equipo(programa, persona, funcion)`. The original spreadsheet is the table `planilla`.

Each table is filled from the spreadsheet. `SELECT DISTINCT` chooses columns and discards repeated rows:

```sql
INSERT INTO estudios
SELECT DISTINCT estudio, piso FROM planilla;
```

To join them you use `JOIN`: for each row of one table it looks in the other for the ones that meet the `ON` condition, and builds a row with both. You start from `equipo`, which has one row for each row of the spreadsheet:

```sql
SELECT equipo.programa, programas.estudio, estudios.piso,
       equipo.persona, personas.telefono, equipo.funcion
FROM equipo
JOIN programas ON programas.programa = equipo.programa
JOIN estudios ON estudios.estudio = programas.estudio
JOIN personas ON personas.persona = equipo.persona;
```

```text
programa  estudio  piso  persona  telefono  funcion
--------  -------  ----  -------  --------  -------
Faro      A        1     Beto     555-0132  opera
Faro      A        1     Lía      555-0131  conduce
Mareas    B        2     Ciro     555-0133  opera
Mareas    B        2     Lía      555-0131  conduce
Ronda     A        1     Beto     555-0132  opera
```

They’re the five rows. The order changed, and it doesn’t matter: a table doesn’t promise an order.

## One row too many

Someone proposes just two tables, because “both have the studio, and that joins them”: `gente(persona, telefono, funcion, estudio)`, the people, and `grilla(programa, estudio, piso)`, the schedule. Joining them by `estudio` gives six:

```text
programa  persona  funcion
--------  -------  -------
Faro      Lía      conduce
Ronda     Lía      conduce
Faro      Beto     opera
Ronda     Beto     opera
Mareas    Lía      conduce
Mareas    Ciro     opera
```

The five original ones are there. The extra one says that Lía hosts Ronda, and it’s false. Adding a row is also losing information: you no longer know which one is true.

Why did it happen? In studio A there are two people and two shows. The column the tables share doesn’t identify a row in either of them, and every combination comes out. The practical rule: **what stays in both parts, whether one column or several, has to be the key of one of them**. That way, each row finds a single match.

## Comparing without going by eye

With five rows, reading is enough. With thousands, it isn’t. `A EXCEPT B` returns the rows of A that aren’t in B. It’s best to run two, one in each direction, and count as well (`unida` is the joined result):

| Check | What it finds | What escapes it |
| --- | --- | --- |
| planilla `EXCEPT` unida | Missing rows | The extra ones |
| unida `EXCEPT` planilla | Extra rows | Repeated ones: `EXCEPT` shows them only once and, if they were already in the spreadsheet, not at all |
| `count(*)` on both | That there isn’t the same number | Which ones they are: a missing one and an extra one cancel out |

If the spreadsheet has no repeated rows, both queries empty and the same count are enough to say that they’re the same rows.

## What that comparison doesn’t prove

Go back to `persona → funcion`. Today each person always has the same role. If someone stores `funcion` in `personas`, joining gives the same five rows as ever. The mistake shows up the day Lía runs the desk for a show: there is one place and two values. **The comparison says that nothing was lost today. Whether the design will hold up tomorrow is for the rules to say.**

You also have to look at which fact each column states. A show’s studio and the studio the March 3 broadcast went out from can have the same value and be two facts. If the show moves, the first one changes and the second one doesn’t.

## To decide without help

The station adds a show, Alba, which Ciro does. It has no studio yet: that cell is empty (`NULL`). You split the spreadsheet, now with six rows, into the same four tables and run the join above. How many rows do you get? What would you change, in the tables or in the query? Write it down before the check.

## To take away

- A fact written in several rows can contradict itself, has nowhere to go if the rest is missing, and goes away with what gets deleted.
- The rules say which column determines which. Rows can rule it out, not prove it.
- Each column depends on the key: on all of it, and without going through another column.
- Splitting is finished when you’ve joined again and got the same rows. That proves you lost nothing today, not that the design is good.

> **Source:** the condition for splitting without loss, from [Lossless join decomposition](https://en.wikipedia.org/wiki/Lossless_join_decomposition), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: translation and a simplified version for two tables. `JOIN`, `DISTINCT` and `EXCEPT`, from [SELECT](https://www.sqlite.org/lang_select.html), in the SQLite documentation, in the public domain. The case and the outputs are our own: they were run in SQLite 3.51.0.
