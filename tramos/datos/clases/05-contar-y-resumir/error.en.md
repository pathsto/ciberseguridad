---
original: f809ffbb7e10
---
# Delfina’s notes

Fictional case. Delfina started producing summaries from the `visitas` and `repuestos` tables in the readings, and left these notes for the rest of the workshop. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a short query, with what you expect it to give. For the correct ones, write what supports them. Both tables are in `trabajo/taller.db`.

> **Notes for producing summaries**
>
> 1. In a summary of visits by tower, with no `WHERE` or `HAVING`, the counts have to add up to 8.
> 2. In that same summary, a workshop tower that had no visits comes out with a 0.
> 3. `GROUP BY relojero` puts the two visits with no name in one group, even though a different person may have gone to each.
> 4. To see the towers that added up to more than 100 minutes, in the query that groups by tower the condition goes in `HAVING` and not in `WHERE`, because it’s about the group.
> 5. `COUNT(relojero)` says how many different people made visits.
> 6. To keep visits of less than 40 minutes out of the sum, the condition goes in `WHERE`.
> 7. When you join `visitas` with `repuestos` using `JOIN`, the minutes of visit 1 are added three times and those of visit 2, never.
> 8. If a summary by tower also shows `relojero`, SQLite puts in a value from one of the visits, without warning.
> 9. If the join is made with `LEFT JOIN`, `SUM(DISTINCT minutos)`, with no `GROUP BY`, returns the total minutes worked on the eight visits.

Whoever receives these notes is going to put together the month’s report with them.
