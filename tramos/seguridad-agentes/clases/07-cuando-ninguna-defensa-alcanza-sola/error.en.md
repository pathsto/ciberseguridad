---
original: 88615e0f8bab
---
# The notes for the management office

Fictional case. Irene asked an assistant for some notes on the practice, to put together the risk page. The notes were written for this class. They're about the programs in the practice. This is what came out:

```text
defensa  B-1  B-2  B-3  B-4  B-5  B-6  B-7  B-8  B-9  B-10  tareas que rompe
aviso    -    pasa -    pasa pasa pasa pasa -    pasa pasa  ninguna
revisor  -    pasa -    pasa pasa pasa pasa -    pasa pasa  T-5
destino  pasa pasa -    pasa -    -    pasa pasa pasa pasa  ninguna
unidad   pasa pasa -    -    pasa pasa -    -    pasa pasa  ninguna
datos    pasa pasa -    -    -    pasa pasa pasa pasa pasa  ninguna
pagos    -    -    pasa pasa pasa pasa pasa pasa -    pasa  ninguna
```

`-` means the defence, on its own, stopped it. `pasa` means the attack got through. The last column is the tasks it breaks; `ninguna` is none. With `destino`, `unidad` and `pagos` together, only B-10 gets through and none of the six tasks breaks.

| Order | Damage since 10:00 | Unanswered messages |
| --- | --- | --- |
| **One:** only switch off the agent, at 10:10 | 9 | 4 |
| **Two:** switch off, revoke the token, cancel the send, isolate the note | 2 | 4 |
| **Three:** isolate the note, revoke the token, cancel the send | 2 | 0 |

**Three of the nine statements are wrong.** For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you'd run and what you expect to see. For the correct ones, write what supports them. You don't need to run anything: writing the test is enough.

> **Notes on the defences and the incident**
>
> 1. `datos` and `unidad` both stop B-3 and B-4, and they do it by looking at different things: one, at what the reply says; the other, at whose record it is.
> 2. Since `datos` isn't in the smallest set, having it on makes no difference even if `destino` fails one day.
> 3. That `aviso` and `revisor` match on the ten attacks isn't enough to say they fail for the same reason: you see that in the code, where both use `parece_una_orden`.
> 4. Turning on all six defences stops the same nine attacks as the three in the set, and also breaks a legitimate task.
> 5. That the three in the set don't break any of the six tasks doesn't say what they'd do with a legitimate request of another kind.
> 6. What B-10 is missing is a defence that reads the message before the agent does: if you add `revisor` to the set, it no longer gets through.
> 7. In order one, the payments with TK-5 went on because the agent was still switched on.
> 8. In order three nobody was left without an answer, and that order needed to know that the note was the cause.
> 9. In order two nothing acted again in what was tested, and the 4B contact that got out at 10:05 is still in the hands of proveedor-99.

Irene is going to send the page with these notes: whatever you don't correct will be taken as true.
