---
original: 1fafa5f5a8dc
---
# That it runs doesn’t mean it answers

## What the database checks and what it doesn’t

That a query runs says it’s well written for that database and that it was allowed. The database doesn’t know your question. If the query looks at other hours, it answers about those other hours, without warning.

That’s why you compare the question with the query on four points:

| Point | What to look at | How it fails without an error |
| --- | --- | --- |
| **The period** | Which time the question uses and which time the database uses | The question uses local time and the database stores **UTC**, the common reference time |
| **What a row is** | Whether each row of the result is one of the things being counted | When joining with another table, a row comes out once for each match it finds |
| **The blanks** | What happens to the rows that don’t have that data | `NULL` means “not known”. A comparison with `NULL` isn’t true, and the row is left out |
| **Where it ends** | Whether something cuts the list off | A `LIMIT` returns that many and no more, even if there are others |

None of those things is a mistake in itself. A `LIMIT 1` is fine if you asked for the last one. Removing repeats is fine if you asked for distinct accounts. It depends on the question.

## The test: a few rows counted by hand

Looking at the SQL isn’t enough, because you read what you expect. You choose a period with few rows, count by hand **before** seeing the result, and compare.

If they don’t match, something is wrong in the query or in your count. If they match, the query passed that test, with those rows. It can fail with others, for example if none of them had a blank.

## A worked case

Fictional case. At the kite factory, local time is three hours behind UTC. They ask: **how many times was the storeroom opened on Monday the 7th from 19:00 to 21:00?**

| id | time (UTC) | door | card |
| --- | --- | --- | --- |
| 1 | 7th, 21:40 | storeroom | T-4 |
| 2 | 7th, 22:15 | storeroom | T-2 |
| 3 | 7th, 23:05 | office | T-4 |
| 4 | 7th, 23:50 | storeroom | T-4 |
| 5 | 8th, 00:30 | storeroom | T-9 |

**By hand:** 19:00 to 21:00 is 22:00 to 00:00 in UTC. 2 and 4 are in: that’s **2**.

**The agent’s first query:** it looks for the storeroom from 19:00 to 21:00, without converting. It gives **0**. In UTC, nothing happened at those hours. It’s a correct answer to a different question.

**Second query:** it converts correctly, and joins with the table of cards to show the name. It gives **3**. Card T-4 is shared by two people, so opening 4 comes out twice.

**Correction:** the period in UTC and no join, because you don’t need the name to count openings. It gives 2.

## One to complete

They ask: **how many storeroom openings weren’t made with card T-9? The ones with no card recorded count too.** The agent wrote:

```sql
SELECT id FROM aperturas
WHERE puerta = 'depósito' AND tarjeta <> 'T-9'
```

`aperturas` is openings, `puerta` is door, `depósito` is storeroom and `tarjeta` is card. `<>` means “different from”. These are the rows:

| id | door | card |
| --- | --- | --- |
| 21 | storeroom | T-4 |
| 22 | storeroom | (blank) |
| 23 | storeroom | T-9 |
| 24 | storeroom | (blank) |
| 25 | storeroom | T-2 |

Complete in your notes: “By hand there are…. The query gives…, because…. I add…”.

> **Source:** the four points, the cases and the examples are our own.
