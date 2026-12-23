---
original: 70e8d5266ae2
---
# Writing the join and counting (9 min)

To compare with your table:

- **red, 20:00:00.** Nobody. The lease ended at exactly that time, and `hasta` isn’t included. No identity.
- **ingresos, 16:30:00.** `caja (compartida)`. Doubtful.
- **agente, 16:00:00.** `ayudante` acted; at whose request stays empty, because `P-4` has just ended. It belongs to the “one identity” group: you know who acted.

## From the rules to SQL

The table `eventos` has one row per log line. We want one row per event, with its identity next to it. Since the events with no identity have to show too, the join is a `LEFT JOIN`: it keeps every row on the left, and puts `NULL` where it found no match.

```sql
SELECT e.id, a.identidad AS quien
FROM eventos AS e
LEFT JOIN identidades AS a
    ON a.fuente = e.fuente
    AND a.nombre = COALESCE(e.actor, e.origen)
    AND a.desde <= e.hora
    AND (a.hasta IS NULL OR e.hora < a.hasta)
```

`quien` means who. Each condition is a rule from the first reading:

- **The source and the name** go together. Without the source, two accounts with the same name in different systems get mixed up.
- **`COALESCE(e.actor, e.origen)`** gives the first of the two that isn’t `NULL`: the account that acted and, if the line doesn’t bring one, the address the action came from (`origen`). Network logs usually bring only the address.
- **`a.desde <= e.hora`** lets the first instant in. **`e.hora < a.hasta`** leaves the last one out.
- **`a.hasta IS NULL OR`** keeps what is in force. Comparing a time with `NULL` gives neither true nor false, so without this part you would lose precisely the accounts in use today.

`BETWEEN` looks shorter and fails in two places: it includes both ends and it doesn’t know what to do with an empty `hasta`.

The times are compared as text. It works because they are all in UTC and written the same way, with year, month, day, hour, minute, second and a `Z` at the end. With two forms mixed together, it would give wrong results without warning.

To know at whose request something was done, you join the same table again under another short name, for example `p`, and with `e.en_nombre_de` as the name.

## Which rows go in

- **Not the signals.** In this data, each source on each machine sends a signal every hour to say it’s still working. It’s in `eventos` with `accion` (action) equal to `señal` (signal). It isn’t anyone’s act: you leave it out of the join and also out of the total.
- **The repeated lines, yes.** If a line is the same as an earlier one from the same source, the column `repite` (repeats) holds the id of the first. Each one is joined and counted like any other row. Mind you, two identical lines don’t prove that something happened twice.

## The control count

When you finish, you count:

**one identity + no identity + doubtful = all the events**

And you compare the number of rows with the number of distinct events:

| What you see | What may have happened |
| --- | --- |
| More rows than distinct events | An event found two matches: some periods overlap, or the condition on the source is missing |
| Fewer distinct events than the total | Some were lost: for example, with an `INNER JOIN` or with a condition on the dates in `WHERE` |
| Everything agrees | Each event came out once and is in a single group |

The last row says less than it seems. The count looks at **how many**, not **who**. If someone wrote down the time of a change of owner wrong, the events from that stretch go to the wrong person and the total still adds up. Nor does it warn you if two periods overlap and there was no event right there. For the first, you have to go back to the papers. For the second, you compare the identity table with itself; in the practice you’ll have the query.

## To decide without help

Fictional case. A rowing club joins 340 events. It reports: “310 with one identity, 22 with no identity and 8 doubtful. That’s 340, and none comes out twice. The 310 attributions are correct.” In the table, the closing of one account says `2026-05-04T18:00:00`, with no time zone.

Write which part of the report holds up, which part doesn’t and what you would look at first. The answer is at the start of the practice’s solution: compare it when you open that.

## To take away

- A name identifies someone in one source and between two dates. `desde` is included, `hasta` isn’t, and an empty `hasta` is in force.
- What can’t be joined is left unjoined, and you say why. A shared account is a single identity and its events are doubtful.
- For an agent you keep two names: who acted and at whose request.
- The control count finds lost and repeated events. It doesn’t find a date written down wrong.

> **Source:** that a `LEFT JOIN` adds a row with `NULL` when there is no match, from [SELECT](https://www.sqlite.org/lang_select.html), §2.1; that `BETWEEN` includes both ends, from [SQL Language Expressions](https://www.sqlite.org/lang_expr.html), §6. Both pages are by the SQLite Project, in the public domain. Changes: summary in Spanish, translated here. The query, the workshop and the club are our own.
