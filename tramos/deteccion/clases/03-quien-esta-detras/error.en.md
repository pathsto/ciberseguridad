---
original: 204336c47c84
---
# The report on the three days

Fictional case. Someone prepared this report with the table and the join from your practice, already corrected. It’s tidy and sounds confident. **Three of the nine statements are wrong:** the data contradicts them or isn’t enough to support them.

For each statement, decide whether it holds up. For each one you mark as wrong, write **the evidence that refutes it** (a row, an event or an output) and **the smallest test** that shows it: what you would query or which paper you would look at, and what you expect to see. For the others, write what supports them.

> **Who did what at Amancay, from 1 to 3 December**
>
> 1. The name `fichas` led to three different identities: to two people in the sign-ins, one after the other, and to the agent in the database.
> 2. `ingresos.log:48` and `ingresos.log:209` were done by the same person, because the join gives them the same identity.
> 3. `ingresos.log:119` is joined with Tomás Luna, even though it happened in the same second in which Rocío Vera’s period ended.
> 4. `flujos.csv:24` isn’t joined with any machine: at that time, according to the leases, nobody had the address `10.6.1.20`.
> 5. `ingresos.log:168` and `ingresos.log:169` are joined with the backup service, and they aren’t enough to say it signed in twice.
> 6. The 15 identities are correct, because the control count adds up: 15 plus 3 plus 2 are the 20 events.
> 7. `agente.jsonl:66` is an action by the agent, and you can’t put at whose request because `P-22` had already ended.
> 8. `base.csv:64` is joined with Rocío Vera: the database account `rocio` never belonged to anyone else.
> 9. The join neither lost nor repeated events: it gave 20 rows, with 20 distinct ids, and there are 20 in `eventos` not counting the signals.

With this report someone is going to decide whom to ask for explanations.
