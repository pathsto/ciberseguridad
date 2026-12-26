---
original: 789be4999277
---
# Three answers: yes, no and not known

## One part is known and the other isn’t

The fictional case of the butterfly house continues. Now the question has two parts: on which days was it cold **and** the heater was off?

```text
sqlite> SELECT dia, grados, estufa, grados < 20 AND estufa = 'no' AS resultado FROM mediciones;
dia        grados  estufa  resultado
---------  ------  ------  ---------
lunes      24      no      0
martes     17      no      1
miércoles  -null-  no      -null-
jueves     22      no      0
viernes    19      sí      0
sábado     -null-  sí      0
domingo    25      sí      0
```

Look at Wednesday (`miércoles`) and Saturday (`sábado`). Both are missing the temperature, and yet they give different results:

- **Wednesday: unknown.** The heater was off. If it was 15 degrees, the answer is yes; if it was 23, it is no. It depends on the missing data.
- **Saturday: false.** The heater was on, so the second part is false. Whether it was 15 or 23 degrees, the answer is no. The missing data changes nothing.

## Try both values

That gives a way to reason it out without memorizing a table. Wherever there is an “unknown,” try true and then false:

- if both give the same, that is the result;
- if they give different results, the result is unknown.

| Expression | If it were true | If it were false | Result |
| --- | --- | --- | --- |
| false `AND` unknown | false | false | **false** |
| true `AND` unknown | true | false | **unknown** |

In the practice you will fill in the whole truth table this way, with `AND`, `OR` and `NOT`.

## To complete

Let’s change the “and” for an “or”: on which days was it cold **or** the heater was on? The condition is `grados < 20 OR estufa = 'sí'`. Write on paper, before going on:

- Wednesday: the heater was off. If it was cold, it gives ___; if not, it gives ___. The result is ___.
- Saturday: the heater was on. If it was cold, it gives ___; if not, it gives ___. The result is ___.
- Which of the two days comes out with that condition in `WHERE`?

## Negating doesn’t rescue the row

`NOT` turns the answer around: what is true becomes false and the other way round. What is unknown stays unknown. If you don’t know whether it was cold, you don’t know whether it wasn’t cold either.

```text
sqlite> SELECT dia, grados FROM mediciones WHERE NOT (grados < 20);
dia      grados
-------  ------
lunes    24
jueves   22
domingo  25
```

In the table from class 2, which has only true and false, negating a condition brings all the cases that were missing. Not here: Wednesday and Saturday are still out.

## How far the trick goes

Trying both values works for **one operation at a time**. The database doesn’t look at the whole condition. With `grados < 20 OR grados >= 20`, you can say it gives true for any temperature. The database first resolves each part, gets unknown and unknown, and joins them: unknown. Five rows come out, not seven.

## In or out?

If you say nothing, `WHERE` leaves the doubtful rows out. Whether that is right or wrong, the database doesn’t know: it depends on the question.

| What you need | What you do with what isn’t known | Condition |
| --- | --- | --- |
| the days when it is **on record** that it was cold | it stays out | `grados < 20` |
| the days that have to be **reviewed** because it may have been cold | it goes in | `grados < 20 OR grados IS NULL` |

Both queries are right and they answer different things. The mistake is to use the first, not see Wednesday and conclude that it wasn’t cold that day.

If you combine that second condition with another one, use parentheses. `AND` is resolved before `OR`, so `estufa = 'no' AND (grados < 20 OR grados IS NULL)` doesn’t ask the same thing without them.

> **Source:** what `AND` and `OR` give when one part is NULL, and that `AND` goes before `OR`, from [SQL Language Expressions](https://www.sqlite.org/lang_expr.html), by the SQLite project, in the public domain. PostgreSQL, another widely used database, publishes [the same table](https://www.postgresql.org/docs/17/functions-logical.html) and calls the third value “unknown.” That you have to decide whether the doubtful rows go in, adapted from [Missing Data](https://swcarpentry.github.io/sql-novice-survey/05-null.html), by The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, our own case and the method of trying both values.
