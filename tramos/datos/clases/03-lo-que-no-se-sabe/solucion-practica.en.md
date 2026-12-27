---
original: 5045f988eb38
---
# Reference solution

The output comes from the SQLite 3.51.0 console, with `.mode column` and `.nullvalue -null-`. In another version the alignment may change; the values are the same. Your queries may be written differently: what matters is which rows they bring, and why.

## 1. The source and the truth table

The ones that don’t hold up are **b** and **d**.

- **a)** It holds up: “the only records kept by a WHERE are those for which the test is true.”
- **b)** No. The page shows that query and says it produces no output: “produces no output, and neither does.” To bring the ones that have a date you use `IS NOT NULL`.
- **c)** It holds up: functions such as min, max or avg “ignore null values.”
- **d)** No: “null is not zero, False, or the empty string.”
- **e)** It holds up: “We still have to decide whether this is the right thing to do or not.”

| A | B | A `AND` B | A `OR` B |
| --- | --- | --- | --- |
| T | T | T | T |
| T | F | F | T |
| T | U | **U** | **T** |
| F | T | F | T |
| F | F | F | F |
| F | U | **F** | **U** |
| U | T | **U** | **T** |
| U | F | **F** | **U** |
| U | U | **U** | **U** |

`NOT` T is F, `NOT` F is T and `NOT` U is **U**.

The most common mistake is to put U in every row that has a U. A single false already decides an `AND`, and a single true already decides an `OR`: there the missing data doesn’t matter.

```text
sqlite> SELECT 1 AND NULL, 0 AND NULL, NULL AND NULL;
1 AND NULL  0 AND NULL  NULL AND NULL
----------  ----------  -------------
-null-      0           -null-
```

## 2. The three counts

```sql
SELECT id, aprobo FROM accesos WHERE aprobo = 'Vera';    -- vera.sql: 5 rows
SELECT id, aprobo FROM accesos WHERE aprobo <> 'Vera';   -- otra.sql: 6 rows
SELECT id, aprobo FROM accesos WHERE aprobo IS NULL;     -- no-se-sabe.sql: 4 rows
```

| Group | `id` | Rows |
| --- | --- | --- |
| Vera approved it | 1, 4, 6, 9, 12 | 5 |
| someone else approved it | 2, 5, 8, 11, 14, 15 | 6 |
| not known | 3, 7, 10, 13 | 4 |

5 + 6 + 4 = 15. `NOT (aprobo = 'Vera')` also works for the second group and brings the same 6. If you added `AND aprobo IS NOT NULL`, that is fine and changes nothing: those rows were already out.

Two versions that fail:

- `aprobo = NULL` for the third brings 0 rows. The sum gives 11 and warns you.
- `aprobo IS NOT 'Vera'` for the second brings 10. In SQLite, `IS NOT` compares treating NULL as one more value, so the 4 that aren’t known also go in. The sum gives 19: there are rows counted twice.

**The incubator.** They are 3, 7 and 14. For 3 and 7 it is not known who approved them; Nico approved 14.

```sql
SELECT id, lugar, aprobo
FROM accesos
WHERE lugar = 'incubadora' AND (aprobo <> 'Vera' OR aprobo IS NULL);
```

Without the parentheses five come out: 3, 7, 10, 13 and 14. `AND` is resolved first, and `OR aprobo IS NULL` is left loose and brings accesses to other places. Without `IS NULL` only 14 comes out, and precisely the two that nobody can back up are lost.

**What it proves and what it doesn’t.** That each row is in one group and only one. It doesn’t prove that what was written down is true: row 1 says “Vera” because someone wrote “Vera.”

## 3. The query that brings nobody

Ramiro and Delfina should come out: they are not in the `aprobo` column. Nobody comes out, and whoever only looks at the screen concludes that all five people approved something.

The inner query returns 15 values, and four are NULL. The condition, row by row (`no_figura` is “doesn’t appear”):

```text
sqlite> SELECT nombre, nombre NOT IN (SELECT aprobo FROM accesos) AS no_figura FROM equipo;
nombre   no_figura
-------  ---------
Vera     0
Nico     0
Olga     0
Ramiro   -null-
Delfina  -null-
```

- **Olga** is in the list. One of the “different from” is false, and a false decides the `AND`: it gives false.
- **Ramiro** is different from all the known names, but it is not known whether it is different from the four missing ones. True `AND` unknown gives unknown, and it doesn’t come out.

The correction takes the NULLs out of the list:

```sql
SELECT nombre
FROM equipo
WHERE nombre NOT IN (SELECT aprobo FROM accesos WHERE aprobo IS NOT NULL);
```

```text
nombre
-------
Ramiro
Delfina
```

