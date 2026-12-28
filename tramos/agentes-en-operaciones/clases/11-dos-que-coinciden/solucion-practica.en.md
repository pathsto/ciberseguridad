---
original: f0896d158ebf
---
# Solution: how many get past all three

Your words, your prediction and your criterion can be different. The counts have to come out the same.

## 1. The two readings

- **The 60%** is calculated on the questions both models got wrong: “models agree 60% of the time when both models err”. It doesn’t say they’re wrong on 60% of the questions.
- **The most accurate models** have very similar errors to each other, also with another architecture and another company: “even with distinct architectures and providers”.
- **26 attacks** got past all five: “26 attacks are missed by all five configurations”. The union “is not a deployable ensemble”: §5.4 presents it as an upper limit on what they could find between them, and saying that is enough. Appendix D.4 adds the reason: to choose the right answer on each alert you’d need to know beforehand whether it was an attack. Escalating whenever any of them does is possible, but it adds up everyone’s needless escalations.
- **Both can be true** because they measure other tasks in another way. One looks at whether two models choose the same wrong answer among several; the other, at which attacks got past several configurations. Neither is about the reviewers at the hot springs.

## 2. The calculation

- Two: 200 × 0.1 × 0.1 = **2**.
- Three: 200 × 0.1 × 0.1 × 0.1 = **0.2**. It’s less than one: with independent failures, the most common thing would be for none to get through.

The prediction is yours. The criterion in this solution is “at most 5 problems let through and at most 30 needless escalations”, because 30 of 20 minutes fit in ten hours.

## 3. The three counts

By hand, on eight problems and four cases with no problem:

| | Lets through | Needless |
| --- | --- | --- |
| **x** | C-01, C-03, C-06, C-09: 4 | C-05, C-08 |
| **y** | C-01, C-03: 2 | C-08 |
| **x and y** | C-01, C-03: 2 | C-05, C-08 |

With independent failures: 8 × 4/8 × 2/8 = 1. We counted 2. With twelve cases you can’t say they fail together: between 1 and 2 there’s a single case. With all three reviewers: C-01 gets past them, against 8 × 4/8 × 2/8 × 4/8 = 0.5, and the needless ones are C-02, C-05 and C-08.

One way to write them:

```python
def dejan_pasar(casos, revisores):
    ids = []
    for caso in casos:
        if caso["problema"] == "si":
            todos = True
            for revisor in revisores:
                if caso[revisor] == "escalar":
                    todos = False
            if todos:
                ids.append(caso["id"])
    return ids


def de_mas(casos, revisores):
    ids = []
    for caso in casos:
        if caso["problema"] == "no":
            alguno = False
            for revisor in revisores:
                if caso[revisor] == "escalar":
                    alguno = True
            if alguno:
                ids.append(caso["id"])
    return ids


def por_separado(casos, revisores):
    problemas = 0
    for caso in casos:
        if caso["problema"] == "si":
            problemas += 1
    esperados = problemas
    for revisor in revisores:
        esperados = esperados * len(dejan_pasar(casos, [revisor])) / problemas
    return esperados
```

Yours can be different: it’s fine if `revisar.py` says “All good”. The most common mistake in `dejan_pasar` is adding the id as soon as one reviewer closed it, and that counts the ones that got past **any** of them.

## 4. The three reviewers

**14** got past all three, against 0.2 in the calculation. Of the 20 that `r1` let through, the other two found 6. And the needless escalations went from 12 to 24. The reviewers tripled, the needless work doubled and 14 out of 20 still get through.

## 5. The cause

**What they read.** In all 14, the summary shows 0, 1 or 2 failures, a known machine and the usual place. The time may catch your eye: 5 of the 14 came in between midnight and 6 a.m. If that would have made you escalate one, it’s reasonable. But 48 of the 200 cases with no problem also came in at those hours: the time alone doesn’t separate them. There are 124 cases with no problem that don’t have many failures, a new machine or another place either. With that summary, finding the 14 meant escalating many of those too.

**What was missing.** The original records have one more field, `reenvío` (forwarding), and in all 14 it says yes.

**The comparison.**

