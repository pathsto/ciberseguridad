---
original: 41f6e0eac31f
---
# A reference solution

The numbers in parts 3 and 4 have to match. In parts 5 and 6 there are many good answers: compare the reasoning.

## 1. Three readings

1. It loses the information that made it useful. In the nurseries, before the reward 12 out of every 20 reports were about a fake email; afterwards, 13 out of 90. The number of reports stopped saying anything about fake emails.
2. The company delegates and the guard acts. You can’t see whether the guard stays alert all night and really does the rounds.
3. For example, rewarding the number of rounds written down. They would look good by writing down short rounds, or ones they didn’t do.
4. The team that develops the product, on speed: it pushes them to publish changes as fast as possible. The one that looks after the service, on reliability: it pushes them to hold changes back.
5. The monitoring system measures, and it isn’t part of either team. When the budget is used up, changes stop being published for a while and the work goes into making the service more resilient.

## 3. Three days

- **Day 1:** B, G, D, J, I, E, L and A. The eight shortest add up to exactly 480. The ninth, H, no longer fits, and swapping one for an open one adds minutes.
- **Day 2:** B, G, D, J, I and E. The six shortest: 270 minutes, average 45. 210 are left over. Adding L would take the average to 52.9, so it pays to stop. Without the minimum they would close only B, with an average of 15.
- **Day 3:** J, H, B, E and C. Per minute they avoid 8, 7, 6, 6 and 5. They fill exactly 480, and the next one, F, avoids 4. That’s why there’s no better one.

## 4. What’s left

| | Day 1 | Day 2 | Day 3 |
| --- | --- | --- | --- |
| Cases closed | 8 | 6 | 5 |
| Minutes used | 480 | 270 | 480 |
| Average duration | 60 | 45 | 96 |
| Harm avoided | 1270 | 1110 | 2910 |
| Cases unattended | 4 | 6 | 7 |
| Harm unavoided | 2890 | 3050 | 1250 |
| Open case with the most harm | C, 1000 | C, 1000 | F, 680 |

1. Day 3 leaves the most cases open, seven. Day 2 leaves the most harm, 3050. The day that looks worst if you count cases is the one that leaves the least harm.
2. “Under this rule, whoever closed the most cases won, and nobody can close more than eight. The day that avoids 2910 instead of 1270 would have come last, with five. The same thing will suit whoever comes next. Let’s change the rule first”. I don’t know whether that person can tell what matters, or why they chose those cases: the table doesn’t say.
3. Seven cases and 1250 are left, F among them. Another rule doesn’t fix it: the twelve cases take 1130 minutes and there are 480. It takes more time or fewer cases.

## 5. A rule and how to game it

**Rule:** 3 points for each case that avoids 500 or more and 1 for each of the others.

**In day 3:** E, H and C give 9; B and J, 2. Total: 11 points.

**The way to game it:** choosing. C takes 200 minutes and gives the same 3 points as E, which takes 85. It pays to swap it for F and fill up with short cases:

| | Day 3 | Gamed day |
| --- | --- | --- |
| Cases | B, C, E, H, J | B, E, F, G, H, J |
| Minutes | 480 | 475 |
| Points | 11 | **12** |
| Harm avoided | 2910 | 2610 |
| Open case with the most harm | F, 680 | **C, 1000** |

With more points, 300 less is avoided. The day B, D, E, F, G and H also reaches 12, and avoids 2240.

**Second measure:** the harm of the most serious case still open at the end of the day. It goes from 680 to 1000. The area that estimated the harm writes it down, and it doesn’t get the bonus.

**Corrected rule:** “Points are added up and, next to them, the most serious case left open is written down. If the points go up and that case gets worse too, there’s no bonus until what was left, and why, has been reviewed”.

**Another one that also works:** counting the cases that avoid 300 or more. In day 3 there are four, and choosing other cases you can’t get past four. The way to game it is splitting: C is written down as “reviewing the server” and “fixing the server”, with 500 each. The count rises to five and the harm avoided is still 2910. The second measure can be how many cases are about the same machine, counted by someone with no bonus: it goes from 0 repeated to 1.

**To review yours:**

