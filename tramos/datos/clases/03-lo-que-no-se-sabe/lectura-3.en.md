---
original: ec76cc0af0ba
---
# Searching a list where something is missing

## `IN` and `NOT IN`

To compare with several values at once you use a list. `dia IN ('sábado', 'domingo')` asks whether the day is one of those, Saturday or Sunday. `NOT IN` asks whether it **is none of them**. The fictional case of the butterfly house continues:

```text
sqlite> SELECT dia FROM mediciones WHERE dia NOT IN ('sábado', 'domingo');
dia
---------
lunes
martes
miércoles
jueves
viernes
```

No surprises so far. The `dia` column is complete and so is the list.

## A NULL inside the list

Let’s try a list that is missing a value:

```text
sqlite> SELECT dia FROM mediciones WHERE dia IN ('lunes', NULL);
dia
-----
lunes
sqlite> SELECT dia FROM mediciones WHERE dia NOT IN ('lunes', NULL);
sqlite>
```

`IN` brings Monday (`lunes`). `NOT IN` brings **no** row, not even Tuesday (`martes`). It gives no warning either. To understand it, look at what each condition gives, instead of only looking at which rows come out. The columns are “is in it” and “is not in it”:

```text
sqlite> SELECT dia, dia IN ('lunes', NULL) AS esta, dia NOT IN ('lunes', NULL) AS no_esta FROM mediciones;
dia        esta    no_esta
---------  ------  -------
lunes      1       0
martes     -null-  -null-
miércoles  -null-  -null-
jueves     -null-  -null-
viernes    -null-  -null-
sábado     -null-  -null-
domingo    -null-  -null-
```

Read the list like this: “Monday and another day, I don’t know which.”

- **Is Monday in the list?** Yes. It already appeared; the other one doesn’t matter.
- **Is Tuesday in the list?** It is not known. The other one could be Tuesday.
- **Is Tuesday not in the list?** That isn’t known either, for the same reason.

`NOT IN` is equivalent to several “different from” joined with `AND`: `dia <> 'lunes' AND dia <> NULL`. The second part is always unknown. With what you saw in reading 2, the result can be false or unknown. **Never true.** And `WHERE` only lets through what is true.

## `IN` has the same problem, but it doesn’t show

With `IN`, Tuesday also gives unknown. It doesn’t come out, which is what one expected, and it looks as if the database ignored the NULL. The page you will read in the practice tells it that way, that `IN` ignores it. For knowing which rows come out of that `IN`, that is enough. For understanding why `NOT IN` ends up empty, it isn’t: the result for Tuesday was not “no,” it was “not known.”

## An empty answer is not an answer

When a query brings nothing, there are at least two explanations:

1. There is no row that meets the condition. That is an answer.
2. The condition can’t give true for any row. It answered nothing.

In the console they look the same. To tell them apart:

- **find a row that should come out** and look at what the condition gives on that row, as we did with Tuesday: a 0 and a `-null-` don’t say the same thing;
- **add up the groups** and compare with the total;
- **ask whether any data is missing** in each column the condition uses, with `IS NULL`.

## To decide with no help

Fictional case. In a warehouse, the query that looks for unchecked boxes has brought nothing for three weeks. Whoever looks at it every Monday writes down: “Everything checked.”

Before the check, write which two things may be happening, what you would do to tell them apart and what you would put in the spreadsheet in the meantime. The reading doesn’t solve it.

## To take with you

- NULL means the value is missing. It is not zero, it is not an empty text and it doesn’t say why it is missing.
- `WHERE` lets through only what is true. What is false and what is unknown stay out, with no warning.
- You ask for what is missing with `IS NULL`. Whether or not it goes into your answer is decided by the question.
- Add up the groups and compare with the total. The sum working out is not enough: they can still be badly split.
- Before believing an empty answer, look for a row that should come out.

> **Source:** what `IN` and `NOT IN` give with a NULL in the list, from the table in §8 of [SQL Language Expressions](https://www.sqlite.org/lang_expr.html), by the SQLite project, in the public domain. The exercise on `IN` with NULL and its explanation, from [Missing Data](https://swcarpentry.github.io/sql-novice-survey/05-null.html), by The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The cases and tables are our own.
