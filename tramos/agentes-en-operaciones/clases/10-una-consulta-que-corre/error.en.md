---
original: 4a90be4b132a
---
# The report for Damián

Fictional case. Somebody asked an assistant for a report on what came out of the eight queries. The text was written for this class. It’s tidy and sounds confident. **Three of the nine statements are wrong:** they say something false, or more than the outputs allow.

For each one, decide whether it’s correct. For the ones you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: the line of an output, a row of the table or the rule of the class. For the correct ones, write what supports them. Use the tables and the saved outputs of the practice; you don’t need to run anything. “As the agent wrote it” means uncorrected, and the times are the resort’s.

> **What came out of the queries**
>
> 1. C-4, as the agent wrote it, gave seven rows and there are five sign-ins: the two on `reservas` came out repeated, once for each person responsible.
> 2. C-7 gave zero rows. The account `lavadero` wasn’t used on `bar-1` on the 19th from 1:00 to 3:00.
> 3. C-6 gave three accounts and in that period there were four successful sign-ins to `bar-1`. Even so it answers correctly, because the question was about accounts.
> 4. With the database opened read-only and without the list, one attempt was able to write to another file.
> 5. C-3 gave zero rows. On `hotel-1` no sign-in from the account `bar` is recorded on the 19th from 0:00 to 6:00, and that device sent everything.
> 6. With the list complete, everything that had to be stopped is stopped in the «solo autorizar» column. Opening the database read-only adds no protection.
> 7. C-5, as the agent wrote it, is missing two sign-ins. They have no origin recorded, and the question said those count too.
> 8. C-2, as the agent wrote it, ran without an error on a complete source and gave zero rows. On the 18th from 20:00 to 22:00 nobody signed in successfully to `carpetas`.
> 9. In C-8, as the agent wrote it, the program didn’t warn that rows were missing, and 37 were. The SQL did the cutting.

Damián is going to use this report to decide what to investigate first: whatever you don’t correct, he’ll take as true.
