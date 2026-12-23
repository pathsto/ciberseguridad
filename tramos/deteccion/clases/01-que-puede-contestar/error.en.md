---
original: fe9520195474
---
# The state of the logs

Fictional case. Someone wrote this report on Monday, November 16, with the same database as your practice. It’s tidy and sounds confident. **Three of the nine statements are wrong:** the evidence contradicts them or isn’t enough to support them.

For each statement, decide whether it holds. For each one you mark as wrong, write **the evidence that refutes it**, with its count, and **the minimal test** that shows it: which query you’d run and what you expect to see. For the others, write what supports them.

> **The logs of the Biblioteca Rodante Amancay, week of the 9th to the 15th**
>
> 1. On Wednesday 11, between 02:00 and 07:00, `archivos` recorded no sign-ins.
> 2. On Thursday 12, at the same time of day, nobody signed in either: the count gives zero again.
> 3. `bibliobus` doesn’t appear in the count by machine, although it’s on the list of those that should be sending.
> 4. `router` has 169 signals in a week of 168 hours because Friday’s 15:00 batch arrived twice.
> 5. On Friday 7 connections went out to `198.51.100.7:443`, not counting the 2 lines that repeat another.
> 6. The clock on `puesto-2` ran slow on Friday afternoon: those lines arrived more than 16 hours later.
> 7. `puesto-2` has its 168 signals today, so it doesn’t have a gap like the one `archivos` had.
> 8. Between Monday 9 and Thursday 12, the record `libros/1482` changed twice.
> 9. On Tuesday, `asistente-catalogo` read `socios.csv` twice. If a person read it, these sources don’t show it.

With this report someone is going to decide which logs to fix and which questions to consider closed.
