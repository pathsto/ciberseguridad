---
original: 4cdc35506a33
---
# The report for 18 November

Fictional case. Someone ran the rule and the grouping by clock hour on the `bordes` database from your practice, and prepared this report. It’s tidy and sounds sure. **Three of the nine statements are wrong:** the records contradict them.

For each one, decide whether it holds up. For the ones you mark as wrong, write **the evidence that refutes it** (an `id`, a column or the result of a query) and **the smallest test** that shows it: what you would run and what you expect to see. For the others, write what supports them.

> **Sign-ins on 18 November 2026, times in UTC**
>
> 1. Irene Paz’s sign-in at 12:00:00 raises an alert, and its first failure happened exactly 600 seconds before.
> 2. Tomás Luna’s at 12:24:10 is left doubtful because one of its five failure lines is repeated.
> 3. Tomás Luna’s at 17:14:00 raises an alert, even though one of its six failure lines has a value in `repite`.
> 4. At 15:10 the rule didn’t show Rocío Vera, and the signals confirmed that no records were missing.
> 5. `asistente-catalogo` had five failures and a successful sign-in in the same hour, and the rule gives no alert because of the order.
> 6. The four cases the rule gives, alerts and doubtful ones, are also among the six rows of the grouping by hour.
> 7. With a time limit of 1800 seconds one more case appears, Rocío Vera’s sign-in at 18:20:00, and none goes away.
> 8. The original line of Irene Paz’s failure at 22:00:04 notes a cause earlier than the start of the backup.
> 9. These records don’t say who typed the passwords in Rocío Vera’s attempts from 14:31 to 14:37.

With this report, someone is going to decide which sign-ins to investigate and whether the ten-minute limit is enough.