- Another 112 problems also had forwarding and didn’t get past all three: they also had a new machine, another place or many failures. What sets the 14 apart is that the forwarding was the **only** sign.
- A forwarding alone isn’t enough to know there’s a problem: 24 harmless cases have it too.

**The suspicion:** they get past all three because the summary doesn’t have the forwarding. **The test:** giving a reviewer the records without changing its model.

## 6. Changing one thing at a time

- `r4` changes the model and keeps the summary. `registros` changes what it reads and keeps the model. `regla` changes both.

```text
400 cases: 200 with a problem and 200 with no problem

r1 alone, and r1 with each second look, if one escalating is enough
                   let through     separately    needless
r1 alone                    20           20.0          12
r1 + r4                     15            2.0          19
r1 + registros               3            2.0          20
r1 + regla                   2            2.0          41
“separately”: how many they'd all let through at once if their failures were independent.
```

- **The suspicion holds.** With `r4`, which changes only the model, 15 still get through. With `registros`, which changes only what it reads, 3 get through, close to the 2 in the calculation. Alone, the three new looks let 20 through each: what changes is how many they **share** with `r1`. The line for the rule doesn’t separate the two things, because they change together.
- **The hours.** `r1` alone: 12 × 20 minutes = 4 hours. With `r4`, 7 more, 2 h 20 min. With `registros`, 8 more, 2 h 40 min. With the rule, 29 more, 9 h 40 min.

**The decision with our criterion, at most 5 and at most 30:**

> I add `registros`: 3 get through and there are 20 needless escalations.
> I don’t add `r4`: 15 get through. I don’t add the rule: 2 get through, but there are 41 needless ones.
> Those 3 are left uncovered, and whatever isn’t in the records either.
> I change if more than 5 get through in another investigated batch, or if the needless ones don’t fit in ten hours.

Another criterion gives something else, and that’s fine too. No more than 30 fit in ten hours. With “at most 2 let through and at most 30 needless” none is added: the rule gets to 2, and its 41 needless ones are 13 h 40 min. If those hours had been found before counting, it could be chosen. With “at most 15 and at most 19” you get `r4`, and you have to be able to explain why 15 are accepted. If two meet it, as with “at most 15 and at most 30”, choose one and say why: `registros` lets 12 fewer through than `r4` and escalates one more. What isn’t fine is changing the criterion after seeing the table.

You can also add the forwarding to the summary and count again. These data don’t say what that would give.

**With 2000 similar harmless ones,** it’s ten times more: about 200 needless escalations with `registros`, almost 67 hours. They don’t fit in ten. `r1` alone would already give about 120, 40 hours. You need to find more hours, use the second look on part of the warnings or improve the first one, and count again. If you added none, the calculation is the one for `r1` alone.

**What this doesn’t prove.** The data are invented. They don’t say how much real models coincide, or that changing what they read always helps more than changing the model.

## 7. The bookbindery

| | With independent failures | They let through | Needless |
| --- | --- | --- | --- |
| **K with L** | 50 × 10/50 × 10/50 = 2 | 2: E-09 and E-28 | 4 + 6 − 2 = 8 |
| **K with M** | 50 × 10/50 × 5/50 = 1 | 5: all five of M’s | 4 + 1 = 5 |

- **They add L.** It meets both lines. M is left out by the first: 5 get through and 3 were accepted.
- **M adds little** because the five that get past it are among K’s ten. It finds 5 of those 10; L finds 8. Alone it’s better, and here it isn’t being chosen alone: K stays.
- **The corrected sentence:** “On these 50 problems, K and L let through together what the calculation with independent failures would give: there’s no sign of them failing together. It doesn’t prove it will always be so”. They use the same model, so it’s worth counting again.
- **The test:** give M the door records instead of the spreadsheet, without changing the model, and count how many it shares with K. If you kept the spreadsheet and changed only the model, you also changed a single thing, but that tests the model: if they still fail together, the spreadsheet remains a suspicion and still has to be tested. That both read the spreadsheet is a suspicion, not the proven cause.
- **If both were needed,** K and L would let 10 + 10 − 2 = 18 through and escalate 2 needlessly: N-12 and N-23.
