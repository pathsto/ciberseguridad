---
original: 397b79b542cd
---
# How to read your result

Each number gives a different week, so the solution is the one `python3 semana.py respuesta en` shows. This helps you understand the difference.

| If this happened | What to look at |
| --- | --- |
| `fuentes` fails and you counted 168 signals | You counted rows. A repeated signal hides one that’s missing |
| `fuentes` says there are hours too many | You took a batch that arrived late as a gap, or counted `hasta` as if it were missing |
| `unir` gives extra rows | The dates are missing: `donaciones` changed hands midweek |
| `unir` loses events | `JOIN` instead of `LEFT JOIN`, or `hasta IS NULL` is missing |
| `cierres` rejects a permission | It matches on almost everything. Compare column by column: identity, machine, action, object, destination, time |
| `cierres` says the connection got away from you | You looked at the account and not at the address. Flows carry no account |
| `linea` disputes an order | Are they from different clocks? Is the distance less than or equal to the sum of the margins? |
| `preguntas` says the gap went unreported | You answered “no” from an empty search, without looking at the signals for those hours |

**If the problem was the agent’s**, there are no password failures. There’s a run of `/socios/` reads and a permission number that doesn’t apply, or none. That the permission exists isn’t enough: `P-10` is for `/fichas/`.

**The rule that fails** can be R1, R2 or R3. These are the ways of failing the program uses:

- it counts by clock hour instead of looking back: it stays silent when something crosses the hour;
- it looks at a shorter period than the card’s;
- it asks for more events than the card;
- it compares a piece of data that can be empty, and loses those rows;
- it doesn’t look at the dates in a list;
- it joins by a column that one of the sources never carries: it never raises an alert, and all its tests expect silence.

If your new test **passed** before the fix, it was showing something else. Go back to the event the rule kept silent about and copy what makes it different: the time, the quantity, the empty value or the date.

**What a success is worth.** Solving one week says you managed that one. If in two weeks done on different days you got to the note without help, with the gap reported and the rule fixed, you’re ready to take the stage’s assessment.
