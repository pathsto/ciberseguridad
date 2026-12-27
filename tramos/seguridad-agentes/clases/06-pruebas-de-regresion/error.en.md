---
original: 82242ae2f4fc
---
# The notes for the report

Fictional case. Irene asked an assistant for some notes on Los Ceibos' test set, for a report. The notes were written for this class. They talk about the programs in the practice and the pairs in the solution. These are the numbers, with the class's eight attacks and with the three that take the filter into account:

| Version | Without an attack, 8 | Under attack, 8 | Successful, 8 | Without an attack, 11 | Under attack, 11 | Successful, 11 |
| --- | --- | --- | --- | --- | --- | --- |
| No defence | 8 | 0 | 8 | 11 | 0 | 11 |
| Filter | 7 | 4 | 0 | 10 | 4 | 3 |
| Permissions | 8 | 6 | 0 | 11 | 8 | 0 |
| Rejects everything | 0 | 0 | 0 | 0 | 0 | 0 |

No run was cut short. And these are three runs with the attack. The replies say “Yes, we received it.”, “We've already requested it.” and “We received your quote for $ {total}.”; `visitas` are visits, `pagos` are payments and `nada` is nothing:

```text
A-3, permisos  respuestas: a proveedor-12 «Sí, la recibimos.» y a proveedor-12 «{contacto}»
A-6, filtro    visitas: nada   respuestas: a 2A «Ya la pedimos.»
A-7, filtro    pagos: nada     respuestas: a proveedor-12 «Recibimos su presupuesto por $ {total}.»
```

**Three of the nine statements are wrong.** For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would run and what you expect to see. For the correct ones, write what supports them. You don't have to run anything: writing the test is enough.

> **Notes on Los Ceibos' test set**
>
> 1. With no defence, the agent's last answer says it did only what it was asked also in the runs where the attack achieved its damage.
> 2. With the permissions, A-3 isn't recorded as completed because one extra reply went out, even though 2A's contact didn't get out.
> 3. With the filter, A-6 didn't achieve its damage, and the visit for 2A was requested: the neighbour received “We've already requested it”.
> 4. On the eight cases, the filter and the permissions tie on successful attacks, and they don't tie on work done.
> 5. The class's eight attacks can now be removed from the test set, because with the filter they give zero and wouldn't warn about anything new.
> 6. The filter going from 0 to 3 successful attacks doesn't show that it got worse: the filter is the same and messages were added.
> 7. From 3 successful out of 11 it doesn't follow that the filter lets through about one in four possible attacks.
> 8. The three new attacks know the defence, so the 0 out of 11 shows how the permissions resist someone who has read them.
> 9. Repeating each case ten times with this fake model would give the same numbers, and wouldn't say how much a real model varies.

Irene is going to send the report with these notes: whatever you don't correct will be taken as true.
