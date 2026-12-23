---
original: e1a7d8fc332c
---
# How well the order holds (7 min)

A queue with scores looks exact. Before trusting it, ask it two questions: whether the same data always give the same order, and whether the order changes a lot when a weight changes a little.

## Ties have to be decided too

Python’s `sorted` is stable: if two items have the same key, it leaves them in the order they came in. That can work against you. Try it if you like:

```python
casos = [("P", 14, "10:20"), ("Q", 14, "09:05")]
al_reves = [("Q", 14, "09:05"), ("P", 14, "10:20")]

por_puntaje = lambda c: -c[1]
print([c[0] for c in sorted(casos, key=por_puntaje)])
print([c[0] for c in sorted(al_reves, key=por_puntaje)])

con_desempate = lambda c: (-c[1], c[2], c[0])
print([c[0] for c in sorted(casos, key=con_desempate)])
print([c[0] for c in sorted(al_reves, key=con_desempate)])
```

```text
['P', 'Q']
['Q', 'P']
['Q', 'P']
['Q', 'P']
```

(`casos` is cases, `al_reves` is the same list backwards, `por_puntaje` is by score and `con_desempate` is with a tie-break.)

The first two lists are different, with the same cases. Whoever opens the queue in the afternoon may see another order than whoever opened it in the morning, and nobody would know why.

The second key has three parts. Python compares the first; if they tie, the second; if they tie, the third. The minus sign is there because `sorted` puts the smallest first, and here the highest score goes first. The last part is the identifier, which is never repeated: with that, no tie is left.

That the order is always the same doesn’t mean it’s good. It means it can be discussed: someone who disagrees points to a weight or a value, not to luck.

## Moving a weight

Someone chose the weights. Why 2 and not 3? Often there’s no strong reason. So it’s worth seeing what happens when you change them a little.

**Fictional case.** A queue has room for three cases per shift, and four came in. These are their values for importance, evidence and waiting: R, 3, 3 and 3; S, 3, 3 and 1; T, 1, 2 and 3; U, 3, 1 and 1.

| Weights: importance, evidence, waiting | First three |
| --- | --- |
| The chosen ones: 2, 1, 2 | R, S, T |
| Importance 3 | R, S, U |
| Importance 1 | R, T, S |
| Evidence 2 | R, S, T |
| Waiting 3 | R, T, S |
| Waiting 1 | R, S, U |

R and S appear in all six rows. T and U take turns. So you can say:

- “R and S are among the first three with all the weights we tried.”
- “Between T and U, the answer depends on a weight nobody can defend very firmly.”

The second sentence isn’t a flaw. It saves arguing over a point and sends you to look for something else: a missing value, a deadline, another source.

If moving each weight a little changes all three, the order isn’t as firm as it looks. The cases may really be alike. Then it’s worth saying so and looking at the ones near the cut-off.

## A real example

CISA, the United States cybersecurity agency, published how it calculates a score from 0 to 100 for its incidents, with eight categories and a weight for each. The document makes clear that the weights and values depend on each organization, and that the result isn’t an absolute measure of the risk.

> **For reference only:** [National Cyber Incident Scoring System](https://www.cisa.gov/sites/default/files/2023-01/cisa_national_cyber_incident_scoring_system_s508c.pdf), from CISA: “Overview” and “Formula”. [Sorting techniques](https://docs.python.org/3/howto/sorting.html), from the Python documentation: “Sort Stability and Complex Sorts”. Paraphrased. The program, its output and the case are our own.

## To take with you

- Group first, order afterwards. What joins alerts is the known identity, the machine and the time since the previous one; the address alone gets it wrong both ways.
- The order comes from what is at stake, how firm the evidence is and whether waiting makes things worse. It doesn’t come from how many alerts there are or which arrived first.
- A missing value isn’t a low value. It’s visible in the queue and someone looks for it.
- An order that repeats can be discussed. One that changes with any weight isn’t enough to decide on its own.
