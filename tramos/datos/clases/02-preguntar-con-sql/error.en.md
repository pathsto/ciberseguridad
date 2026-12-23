---
original: be37a529aca9
---
# Bruno’s notes

Fictional case. Bruno left these notes for whoever queries the funicular’s database when he’s away. They’re about the `equipos` table from the practice. They’re tidy and sound confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a row evaluated by hand or a query, with what you expect it to give. If you need a row that isn’t in the table, describe it; don’t load it. For the correct ones, write what supports them.

> **Notes for querying the devices**
>
> 1. `actualizado < '2026-01-01'` compares texts, and it works for dates all the same because they’re all written year, month and day, with two digits for the month and the day.
> 2. `NOT (lugar = 'taller' OR criticidad = 3)` asks for the same thing as `NOT lugar = 'taller' OR NOT criticidad = 3`.
> 3. `criticidad = 3 AND (lugar = 'base' OR lugar = 'media')` asks for the same thing as `criticidad = 3 AND lugar = 'base' OR criticidad = 3 AND lugar = 'media'`.
> 4. In this table, `NOT expuesto = 'si'` returns the same rows as `expuesto = 'no'`, because there are no other values in that column.
> 5. If a condition returns exactly the expected rows among the twelve devices, it’s the condition that was asked for and it can be saved to use again.
> 6. `NOT criticidad < 2` returns the same rows as `criticidad >= 2`.
> 7. `ORDER BY criticidad DESC LIMIT 4` returns today the four devices with criticality 3, although it doesn’t promise in what order they come out among themselves.
> 8. With `LIMIT 3` instead of 4, that same query still says which ones come out, because criticality already put them in order before the cut.
> 9. That `lugar = 'cima' AND criticidad = 3` returns no rows isn’t a sign of a mistake.

Whoever receives these notes is going to copy the queries exactly as they are.
