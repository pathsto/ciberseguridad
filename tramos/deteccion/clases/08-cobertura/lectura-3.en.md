---
original: cf5e1cbcd95a
---
# A table that builds itself (9 min)

If the states are written by hand, the table says what was true on the day someone filled it in. If a query builds it, it changes when the data changes.

You need three pieces of SQL. We’ll look at them with a different question: **which of the library’s machines sent a complete `flujos` source, the one that records who talked to whom on the network?** The Amancay Mobile Library (Biblioteca Rodante Amancay) is this stage’s fictional organization, and its tables are the ones in the practice.

```sql
WITH horas_de_flujos AS (
    SELECT e.equipo, COUNT(DISTINCT substr(e.hora, 1, 13)) AS horas
    FROM eventos AS e, periodo AS p
    WHERE e.fuente = 'flujos' AND e.accion = 'señal'
      AND e.hora >= p.desde AND e.hora < p.hasta
    GROUP BY e.equipo
)
SELECT q.equipo,
    CASE
        WHEN NOT EXISTS (SELECT 1 FROM horas_de_flujos AS r WHERE r.equipo = q.equipo) THEN 'no llegó'
        WHEN EXISTS (SELECT 1 FROM horas_de_flujos AS r WHERE r.equipo = q.equipo AND r.horas < 24) THEN 'con huecos'
        ELSE 'completa'
    END AS flujos
FROM equipos AS q
ORDER BY q.rowid;
```

```text
equipo   | flujos
-------- | --------
catalogo | completa
archivos | completa
respaldo | completa
puesto-1 | completa
puesto-2 | completa
puesto-3 | completa
movil-1  | no llegó
movil-2  | no llegó
movil-3  | no llegó
(9 filas)
```

`completa` means complete, `con huecos` with gaps and `no llegó` that nothing arrived.

## The three pieces

**`WITH name AS (…)`** gives a result a name so you can use it afterwards as if it were a table. Here, `horas_de_flujos` has one row per machine.

Inside, `substr(e.hora, 1, 13)` keeps the first thirteen characters: `2026-12-09T14:00:00Z` gives `2026-12-09T14`, the hour without the minutes. `COUNT(DISTINCT …)` counts each one only once, so a repeated line adds nothing.

`periodo` is a table with a single row, with `desde` (from) and `hasta` (to). `desde` is included and `hasta` isn’t: hence `>=` and `<`. With both ends included, midnight of the following day slips in and a machine with a gap looks as if it had 24 hours.

**`EXISTS (…)`** asks whether the query inside returns any row. It doesn’t matter how many or which columns: that’s why people write `SELECT 1`. `NOT EXISTS` is the opposite. The query inside can use the row outside, as in `r.equipo = q.equipo`.

**`CASE`** tries each `WHEN` in order and keeps the first one that holds. If none holds, it uses `ELSE`. The order of the `WHEN`s is, then, part of the answer.

## Why not join directly

With `LEFT JOIN` you get one row for each pair that matches:

```sql
SELECT h.hipotesis, r.regla
FROM hipotesis AS h
LEFT JOIN reglas AS r ON r.hipotesis = h.hipotesis
ORDER BY h.hipotesis, r.regla;
```

There are ten hypotheses and eleven rows come out, because H06 has two rules. In a coverage table it would count twice. `EXISTS` answers “is there any?” and multiplies nothing. You can also join and then group; if you take that road, check that there are no extra rows.

## Where each row comes from

The query starts from `equipos` (machines), the list of what should be there. `movil-3` shows up as `no llegó` **because it’s on that list**. If the query started from `eventos`, it would be missing without a word. In the practice, the starting list is `alcance`.

Someone writes that list. A machine nobody wrote down doesn’t come out in red: it doesn’t come out.

## The test

In a copy, remove one machine’s logs. Its rows have to move to `sin dato` without touching the query. If nothing changes, the table is counting rules.

It’s a necessary test and not a sufficient one. A table can change properly and still accept a test from the previous version.

## Take away

- Having a rule isn’t seeing. You need the data, the rule and a test with an alert, on that machine.
- Coverage is stated with two counts: on how many machines and how many ways.
- Each gap has its cause, and the cause says what work helps.
- What isn’t closed is accepted in writing, with a reason and a date.

> **Source:** our own explanation, queries and data. The outputs are from this class’s lab.
