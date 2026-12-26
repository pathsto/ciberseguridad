---
original: a8b1010cb1c4
---
# Thursday’s report

Fictional case. Someone wrote this report on week number 15, with the same logs you used. It’s tidy and sounds sure. **Three of the nine statements don’t hold up:** the week’s data contradicts them, or isn’t enough to state them. You don’t need to say which of the two it is.

For each one you mark, write **the evidence** (an event, a row or what’s missing) and **the smallest test** that shows it: which query you’d run and what you expect to see. For the others, write what supports them.

> **Week of 23 to 29 August 2027**
>
> 1. The `flujos` from `puesto-1` are missing five hours on Thursday, even though that source has 168 signal rows, like the others.
> 2. The `flujos` from `agentes` are missing Thursday morning: those logs arrived after 16.
> 3. Of the 362 events that aren’t signals, one is left without an identity, and it has to stay in the table.
> 4. `P-48` names Tomás, the members list, `encuestas.example` and the time of the case, and it doesn’t cover the export `base.csv:113`.
> 5. The export `base.csv:113` was done by Tomás: the account `tluna` belongs to Tomás and isn’t shared.
> 6. `ingresos.log:627` is recorded nine seconds after `flujos.csv:493`, and you can’t be sure which of the two happened first.
> 7. The connection `flujos.csv:493` carried 3,411,750 bytes, and that doesn’t show that the members list travelled in it.
> 8. R3 raised no alert for `flujos.csv:493` because network logs from `puesto-1` were missing that day.
> 9. With R3 fixed, the week has just one more alert than before.

With this report someone is going to decide who to talk to first.
