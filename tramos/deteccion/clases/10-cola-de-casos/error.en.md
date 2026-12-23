---
original: 99bff7c5307c
---
# The shift change note

Fictional case. A workshop that makes tower clocks builds its queue of cases with written rules. Someone left it ready for the next shift, with a note.

**The workshop’s rules:**

- Two alerts go together if they have the same known identity, the same machine and up to 30 minutes since the previous one in that case.
- Each factor is worth 3, 2 or 1, as in the reading. A missing value counts as 3, and the score carries a question mark.
- Weights: importance 3, evidence 1, waiting 2.
- If two cases tie, the one that started earlier goes first.

**The queue:**

| Place | Case | Times | Alerts | Identity | Machine | Importance | Evidence | Waiting | Score |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | C2 | 09:05 | 1 | no data | planos | high | two sources | no data | 18? |
| 2 | C4 | 09:30 to 09:35 | 2 | taller (shared) | pedidos | medium | two sources | now | 15 |
| 3 | C5 | 10:20 | 1 | nora | planos | high | one source | today | 15 |
| 4 | C6 | 10:30 to 10:45 | 4 | agente-turnos | turnos | no data | hint | today | 14? |
| 5 | C1 | 09:00 to 09:40 | 3 | nora | planos | high | one source | same | 13 |
| 6 | C3 | 09:10 to 09:50 | 14 | limpieza | impresora | low | hint | same | 6 |

The note sounds sure of itself. **Three of its nine claims are wrong:** the table and the rules contradict them, or aren’t enough to support them.

> 1. C1 and C5 are from the same identity and the same machine, and it’s right for them to be two cases.
> 2. C4 and C5 tie, and C4 goes first because it started earlier.
> 3. C2 goes first because its problem is still going on and gets worse all the time.
> 4. If it turns out that `turnos` has low importance, C6 drops to last place.
> 5. If it turns out that in C2 waiting changes nothing, C2 drops to third place.
> 6. C3 has more alerts than all the other cases together, and that adds no points to it.
> 7. If the weight of the evidence goes from 1 to 2, C1 moves ahead of C6.
> 8. The two alerts in C4 were caused by one same person, because they are in one same case.
> 9. That the queue comes out the same every time doesn’t show that the weights are well chosen.

For each claim, decide whether it holds. For each wrong one, write **the evidence that refutes it** (a cell in the table or a rule) and **the smallest test** that would show it: which sum you’d do or which value you’d look for. For the others, write what supports them.
