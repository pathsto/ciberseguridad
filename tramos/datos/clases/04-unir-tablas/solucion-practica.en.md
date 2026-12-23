---
original: e9e751445e56
---
# A reference solution

The outputs are from the SQLite 3.51.0 shell, with the lab files. If your rows come out in another order, there is nothing to correct. From version 3.53 on, the shell aligns numbers to the right.

## 1. Follow “Combining Data”

1. 3 places × 8 visits = 24 pairs.
2. Eight: three for DR-1, four for DR-3 and one for MSK-4. The page’s second query shows it.
3. Because the `NULL` is in the date, and the condition compares the name of the place. A `NULL` leaves a row out only if it’s in what is being compared.
4. Nothing was lost. There were eight visits and each one comes out once; all three places appear. Seeing “eight and eight” isn’t enough: you have to check that the `id`s are different.
5. With LEFT JOIN. The page says so in passing: the differences show up in outer joins, and LEFT JOIN is one.

## 2 and 3. The arrows and the queries

There are six arrows: 101, 103 and 108 to Lucía (21); 102 to Martín (22); 105 to Martín (24); 107 to Olga (23).

Three loans are left with no arrow: 104 and 109 because they have `NULL`, and 106 because 29 isn’t in `socios`. And two members: Tobías (25) and Renata (26).

| Query | Rows | Where they come from |
| --- | --- | --- |
| Every pair | 54 | 9 × 6 |
| INNER JOIN | 6 | six arrows |
| LEFT JOIN from loans | 9 | 6 + 3 loans with no arrow |
| LEFT JOIN from members | 8 | 6 + 2 members with no arrow |
| Only loans without a member | 3 | 104, 106 and 109 |
| Only members without loans | 2 | 25 and 26 |

In the LEFT JOIN from loans you don’t see Tobías or Renata. In the one that starts from members you don’t see loans 104, 106 and 109. Neither of them shows everything.

One way to write them, in the order of the files:

```sql
SELECT p.id, p.equipo, s.nombre
FROM prestamos AS p
JOIN socios AS s ON p.socio = s.numero;

SELECT p.id, p.equipo, s.nombre
FROM prestamos AS p
LEFT JOIN socios AS s ON p.socio = s.numero;

SELECT s.numero, s.nombre, p.equipo
FROM socios AS s
LEFT JOIN prestamos AS p ON p.socio = s.numero;

SELECT p.id, p.equipo, p.socio
FROM prestamos AS p
LEFT JOIN socios AS s ON p.socio = s.numero
WHERE s.numero IS NULL;

SELECT s.numero, s.nombre
FROM socios AS s
LEFT JOIN prestamos AS p ON p.socio = s.numero
WHERE p.id IS NULL;
```

Others are valid too. In the last one you can ask for `p.socio IS NULL` instead of `p.id IS NULL`: if there was a match, neither of them is empty. The fourth shows why it’s worth asking for the `socio` column as well:

```text
┌─────┬───────────────┬───────┐
│ id  │    equipo     │ socio │
├─────┼───────────────┼───────┤
│ 104 │ Reflector 200 │ NULL  │
│ 106 │ Montura       │ 29    │
│ 109 │ Trípode       │ NULL  │
└─────┴───────────────┴───────┘
```

In 104 and 109 the value is missing. In 106 there is a value that belongs to nobody on the list: it may be a typing mistake or someone who is no longer listed. The query doesn’t say which.

The three differences:

- **INNER (6) and LEFT from loans (9):** the three loans without a member.
- **INNER (6) and LEFT from members (8):** the two members without loans.
- **The two LEFTs (9 and 8):** they share the six pairs and differ in which list they keep whole.

**With `s.barrio IS NULL`** four rows come out. The extra one is 107: Olga exists and has the loan, but the neighbourhood is empty in the table. The join didn’t put that `NULL` there.

## 4. Joining on the wrong column

Loans 102 and 105 say “Martín” and there are two Martíns, so each has two arrows:

