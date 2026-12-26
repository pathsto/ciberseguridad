---
original: 1e319bb2e03f
---
# And, or, not and parentheses

## Three words for joining conditions

Each comparison gives true (T) or false (F) on a row. `AND` asks for **both** to be met. `OR` asks for **at least one**: if both are met, that counts too. With two conditions there are four possible cases, and this table has them all:

| First | Second | First `AND` second | First `OR` second |
| --- | --- | --- | --- |
| T | T | T | T |
| T | F | F | T |
| F | T | F | T |
| F | F | F | F |

`NOT` flips the value of a condition: what is true becomes false, and what is false becomes true.

With report 5, a closed one about a disk: `tipo = 'disco' AND estado = 'abierto'` gives T and F, that is F, and it stays out. With `OR` in the middle it gives T, and it gets through.

## One request, two readings

Irene asks for: “The open reports that are about access or network”. It’s two conditions joined by “and”, and the second one has an “or” inside. Bruno writes it in the order he heard it:

```text
sqlite> SELECT id, tipo, estado FROM avisos WHERE estado = 'abierto' AND tipo = 'acceso' OR tipo = 'red';
id  tipo    estado
--  ------  -------
1   acceso  abierto
2   red     cerrado
3   acceso  abierto
4   red     abierto
```

Report 2 is **closed** and it came out anyway. There was no error: SQLite answered a different question.

SQL groups operators in a fixed order: first the comparisons, then `NOT`, then `AND` and last `OR`. It’s the same order as in Python. Bruno’s condition is read like this:

`(estado = 'abierto' AND tipo = 'acceso') OR tipo = 'red'`

In other words: the access ones that are open, plus all the network ones, whatever their status.

## Row by row

To see what a long condition does, make a column for each part. T is true and F, false:

| id | open | access | network | Without parentheses | `open AND (access OR network)` |
| --- | --- | --- | --- | --- | --- |
| 1 | T | T | F | T | T |
| 2 | F | F | T | **T** | **F** |
| 3 | T | T | F | T | T |
| 4 | T | F | T | T | T |
| 5 | F | F | F | F | F |
| 6 | F | T | F | F | F |

The two columns on the right part ways in a single row, number 2: network and closed. With the parentheses where Irene’s sentence calls for them, that row is left out:

```text
sqlite> SELECT id, tipo, estado FROM avisos
   ...> WHERE estado = 'abierto' AND (tipo = 'acceso' OR tipo = 'red');
id  tipo    estado
--  ------  -------
1   acceso  abierto
3   acceso  abierto
4   red     abierto
```

A query can be written on more than one line: `...>` is the console waiting for the rest.

If report 2 didn’t exist, both queries would give the same result and the mistake would still be there. **Matching on today’s data doesn’t prove that they’re the same question.** To test a condition you need a row that could make it fail.

## The “and” of everyday language

“Show me the access reports **and** the network ones” takes `OR`. In everyday language, that “and” joins two groups. In SQL, the condition is evaluated on one row at a time, and no row has two values in `tipo` at once: `tipo = 'acceso' AND tipo = 'red'` lets none through. Before writing the operator, ask: “does the same row have to meet both, or is one enough?”.

You also have to repeat the column. `tipo = 'acceso' OR 'red'` doesn’t compare `tipo` with `'red'`. SQLite accepts it without warning, and the `'red'` on its own counts as false: only the access ones come out. You write `tipo = 'acceso' OR tipo = 'red'`.

## To complete: what NOT negates

`NOT` is grouped before `AND`. So, without parentheses, it negates only the comparison next to it:

| Condition | Rows that get through |
| --- | --- |
| `NOT tipo = 'acceso' AND estado = 'abierto'` | 4 |
| `NOT (tipo = 'acceso' AND estado = 'abierto')` | 2, 4, 5 and 6 |

The first asks for open reports that aren’t about access. The second asks for all of them except the ones that are about access and open.

Complete this on paper, with report 6, which is about access and closed: “In the first it doesn’t get through because ___. In the second it does because what’s in the parentheses gives ___, and NOT ___”. Keep the sentence for the check.

> **Source:** the order of the operators and what counts as false, from §2 and §14 of [SQL Language Expressions](https://www.sqlite.org/lang_expr.html), SQLite documentation, in the public domain. The comparison with and without parentheses is adapted from [Databases and SQL: Filtering](https://swcarpentry.github.io/sql-novice-survey/03-filter.html), by The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, another table, the row-by-row working and the examples with NOT.
