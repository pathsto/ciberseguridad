---
original: f88b7a17e3e8
---

# To compare · Use queries to answer what happened in a fictional organization

**Open it once your work is finished.** Part 1 has results. The solution appears from part 3 on.

It is for validating your work without an agent. Also for checking what one answered you.

## 1. Your queries with the data you got

The order of the rows and the names of the columns do not matter.

| Query | What it has to give |
| --- | --- |
| 1 | 14 rows, one per use. With no person: 4, 9 and 12 |
| 2, authorized that day | 1, 3, 5, 7, 8, 10, 13 and 14, only once each |
| 2, not authorized that day | 2, 6 and 11 |
| 2, not known | 4, 9 and 12 |
| 4 | 2027-09-08, láser, 130 · 2027-09-09, torno, 120 |

Query 3:

| legajo | nombre | uses | minutes | without minutes |
| --- | --- | --- | --- | --- |
| 1 | Ema | 5 | 145 | 1 |
| 2 | Fabio | 2 | 60 | 0 |
| 3 | Inés | 2 | 110 | 0 |
| 4 | Inés | 2 | 85 | 0 |
| 5 | Tadeo | 0 | empty or 0 | 0 |
| 6 | Zulma | 0 | empty or 0 | 0 |

**If it does not match,** look for your result in this list before you go on:

| What you got | What is happening |
| --- | --- |
| 11 rows in 1 | A join throws away the uses with no known person |
| 1, 7 and 13 twice | Ema has two authorizations for the `torno` and the use finds both |
| 2 among the authorized | The date is not being compared: Ema was authorized on the `sierra` the next day |
| 8 among those not authorized | The authorization is valid from that same day: it is “less than or equal to” |
| 4, 9 and 12 among those not authorized | Not knowing who it was is not the same as not being authorized |
| Only one Inés, with 4 uses and 195 minutes | It was grouped by name and not by `legajo` |
| Four people in 3 | Those who used nothing were lost |
| Tadeo or Zulma with 1 use | `COUNT(*)` counts the row that the `LEFT JOIN` adds |
| Only the `torno` in 4 | Use 9 was lost, with a tag that is not on the list |
| The `sierra` on 2027-09-06 in 4 | It added up to exactly 100, and more than 100 was asked for |

## 2. Your queries with another week

Load [`otros-datos.sql`](otros-datos.sql) into a new database and run the same queries, without changing anything in them:

```sh
sqlite3 otra.db < otros-datos.sql
sqlite3 -box -nullvalue NULL otra.db
```

| Query | What it has to give |
| --- | --- |
| 1 | 8 rows. With no person: 25 and 26 |
| 2, authorized that day | 21, 22, 24 and 28 |
| 2, not authorized that day | 23 and 27 |
| 2, not known | 25 and 26 |
| 3 | 1, Olga: 2 uses, 120 minutes, 0 without minutes · 3, Olga: 4 uses, 130 minutes, 2 without minutes · Rita and Saúl: 0 uses |
| 4 | 2027-10-04, fresa (milling machine), 120 · 2027-10-05, horno (kiln), 101 |
| 6 | Rita and Saúl |

Uses 21 and 22 are by the same person, on the same day, with the same machine and the same minutes. They are two uses. If you got 60 instead of 120, `SUM(DISTINCT …)` took one away. If your query 4 uses `LIMIT`, review it even if it matches: both sets give two rows by chance, and another week can have a different number.

**Objective 1 is “achieved”** if queries 1 and 2 match with both sets. **Objective 2,** if 3 and 4 match.

## 3. The checks and Fabio’s conclusion

**The checks.** Yours can be different. They have to be compared with `usos`, which has 14 rows, 495 recorded minutes and 2 uses without minutes.

| Query | A row is | A count that works |
| --- | --- | --- |
| 1 | a use | 14 rows and 14 different `id` values |
| 2 | a use | 8 + 3 + 3 = 14 |
| 3 | a person | 5 + 2 + 2 + 2 + 0 + 0 = 11 uses, plus 3 with no known person, 14. In minutes, 400 + 95 = 495 |
| 4 | a machine on a day | Without the `HAVING`, the minutes of all the groups add up to 495 |

