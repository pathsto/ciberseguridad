---
original: 036d1aa5aa6c
---
# A reference solution

Your sentences can be different. The numbers in parts 3 to 8 have to match.

## 1. The accountant and the economist

1. The accountant writes down 25 dollars, what comes out of the pocket. The economist adds the 15 that the person would have enjoyed in the park: 40 in total.
2. Because it’s what is given up. Without the concert in the park, going to A would cost 25.
3. The opportunity cost is 50, what a day of driving the taxi earns. The economic cost is 40 plus 50, 90. The page’s answer adds that they come out 10 ahead, because they value the ticket at 100.
4. What’s missing is what you don’t do while you study, for example earning a wage. The tuition fee tripled. If that other part didn’t change, the economic cost went up, but less than threefold.

## 3. The two rules

| Job | Saving per hour |
| --- | --- |
| A | 12.9 |
| B | 12.3 |
| C | 11.2 |
| D | 12.5 |
| E | 10 |

- **By the largest saving:** A; B doesn’t fit; C. Total: A and C, 120 hours, 1,460.
- **By saving per hour:** A; D; after that none fits. Total: A and D, 110 hours, 1,400.

## 4. The list

The 15 that fit, from the largest saving to the smallest:

| Combination | Hours | Saving per year |
| --- | --- | --- |
| **A and C** | **120** | **1,460** |
| A and D | 110 | 1,400 |
| C, D and E | 120 | 1,360 |
| B and C | 110 | 1,300 |
| B and D | 100 | 1,240 |
| A and E | 100 | 1,200 |
| C and D | 90 | 1,060 |
| B and E | 90 | 1,040 |
| A | 70 | 900 |
| C and E | 80 | 860 |
| D and E | 70 | 800 |
| B | 60 | 740 |
| C | 50 | 560 |
| D | 40 | 500 |
| E | 30 | 300 |

A and B go over: they take 130. Of the ones with three jobs, only C, D and E fits. None with four fits: the shortest takes 180.

The best is A and C. The largest-saving rule got it right and the saving-per-hour rule failed: it leaves 10 hours unused and loses 60 of saving per year. One of them getting it right here doesn’t make it safe, as part 6 shows.

## 5. What is given up

1. “We choose A and C, which save 1,460 hours per year. We give up A and D, the best alternative, which saved 1,400”.
2. B, D and E add up to 1,540, but they take 130 hours: they don’t fit in the 120 of line 1. Nobody gives up something they couldn’t do. Besides, if that were the cost, the best choice would look like a loss.
3. A is in both. D changes for C: 500 against 560. 60 hours of saving per year separate them.

It’s also fine to say “we choose C and give up D”, 560 against 500, if you make it clear that A is done in both cases. The difference is the same. It’s not fine to mix the two forms and compare 1,460 with 500.

## 6. With 100 hours

- **By the largest saving:** A; B, C and D don’t fit; E. Total: A and E, 1,200.
- **By saving per hour:** A; D, B and C don’t fit; E. Total: A and E, 1,200.
- **The list:** B and D, 100 hours and 1,240.

Both fail. The best one changes completely: from A and C you go to B and D. A is the job that saves the most and the one that yields the most per hour, and it’s left out. Both choices use the 100 hours, so here nothing is lost to empty hours. It’s lost because A forces you to fill up with E, the one that yields the least.

The new sentence: “We choose B and D, which save 1,240. We give up A and E, which saved 1,200”.

## 7. The tool

| Free hours | Best without it | Hours left | Best with those hours | It has to save more than | Drops out |
| --- | --- | --- | --- | --- | --- |
| 120 | A and C, 1,460 | 80 | A, 900 | **560** | C |
| 100 | B and D, 1,240 | 60 | B, 740 | **500** | D |

**The test, with 120 hours:** if it saves 570, that’s 570 plus 900, 1,470, and it beats 1,460. If it saves 550, that’s 1,450 and it ends up below. **With 100:** 510 plus 740 is 1,250, and 490 plus 740 is 1,230.

With 120 hours it’s easy to answer 500, because D also takes 40. But D wasn’t in the choice. What drops out is C.

The tool has two numbers because its cost isn’t in the tool. It’s in what the team would do with those hours, and that changed.

## 8. Two free programs

**Ona’s, no.** Without it, the best is the backups and the accounts: 60 hours and 670. With it 30 hours are left, and the best is the inventory, 240. That’s 380 plus 240, 620. 50 per year are lost. It would have to save more than 430. It’s true that it yields more per hour, 12.7 against 11.5 for the accounts, 11 for the backups and 8 for the inventory. But it pushes out the backups and forces you to fill up with what yields the least. The opportunity cost of installing it is 430: what the backups and the accounts save minus what could still be done with the 30 hours that are left. You can also say it with the whole combinations: installing it gives 620 and its best alternative gave 670. If you wrote down the cost of not installing it, that’s 620. They’re ways of counting the same difference, 50.

**Teo’s, yes.** Those 25 hours have no other use: the pending jobs were checked, and so was what Teo does in that time. The opportunity cost is zero, so 90 per year is enough.

**What would make me change.** Ona’s: if it saved more than 430, or if the jobs that don’t get done could wait until the next quarter. Teo’s: a pending job that could be done from the counter in those hours and saved more than 90.

A valid choice can use other words. It’s not valid to accept Ona’s for its saving per hour or to reject Teo’s because 90 is little: little compared with what.

## Checking it with a program

This is optional. This Python program puts together the list of the five jobs for each limit (`trabajos` are the jobs, `tope` is the limit, `horas` the hours and `ahorro` the saving):

```python
from itertools import combinations

trabajos = {"A": (70, 900), "B": (60, 740), "C": (50, 560), "D": (40, 500), "E": (30, 300)}

def mejores(tope):
    lista = []
    for cantidad in range(1, 6):
        for grupo in combinations(trabajos, cantidad):
            horas = sum(trabajos[t][0] for t in grupo)
            ahorro = sum(trabajos[t][1] for t in grupo)
            if horas <= tope:
                lista.append((ahorro, horas, "+".join(grupo)))
    return sorted(lista, reverse=True)

for tope in (120, 100, 80, 60):
    lista = mejores(tope)
    print(tope, "horas:", len(lista), "entran. Primeras:", lista[:2])
```

Save it as `lista.py` and run `python3 lista.py`. `combinations` gives the groups without repeating any. This is the output it gave on macOS, with Python 3.14.3: how many combinations fit (“entran”) and the first two (“primeras”). Each set of brackets has the saving, the hours and the jobs:

```text
120 horas: 15 entran. Primeras: [(1460, 120, 'A+C'), (1400, 110, 'A+D')]
100 horas: 11 entran. Primeras: [(1240, 100, 'B+D'), (1200, 100, 'A+E')]
80 horas: 7 entran. Primeras: [(900, 70, 'A'), (860, 80, 'C+E')]
60 horas: 4 entran. Primeras: [(740, 60, 'B'), (560, 50, 'C')]
```