- does the gamed day fit in 480 minutes, improve your measure and avoid no more than 2910?
- does the second measure get worse with that gaming?
- is the second measure different from the first, or is it the same one counted another way?

The corrected rule may be gamed in another way. You don’t have to close them all off today: it’s enough to say which one is left and how often you’ll look again.

## 6. Two difficult people

**What could have been predicted from the measure.**

- **The urgent ones at the end.** Nerea’s bonus counts an ordinary one the same as an urgent one (line 2). The cheapest way to reach 8 is the seven ordinary ones and a single urgent one: 11 hours. Doing the urgent one earlier adds nothing, and in the 4 hours it takes, four ordinary ones get prepared. Under that rule it pays to start with the ordinary ones, and that’s what happened (line 6).
- **Approving three and rejecting the rest.** Three installations are 30 minutes. The fourth would take the downtime to 40 and Fabio would lose the bonus (lines 1 and 3).
- **The two rules clash.** Eight installed are 80 minutes of downtime. They can’t both get the bonus.

**What has another explanation.** Nothing installed in the first ten days: there was nothing to install (line 4). It has nothing to do with the bonus or with Nerea.

**What isn’t known.** What each of them thought. The record shows a behaviour that matches the one that paid off. It doesn’t prove that it was because of the bonus, or that Fabio is stubborn.

**What I would change first.** The measure, because with the same rules the same thing will suit whoever comes next. A single one for both: that the urgent ones are installed within 5 days of being published, with a limit of 60 minutes of downtime per month. The two in June fitted with 20 minutes. 40 are left for four ordinary ones. The manufacturer marks the urgent ones, so neither of the two decides what counts.

**How it could be gamed.** Installing quickly and writing down “done” without looking at whether it worked. **What would show it:** having someone with no bonus review which version the system has and whether bookings can be made, and count how many installations had to be redone. The ordinary ones could also be left forever; the date of the oldest one not installed shows it.

**What would make me think I was wrong.** That in July urgent ones come out, there’s downtime to spare, and even so Nerea leaves them for the end or Fabio rejects them. Then the measure wasn’t enough to explain it and they’d have to be asked.

Your proposal may be a different one. To solve the case it has to single out what’s urgent, not set the two against each other and not blame Nerea for the first ten days. Asking only for “more communication”, or raising the bonuses that already exist, doesn’t solve it.

## Checking it with a program

This is optional. This Python program puts together every group of cases that fits in the day and looks for the best one under each rule:

```python
from itertools import combinations

casos = {"A": (110, 110), "B": (15, 90), "C": (200, 1000), "D": (35, 30),
         "E": (85, 510), "F": (170, 680), "G": (25, 20), "H": (130, 910),
         "I": (60, 60), "J": (50, 400), "K": (150, 300), "L": (100, 50)}

def minutos(g): return sum(casos[c][0] for c in g)
def evitado(g): return sum(casos[c][1] for c in g)
def puntos(g): return sum(3 if casos[c][1] >= 500 else 1 for c in g)

entran = [g for n in range(1, 13) for g in combinations(casos, n) if minutos(g) <= 480]

def mostrar(nombre, grupos, valor):
    mejor = max(valor(g) for g in grupos)
    for g in grupos:
        if valor(g) == mejor:
            print(nombre, "".join(g), len(g), "casos,", minutos(g), "min, evita", evitado(g))

mostrar("cantidad:", entran, len)
mostrar("promedio:", [g for g in entran if len(g) >= 6], lambda g: -minutos(g) / len(g))
mostrar("daño:", entran, evitado)
mostrar("puntos:", entran, puntos)
```

Save it as `jornadas.py` and run `python3 jornadas.py`. If two groups tie, it shows both. The program is the same as in the Spanish version, so its output is in Spanish: `cantidad` is number, `promedio`, average, `daño`, harm, `puntos`, points, and `evita`, avoids. This is the output it gave on macOS, with Python 3.14.3:

```text
cantidad: ABDEGIJL 8 casos, 480 min, evita 1270
promedio: BDEGIJ 6 casos, 270 min, evita 1110
daño: BCEHJ 5 casos, 480 min, evita 2910
puntos: BDEFGH 6 casos, 460 min, evita 2240
puntos: BEFGHJ 6 casos, 475 min, evita 2610
```
