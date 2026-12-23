---
original: 7df9cfed6ac5
---
# The guide for adding another agent

Fictional case. The nursery is going to add `agente-pedidos`, which puts together seed orders on behalf of Teo, who does the watering. It will use a gate like the one you completed, with the six steps done. Someone asked an assistant for a guide. The guide was written for this class. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a command from the lab and what you expect it to give. For the correct ones, write what supports them. You don’t need to run anything: writing the test is enough.

> **Guide for `agente-pedidos`**
>
> 1. In the permission, `sub` names Teo and `act` names `agente-pedidos`; the gate compares the one in `act` with the caller.
> 2. A withdrawn permission stops working at that moment: once it’s withdrawn, its signature no longer passes.
> 3. A request the gate rejects for lack of permission also goes in the log.
> 4. As the agent acts on Teo’s behalf, it can read everything Teo can read.
> 5. A permission with the audience `valvulas` doesn’t work for `planillas`, even if the same issuer signed it.
> 6. The `turnos` service works on its own behalf, and that’s why its permission has no `act`.
> 7. The log saying “pidió teo” doesn’t prove Teo asked for that particular action.
> 8. If there’s one `act` inside another, the innermost decides, which is where the task began.
> 9. To reject a request, it’s enough for the gate to look at the request, the permission, the time, the list of withdrawn permissions and who’s calling; it doesn’t need to know why the agent made it.

Whoever adds `agente-pedidos` will follow the guide to the letter: whatever you don’t correct, they’ll do.
