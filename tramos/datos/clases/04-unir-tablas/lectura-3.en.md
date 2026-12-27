---
original: cf0873eda3c7
---
# Repeating nobody

## Two loans, two rows

The same fictional group has an old notebook where each loan was written down with the member’s **name** instead of their number. Someone copied it into two small tables:

| Loan | Item | Written down |
| --- | --- | --- |
| 31 | Refractor 60 | Bruno |
| 32 | Reflector 76 | Carla |

| Number | Name |
| --- | --- |
| 41 | Bruno |
| 42 | Bruno |

They joined them by name, with `ON p.anotado = s.nombre` (`anotado` is the name written down), and counted: there were two loans and two rows came out. “They’re all here,” they said. This is the result:

```text
┌────┬──────────────┬─────────┬────────┬────────┐
│ id │    equipo    │ anotado │ numero │ nombre │
├────┼──────────────┼─────────┼────────┼────────┤
│ 31 │ Refractor 60 │ Bruno   │ 41     │ Bruno  │
│ 31 │ Refractor 60 │ Bruno   │ 42     │ Bruno  │
└────┴──────────────┴─────────┴────────┴────────┘
```

Look at the `id` column before you go on, and decide whether they’re right.

## Where a repeated row comes from

A row of a join isn’t “a loan”: it’s **a pair**. If a loan has two arrows, it comes out twice.

Something coming out more than once isn’t always a mistake. In the first reading Nadia appeared in two rows, and that was fine: Nadia had two loans. To tell the cases apart, ask yourself what is repeated and whether it can repeat in the real world:

- A **member** can have several loans. Repeating is to be expected.
- A **loan** is made to one member. If it repeats, the join found more than one for the same loan.

For a loan to have at most one arrow, the column used for the join has to be **unique** on the members’ side: no value may be in two rows. The number is, because it’s the table’s **key**, the column that says which row you mean, and the database won’t let you load two the same. The name isn’t: nothing prevents there being two Brunos.

## The control count

Comparing totals isn’t enough. One that is lost and one that is repeated cancel out. You need three numbers:

| What is counted | How you get it |
| --- | --- |
| Loans with a member | rows of the INNER JOIN |
| Loans without a member | rows of the LEFT JOIN from loans with `WHERE s.numero IS NULL` |
| All the loans | rows of the `prestamos` table |

**If each loan has at most one member, the first two add up to the third.** In the first reading: 3 + 2 = 5. If the sum goes over, some loan came out repeated.

Do the count for the old notebook. All three numbers are in view on this page.

## What the count doesn’t say

- **It can’t be read backwards.** A rule “if A happens, B happens” does not say that, if B happened, A happened.
- **It doesn’t say whether the match is the right one.** If someone joins on the wrong column and each loan happens to find exactly one row, the count still balances. For that you have to look at what the condition means and check a few rows against the paper.
- **It doesn’t fix anything.** There is `SELECT DISTINCT`, which removes identical rows from the result. Using it to make the count work out is hiding the symptom: loan 31 would still not say which of the two Brunos it was made to.

## Takeaways

- A join builds pairs and keeps the ones that meet `ON`. A row of the result is a pair.
- INNER JOIN silently loses what found no match. LEFT JOIN keeps the first table whole, and only that one.
- A row repeats when the column used for the join isn’t unique on the other side.
- The ones that found a match plus the ones that didn’t have to give all of them. Do the count before you use the result.

> **Source:** what a primary key is and what it’s used for in a join, adapted from [Combining Data](https://swcarpentry.github.io/sql-novice-survey/07-join.html), by Software Carpentry, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary and a different case. `DISTINCT`, from §2.6 of [SELECT](https://www.sqlite.org/lang_select.html), SQLite documentation, public domain. The case, the tables and the control count are our own.
