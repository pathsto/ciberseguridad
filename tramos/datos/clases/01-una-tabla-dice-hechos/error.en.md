---
original: 844ab136436b
---
# The notes on the harvests

Fictional case. An apiary writes down how much honey it takes from each hive. It’s going to move the notebook into a single table, `cosechas` (harvests), which will hold every season. The columns are `nro` (number), `colmena` (hive), `fecha` (date), `persona` (person) and `kilos`. The database already has this part:

```sql
CREATE TABLE cosechas (
  nro      INTEGER NOT NULL,
  colmena  TEXT NOT NULL,
  fecha    TEXT NOT NULL,
  persona  TEXT NOT NULL,
  kilos    INTEGER NOT NULL
) STRICT;
```

| row | nro | colmena | fecha | persona | kilos |
| --- | --- | --- | --- | --- | --- |
| A | 1 | C3 | 2026-01-10 | Rosa | 12 |
| B | 2 | C5 | 2026-01-10 | Rosa | 9 |
| C | 3 | C3 | 2026-01-24 | Julio | 12 |
| D | 4 | C7 | 2026-01-24 | Rosa | 7 |
| E | 5 | C5 | 2026-02-07 | Julio | 11 |
| F | 6 | C7 | 2026-02-07 | Julio | 9 |

The apiary’s rules:

> - Each hive is harvested at most once a day.
> - The same person can harvest several hives on the same day.
> - `nro` is the line number. Each season starts a new notebook, again from 1.

Someone hands you these notes to review before choosing the key. They’re tidy and sound confident. **Three of the nine are wrong.**

For each note, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** (which rows or which rule) and **the smallest test** that shows it: one or two rows to load and what the database would do. For the correct ones, write what supports them.

> **Notes**
>
> 1. Row C states that Julio took 12 kilos from hive C3 on January 24, and it doesn’t say how much the hive weighed.
> 2. `colmena` is ruled out as a key: rows A and C are enough, even though the harvests are from different days and people.
> 3. (colmena, fecha, kilos) protects more than (colmena, fecha): it rejects everything the short one rejects, and then some.
> 4. (persona, fecha) doesn’t work as a key: rows A and B rule it out, and the rules permit that case.
> 5. (colmena, fecha) can be the key: it isn’t repeated in these rows and the first rule supports it for the ones to come.
> 6. With `colmena` as the key, three rows get in. The other three were entered wrong: the database doesn’t reject good data.
> 7. As it stands, the table wouldn’t accept “doce” (twelve) in `kilos`, but it would accept 900, even though no hive yields that much.
> 8. `nro` is the best key: it isn’t repeated in any row, it’s short and the notebook already has it.
> 9. (fecha, kilos) isn’t repeated in these rows either, but no rule of the apiary supports it as a key.

The key that’s chosen will stay for every season.
