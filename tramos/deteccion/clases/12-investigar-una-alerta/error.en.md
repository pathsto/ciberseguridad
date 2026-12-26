---
original: 072e3c8690e2
---
# The report on the two alerts

Fictional case. Someone prepared this report for Rocío with the logs from your practice: AL-31, AL-34 and the card for the four sources. It is tidy and sounds confident. **Three of the nine statements are wrong:** the logs contradict them, or what they cite isn’t enough for what they state.

For each statement, decide whether it holds. For each one you mark as wrong, write **the evidence that refutes it** (a row, a count or one of the library’s rules) and **the smallest test** that would settle it: what you would look at and what you expect to see. For the others, write what supports them.

> **What happened with AL-31 and AL-34**
>
> 1. In AL-31, permission `P-56` doesn’t rule out a new task on its own: it shows a permission for the catalogue, and doesn’t say whether there was another.
> 2. In AL-31, the request for the 340 files in `/socios/` was made by the agent’s program: it is in `agente.log:229`.
> 3. In AL-31 it wasn’t another person from another machine: `lecturas.log:300` came from `10.4.1.40`, and that line is enough.
> 4. In AL-34, the outside text didn’t cause the reads: it is the only one the agent read that day, and it came more than a quarter of an hour later.
> 5. In AL-34 the rule was wrong: the reading was allowed.
> 6. AL-31 is a real problem even though nobody knows who wrote the text, because a folder was read without a permission for it.
> 7. In AL-31, searching for permissions from 00:00 on the 19th already ruled out a new task: it gives zero rows, with every signal there.
> 8. The six missing signals from `ingresos` on `bibliobus` don’t change either of the two outcomes.
> 9. In AL-34, the row for the outside text doesn’t help choose between the four explanations, because it says the same about all of them.

Someone is going to use this report to decide which permission gets cut.
