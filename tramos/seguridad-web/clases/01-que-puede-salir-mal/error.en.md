---
original: 9832bceca5cf
---
# The report on the workshop

Fictional case. Someone asked an assistant for a report on the repair workshop. The text was written for this class. It is tidy and sounds confident. It talks about the application **as it came**, without your fix from part 6, and about a complete table of requirements: `rutas.py requisitos.txt` gives no warnings and one of the requirements says that only coordination can download the full list. **Three of the nine statements are wrong.**

For each statement, decide whether it is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a lab command and what you expect it to give. For the correct ones, write what supports them. You don’t have to run anything: writing the test is enough.

> **Report on the workshop**
>
> 1. `/salud` answers even if nobody has signed in, and its answer names no people or repairs.
> 2. A technician can read a repair that nobody has taken yet.
> 3. Nico doesn’t get the form to assign, and that is what stops Nico from assigning a repair.
> 4. The agent doesn’t open the database: it receives the repair the application looked up with the permission of whoever asked for the summary.
> 5. Ana cannot get to Beto’s email address: when Ana requests repair 2, the application answers 404.
> 6. That 404 doesn’t tell Ana whether repair 2 exists, because 99 gives the same.
> 7. Rejected requests are also kept in the log, with the route and the answer.
> 8. Since `rutas.py` says “Completo”, the application meets the requirements in the table.
> 9. The wait after five wrong passwords protects Ana’s account, and at the same time it lets someone else delay Ana’s signing in.

Whoever carries on with the workshop will decide what to fix from this report: whatever you don’t correct, they will take as true.