```text
┌─────┬───────────────┬─────────┬────────┬────────┐
│ id  │    equipo     │ anotado │ numero │ nombre │
├─────┼───────────────┼─────────┼────────┼────────┤
│ 101 │ Reflector 130 │ Lucía   │ 21     │ Lucía  │
│ 102 │ Refractor 80  │ Martín  │ 22     │ Martín │
│ 102 │ Refractor 80  │ Martín  │ 24     │ Martín │
│ 103 │ Binoculares   │ Lucía   │ 21     │ Lucía  │
│ 105 │ Refractor 102 │ Martín  │ 22     │ Martín │
│ 105 │ Refractor 102 │ Martín  │ 24     │ Martín │
│ 107 │ Cámara        │ Olga    │ 23     │ Olga   │
│ 108 │ Ocular 25 mm  │ Lucía   │ 21     │ Lucía  │
│ 109 │ Trípode       │ Renata  │ 26     │ Renata │
└─────┴───────────────┴─────────┴────────┴────────┘
```

Nine rows for nine loans, but 104 (Iván) and 106 (Saúl) are missing, and there are two extra pairs for Martín. Two missing and two extra cancel out. The ones that found nobody:

```sql
SELECT p.id, p.equipo, p.anotado
FROM prestamos AS p
LEFT JOIN socios AS s ON p.anotado = s.nombre
WHERE s.numero IS NULL;
```

| Join | With member | Without member | Sum | Loans | Does it balance? |
| --- | --- | --- | --- | --- | --- |
| By number | 6 | 3 | 9 | 9 | Yes |
| By name | 9 | 2 | 11 | 9 | No, 2 too many |

**With `DISTINCT`** 7 rows are left, because the two rows for each of Martín’s loans are identical if you don’t ask for the number. Now 7 + 2 = 9 and the count balances. It isn’t fixed: the result says “102, Martín” and there’s no way to know which of the two. The join by number does say: it’s 22. The control count found the problem and `DISTINCT` covered it up.

**Loan 109.** The name is a clue, not proof: there may be another Renata who isn’t a member. I would ask Renata or whoever lent the tripod, and only with that answer would I enter number 26.

## 5. The access report

**The rows of the query:** 1 with Pilar; 2 with Elena and 2 with Gustavo; 4 with Darío; 5 with Pilar; 7 with Elena and 7 with Gustavo. Seven.

**Point by point.**

1. **Not supported.** The seven rows are from five accesses. Accesses 3 and 6 are missing, and 2 and 7 are repeated. It’s the same tie as in part 4.
2. **The query can’t show that.** An INNER JOIN removes precisely the accesses whose account isn’t listed. “No row was left without a person” always happens, whether or not there are unknown accounts. There are two: `soporte` at 09:40 and `prueba` at 22:47.
3. **It can’t be claimed.** There was **one** access at 23:10, with the `mesa` account, which is listed under two people. It could have been one, the other or somebody else who had the password.
4. **The first half is true for that day and the rest doesn’t follow.** `archivo` has no accesses in this table, which covers a single day. Besides, the result of the INNER JOIN shows no account without accesses, so you couldn’t see there which ones they were.

**The control count:** 7 with someone responsible + 2 without = 9, and there are 7 accesses. It goes over by two, the two `mesa` accesses.

This is where it differs from part 4. There the condition was bad and there was a better one, the number. Here the condition is the right one, and what fails is the assumption: this account has two people responsible. No other column says who it was. The repetition isn’t a defect of the query: it shows a shared account.

**The missing queries:**

```sql
SELECT a.id, a.hora, a.cuenta, r.persona
FROM accesos AS a
LEFT JOIN responsables AS r ON a.cuenta = r.cuenta;

SELECT a.id, a.hora, a.cuenta
FROM accesos AS a
LEFT JOIN responsables AS r ON a.cuenta = r.cuenta
WHERE r.cuenta IS NULL;

SELECT r.cuenta, r.persona
FROM responsables AS r
LEFT JOIN accesos AS a ON a.cuenta = r.cuenta
WHERE a.id IS NULL;
```

The first gives 9 rows; the second, 2 (accesses 3 and 6); the third, 1 (`archivo`, Noemí).

**What to find out elsewhere.** Whose `soporte` and `prueba` are, and whether anyone authorized them. I would start with access 6: an account with nobody responsible, at 22:47, on the panel of some furnaces. Starting with 3 can also be defended; what matters is giving the reason. An account not being on the list doesn’t prove an attack: the list may be out of date. I would also ask who used `mesa` at 23:10, and whether `archivo` is used on other days before touching it.

> **Source:** the data for part 1, from [Combining Data](https://swcarpentry.github.io/sql-novice-survey/07-join.html), by Software Carpentry, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: our own answers. The rest is our own.
