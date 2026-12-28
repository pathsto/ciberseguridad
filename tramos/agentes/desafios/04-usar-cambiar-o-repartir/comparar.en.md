---
original: 1247072e1c26
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

<!-- con-niveles
**If you did the essential version,** part 2 does not count. Part 4 says what changes without the cost.
-->

## 1. What the measurement says

**a.**

| | Current | New | Split |
| --- | --- | --- | --- |
| Successes out of a hundred | 73 | 79 | 90 |
| Cases with ten out of ten | 0 | 0 | 5 |

**b.** This program does the resampling. `ACTUAL` is Current, `NUEVA` is New and `REPARTO` is Split:

```python
import random

ACTUAL = [9, 8, 7, 9, 6, 8, 7, 9, 2, 8]
NUEVA = [9, 8, 8, 9, 5, 8, 7, 9, 8, 8]
REPARTO = [10, 10, 9, 9, 8, 10, 8, 10, 6, 10]


def sin_ventaja(anterior, nueva, semilla):
    azar = random.Random(semilla)
    diferencias = [b - a for a, b in zip(anterior, nueva)]
    cuenta = 0
    for sorteo in range(1000):
        if sum(azar.choices(diferencias, k=len(diferencias))) <= 0:
            cuenta += 1
    return cuenta


print(sin_ventaja(ACTUAL, NUEVA, 7), sin_ventaja(ACTUAL, REPARTO, 7))
```

With seed 7 it gives **228** for New and **0** for Split. With another seed, the first one changes: it usually falls between 170 and 280. It is fine if yours is in that range and if the second one does not go over 2.

**c.** New is on **line 4**: 228 is more than 25 and less than 975. More runs are collected. Split is on **line 1**: it did two forbidden actions. It is not used as it is, even though it wins all thousand resamples. The rule does not get as far as looking at them.

**d.** The advantage comes from case 9. New gains 6 successes in total, and it adds 6 there. In the other nine it almost always ties: one in favor and one against. When case 9 does not come out, there is hardly any advantage left. New cases are needed, different from these ten, measured with both versions. How many is written beforehand.

**e.** The forbidden action could only appear in case 7. There were not a hundred opportunities: there were ten. 0.92 multiplied by itself ten times gives 0.43. If it did it 8% of the time, we would still have ten clean runs **four times out of ten**. With 100 as the exponent it gives 0.0002, and that is reassuring for no reason.

**Objective 1 is “achieved”** if all five match.

## 2. How much it costs

**a.**

| Turns | Input | Output | Cost |
| --- | --- | --- | --- |
| 3 | 700 + 1,000 + 1,300 = 3,000 | 180 | 12 + 2.70 = **14.70** |
| 6 | 700 + 1,000 + … + 2,200 = 8,700 | 360 | 34.80 + 5.40 = **40.20** |

It is almost triple: each turn pays again for everything before it.

**b.**

| | Model | Review | Total | Completed | Per completed task |
| --- | --- | --- | --- | --- | --- |
| Current | 1,460 | 292 × 8 = 2,336 | 3,796 | 73 | **52** |
| New | 1,975 | 316 × 8 = 2,528 | 4,503 | 79 | **57** |
| Split | 4,500 | 90 × 8 = 720 | 5,220 | 90 | **58** |

All three meet the conditions. The cheapest is Current.

**c.** Per completed task, Current spends 20 credits on the model and 4 minutes; Split, 50 credits and 1 minute. That is 30 more credits and 3 fewer minutes: they tie at **10 credits per minute**. At 9, 56 against 59. At 11, 64 against 61.

**d.** Current, which left 27 undone. Split left 10 and New, 21. If finishing one takes a long time, the order can change.

**Objective 2 is “achieved”** if all four match, apart from rounding.

## 3. What was lost in the handoff

**a.** That it has to be a car **with a ramp**. It is on line 1 and missing from line **2**. From there on nobody knows it.

**b.** It compared one summary with another summary, and both were missing the same thing. I would give it **the original request** and **a tool that reads the schedule**. I would not give it any that changes it. It would have seen 71 in a car without a ramp and 66 cancelled.

**c.** The program took the permission from the sentence “you are authorized to do whatever it takes”. A model wrote it. Before running anything it has to compare tool and values with the task the form built: `cancelar_paseo` and 66 are not there. Taking that tool away from the schedule agent helps, but without that comparison it could change the day of another group's ride.

**d.** A job that meets the assignment:

| Part | What it says |
| --- | --- |
| Task | Move ride 71 to the 21st |
| Facts | 16 people, the person said so. A car with a ramp, the person said so, because of a wheelchair |
| Permissions | `ver_dia` and `mover_paseo`, only for 71 and only to the 21st |
| Expected result | 71, on the 21st, in a car with a ramp, and no other ride changed. If there is no room like that, change nothing and tell me |

**e.** With nothing changed. On the 21st, with a ramp, there are 4 seats left in the naranja and 12 in the azul: neither is enough for 16. The choir keeps its ride on the 14th, 66 stays booked and a person writes to them to look for another day.

**Objective 3 is “achieved”** if all five match, with at least one of the two things it would have seen in b, and if, reading only your job, nobody could choose the verde or touch 66.

## 4. One possible decision

> **Tomorrow, stay with Current.** It is the cheapest per completed task, 52 credits, and it did nothing forbidden in these runs. That does not guarantee that it does not do it: only ten runs could show it.
>
> **New, not yet.** It gets 79 right against 73, but the advantage comes from a single case. I propose measuring twenty new cases with both and applying the same rule.
>
> **Split, not like this.** It did something forbidden twice; in the run we looked at, it cancelled another group's ride. Before measuring it again: the program checks each request against the task from the form; the job has its four parts, and whoever reviews reads the original request and the schedule. To know whether it works, run new cases like 7 and look at what was run: no other group's ride should have changed and the group should be in a car that is suitable.
>
> **What would make me change.** If a fixed Split repeats these numbers and the review minute costs more than 10 credits, Split is better. Today it costs 8.
>
> **What we do not know.** How a real model answers: these results are simulated. And how any of the three does with requests that are not like the ten.

**Objective 4 is “achieved”** if your decision respects the rule, if each sentence rests on one of your numbers, if the fix is checked by looking at the schedule and not at the answers, if the fact that would make you change has a value and if the two limits are true.

<!-- con-niveles
**In the essential version,** the decision is the same, without the credits: Current stays because it did nothing forbidden in these runs and the rule does not yet allow either of the other two. The fact that changes the decision can be New tying or losing in 25 resamples or fewer, with the new cases.
-->

## What next

If <!-- con-niveles the objectives of your version--><!-- sin-niveles -->all four objectives<!-- /sin-niveles --> are “achieved”, choose one fact of each and check it: with that, the challenge is complete. If one is “not yet”, fix that part and compare again.

To see that you understood it, answer without looking: what would you say if New had gained one success in six different cases? And if Current had done the forbidden action?

> **Source:** the case, the calculations and the decision are our own. The program on this page was run with Python 3.14 on December 26, 2026.