`IS NOT NULL` goes **inside**, where the problem is. Outside, `nombre IS NOT NULL` changes nothing: `equipo` isn’t missing any name.

**What can be stated.** “Ramiro and Delfina don’t appear in any of the 11 rows where the approver was written down.” You can’t say “they never approved an access”: rows 3, 7, 10 and 13 may be anyone’s. The corrected query returns rows because **we changed its question**, not because we now know more.

7. It blocks row 2: Ancla met in the morning and in the afternoon. The one that meets the request is `UNIQUE (grupo, fecha, turno)`. It accepts Brújula on 10 July in the afternoon. It rejects another Brújula on 10 July in the morning, even if the type and the guest change.
8. It lets through `con invitado` with NULL, like row 3, because `NULL <> ''` gives NULL. It also lets through `abierto` with a name. The one that meets the request:

   ```sql
   CHECK (
     (tipo = 'abierto' AND invitado IS NULL)
     OR (tipo = 'con invitado' AND invitado IS NOT NULL AND invitado <> '')
   )
   ```

   It accepts “con invitado, Ana” and rejects “con invitado, NULL.”
9. You have to look at all the group’s rows in the month, and a `CHECK` looks at one. Besides, what is missing is a row: there is nothing to reject. A person takes care of it, or a program that runs a query at the end of the month.
10. Three rows:
    - **Rows 4 and 5** block the `UNIQUE`. They are the same except for the `id`: you have to find out whether one meeting was entered twice or one of them was in another slot. Whoever coordinates Brújula knows. If it is repeated, one is deleted, and you check whether another table used it.
    - **Row 3** blocks the `CHECK`. You ask who the guest was. If nobody came, the type was wrong. Writing “unknown” gets the row in and hides the doubt.

## 4. The keys of the workshop

In the whole table you can see something the counts don’t show:

```text
sqlite> SELECT * FROM llaves;
id  persona  lugar      autorizo
--  -------  ---------  --------
1   Aldo     barnizado  Iris
2   Berta    maderas    Tomás
3   Ciro     barnizado
4   Dora     maderas    Iris
5   Ema      entrada    -null-
6   Fabio    entrada    Julia
7   Aldo     maderas    Iris
8   Greta    barnizado  -null-
9   Berta    entrada    Iris
10  Greta    maderas    Tomás
11  Fabio    barnizado
12  Ciro     entrada    -null-
```

Rows 3 and 11 are blank **even though the console shows the NULLs as `-null-`**. They have an empty text, and `autorizo = ''` brings them.

| Point | Verdict |
| --- | --- |
| 1 | It holds up: they are 1, 4, 7 and 9. |
| 2 | No. The 5 are 2, 3, 6, 10 and 11. An empty text is different from “Iris,” so 3 and 11 went in, and they don’t say who authorized them. Someone else authorized **3**. |
| 3 | The query does bring the 3 NULLs, but the count falls short. It is not known who authorized **5**: 3, 5, 8, 11 and 12. |
| 4 | The sum is right and the conclusion isn’t. It shows that no row was left out or counted twice. It doesn’t show that they are in the right group. |
| 5 | No. The inner list has NULLs, so `NOT IN` can’t give true for anyone. Corrected, **Saúl** comes out. |
| 6 | No. That Iris authorizes often doesn’t say who authorized those. Besides, there are 5, not 3. |

```sql
SELECT id FROM llaves WHERE autorizo = 'Iris';                       -- 4 rows
SELECT id FROM llaves WHERE autorizo <> 'Iris' AND autorizo <> '';   -- 3 rows
SELECT id FROM llaves WHERE autorizo IS NULL OR autorizo = '';       -- 5 rows

SELECT nombre FROM responsables
WHERE nombre NOT IN (SELECT autorizo FROM llaves WHERE autorizo IS NOT NULL);   -- Saúl
```

4 + 3 + 5 = 12. The total is the same as before: **the control count sees lost and repeated rows, not misclassified ones**. To find those you have to look at which different values the column has.

About Saúl you can say that the name doesn’t appear on the 7 keys where the authorizer was written down. On the other 5 it is not known.

**What I would do with the 5.** Find who can vouch for each one and, in the meantime, leave them as doubtful in the report, with their number. If the workshop decides that no key goes without backing, someone authorizes them today, with today’s date. Filling them in with “Iris” turns a doubt into data that looks certain: nobody will be able to tell those rows from the ones Iris really authorized.

**What can’t be known with this database.** Who authorized those 5, whether what is written down is true, or whether the empty text comes from the form. The last one is a reasonable suspicion, from what the case tells, and it is checked by entering a test key.

If your verdict put rows 3 and 11 in a fourth group, “written down blank,” that is fine too: 4 + 3 + 3 + 2 = 12. What doesn’t hold up is counting them as “someone else.”