That the count matches does not prove that each use is in its group: moving one from one group to another gives the same total.

**Why nothing came out.** The list inside is 1, 2, 3, 4, 1, `NULL` and 5. For Ema, `NOT IN` gives false. For Zulma it asks “is 6 different from all of them, including one whose value is not known?”, and the answer is unknown. `WHERE` only lets through what is true, so with a `NULL` in the list nobody comes out, with or without a key tag.

**What can be claimed.** Zulma comes out: there is no key tag **recorded** in that name. It cannot be claimed that Zulma does not have one. L6 was used and nobody wrote down who it was given to, and L9 is not even on the list. Nor can it be claimed that either of them is Zulma’s.

**Objective 3 is “achieved”** if your checks are compared with the source data and match, if you explained what the `NULL` causes, if your query returns Zulma with the first data and Rita and Saúl with the other, and if you said at least one thing that cannot be claimed.

## 4. A solution

```sql
-- 1. Each use with its person
SELECT u.id, u.maquina, p.legajo, p.nombre
FROM usos AS u
LEFT JOIN llaveros AS l ON l.numero = u.llavero
LEFT JOIN personas AS p ON p.legajo = l.legajo;

-- 2a. Authorized that day
SELECT DISTINCT u.id
FROM usos AS u
JOIN llaveros AS l ON l.numero = u.llavero
JOIN habilitaciones AS h
  ON h.legajo = l.legajo AND h.maquina = u.maquina AND h.desde <= u.dia;

-- 2b. It is known who it was and they were not authorized
SELECT u.id
FROM usos AS u
JOIN llaveros AS l ON l.numero = u.llavero
LEFT JOIN habilitaciones AS h
  ON h.legajo = l.legajo AND h.maquina = u.maquina AND h.desde <= u.dia
WHERE l.legajo IS NOT NULL AND h.legajo IS NULL;

-- 2c. Not known
SELECT u.id
FROM usos AS u
LEFT JOIN llaveros AS l ON l.numero = u.llavero
WHERE l.legajo IS NULL;

-- 3. One line per person
SELECT p.legajo, p.nombre, COUNT(u.id) AS usos, SUM(u.minutos) AS minutos,
       COUNT(u.id) - COUNT(u.minutos) AS sin_minutos
FROM personas AS p
LEFT JOIN llaveros AS l ON l.legajo = p.legajo
LEFT JOIN usos AS u ON u.llavero = l.numero
GROUP BY p.legajo, p.nombre;

-- 4. More than 100 minutes in a day
SELECT dia, maquina, SUM(minutos) AS minutos
FROM usos
GROUP BY dia, maquina
HAVING SUM(minutos) > 100;

-- 6. Who has no key tag recorded
SELECT p.legajo, p.nombre
FROM personas AS p
LEFT JOIN llaveros AS l ON l.legajo = p.legajo
WHERE l.numero IS NULL;
```

- In 2a, `DISTINCT` does not hide a mistake: a row is a pair of a use and an authorization, and the question is about the use.
- In 2b, the date goes in `ON`. If it went in `WHERE`, the use that found no authorization would disappear instead of being left with `NULL`.
- In 3 the minutes are not multiplied because each use has only one tag and each tag, at most one person. Authorizations do not come into that query.
- In 6, Fabio’s query with `WHERE legajo IS NOT NULL` inside the parentheses is also valid.

If yours is different and passes parts 1 and 2, it is valid.

## 5. What comes next

- **All three objectives “achieved”:** the challenge is complete. Keep your queries.
- **Any “not yet”:** fix it and repeat the part it belongs to. If you needed to copy the solution, close it and write it again another day, without looking.
- **If an agent told you something else,** look for the use it names in the tables of the assignment and run your query with the data it gave you. What the tables show is what counts.

> **Source:** the case, the data and the queries are our own.
