---
original: 02f25f14bc3b
---
# Reference solution

Your thresholds may be different. Compare the reasons and what happens with each number, not just the result.

## 1. Readings

- **Continuous evaluation** is for deciding when to widen what the system does and when to pull back its autonomy and its access: “when to expand system scope or when to roll back autonomy and access”.
- **What someone doesn’t know** shows up during an incident: “knowledge gaps are discovered only when an incident occurs”.
- **Budzyń** compared colonoscopies done without AI, three months before and three months after starting to use it: 1443 patients at four centers. **Pedersen** compared before, during and after removing it: 13 endoscopists and 5013 colonoscopies.
- **The sentence** takes “no significant change was found” as if it were “it was shown that there is none”. It should also say that it was 13 people and another task. The same goes the other way round: Budzyń writes “might reduce”.

## 2. Elsa’s thresholds

Out of 40, about 2 different ones are expected in priority (10 out of 200) and fewer than one in summary (4 out of 200).

| | `quitar` | `dejar` | `volver_hasta` | `volver_semanas` |
| --- | --- | --- | --- | --- |
| **priority** | 6 | 10 | 3 | 2 |
| **summary** | 4 | 8 | 1 | 2 |

- **6**, three times what’s expected: in quiet weeks it rarely trips.
- **10**, one in four: checking each proposal no longer saves anything.
- **3 for 2 weeks**: it’s the usual amount, and a single week can be luck.
- For the summary they’re lower, because what’s expected is lower too.

## 3. The rule

By hand: **a**, alone; **b**, proposes; **c**, by hand; **d**, proposes, because the 3 is in the middle; **e**, proposes, a single step.

The whole file:

```python
"""Tus umbrales y la regla que los aplica. Los números cuentan alertas distintas entre las 40 de una semana."""

SOLO, PROPONE, A_MANO = "solo", "propone", "a mano"

UMBRALES = {
    "prioridad": {"quitar": 6, "dejar": 10, "volver_hasta": 3, "volver_semanas": 2},
    "resumen": {"quitar": 4, "dejar": 8, "volver_hasta": 1, "volver_semanas": 2},
}


def siguiente(nivel, distintas, umbral):
    ultima = distintas[-1]
    if ultima >= umbral["dejar"]:
        return A_MANO
    if nivel == SOLO:
        if ultima >= umbral["quitar"]:
            return PROPONE
        return SOLO
    semanas = umbral["volver_semanas"]
    if len(distintas) < semanas:
        return nivel
    for cuantas in distintas[-semanas:]:
        if cuantas > umbral["volver_hasta"]:
            return nivel
    if nivel == A_MANO:
        return PROPONE
    return SOLO
```

The most common mistake is to look only at whether the weeks are good and forget to check that there are enough of them. Another is to go up from “by hand” to “alone” in one go.

## 4. The weeks

With Elsa’s thresholds:

```text
The eight weeks

priority: quitar from 6, dejar from 10, volver with 2 weeks of up to 3
  week     different   level      from Monday
  1        3           alone      alone
  2        3           alone      alone
  3        1           alone      alone
  4        1           alone      alone
  5        11          alone      by hand
  6        10          by hand    by hand
  7        3           by hand    by hand
  8        1           by hand    proposes
  It dropped a level once in eight weeks.

summary: quitar from 4, dejar from 8, volver with 2 weeks of up to 1
  week     different   level      from Monday
  1        1           alone      alone
  2        0           alone      alone
  3        0           alone      alone
  4        0           alone      alone
  5        1           alone      alone
  6        0           alone      alone
  7        1           alone      alone
  8        2           alone      alone
  It dropped a level 0 times in eight weeks.
```

- **The stated confidence was 0.92 in all eight weeks.** It wouldn’t have warned in any.
- **In the fifth**, 10 of the 11 different ones are from `correo`, all since Tuesday the 3rd at 10. 1 should be the most serious, but in `correo` the ones with severity 1 and 2 are low for the person, and the ones with 5, high. The agent answers exactly the other way round. The suspicion: the scale has been turned round.
- **Week 7 already gives 3**, and the agent stays at “by hand”: it was a single good week. It goes to “proposes” at the close of the eighth.

In these invented data the person is always right. In real work, you open each different one again before blaming the agent.

With other priority thresholds:

| `quitar` | First warning in these weeks | In the other eight |
| --- | --- | --- |
| 1 or 2 | Week 1, and nothing had happened | Week 2 |
| 3 | Week 1, and nothing had happened | Week 4 |
| 4 | Week 5 | Week 7 |
| From 5 to 11 | Week 5 | None |
| 12 or more | None | None |

## 5. What happened and what’s reviewed

1. **The change that explains it is the one in `correo`**, on Tuesday the 3rd at 10: severity 5 became the most serious. The one in `web` was in the third week, and in the fifth there wasn’t a single different one from `web`. The one in `equipos` was on Thursday at 15:00, and the only different one from `equipos` is from Tuesday: it came earlier.
2. **The summary copies the number just as it arrives**, and the number is copied correctly. The priority interprets it, and that’s where it fails. Even so, it’s better if the summary makes the scale clear.
3. **The delay.** If it tripped in week 5: 245 decisions, 94 from `correo`. If you asked for two weeks in a row and it tripped in week 6, or if it never tripped: 532, 189 from `correo`. If the priority was already at “proposes”, none was applied by itself, but someone accepted them after reading the proposal: it’s worth looking at some again.
4. **The 94 from `correo` are reviewed**, not just the ones that fell in the sample. First the ones left as `baja` (low), because nobody was going to open them soon. These are invented data, so everything can be counted: 18 of those 94 were left as low and were high. The ones with severity 3 stayed the same, and can be left for last. In the other sources no change shows: carrying on with the sample is enough.

**The decision for Monday the 9th:**

> The summary stays alone: 1 different out of 40, and its threshold is 4.
> The priority is done by hand: 11 different, and the threshold for leaving it is 10.
> The 94 from `correo` since Tuesday the 3rd at 10 are reviewed, the low ones first.
> To propose again: two weeks in a row with up to 3 different ones.

If your threshold left it at “proposes”, that’s fine too: write who looks at each proposal and warn them that in `correo` they come the wrong way round. Asking for the reading of the scale to be corrected is also right, and doesn’t replace the two weeks.

## 6. The other eight weeks

```text
Another eight weeks, where nothing happened

priority: quitar from 6, dejar from 10, volver with 2 weeks of up to 3
  week     different   level      from Monday
  1        0           alone      alone
  2        2           alone      alone
  3        1           alone      alone
  4        3           alone      alone
  5        0           alone      alone
  6        2           alone      alone
  7        4           alone      alone
  8        1           alone      alone
  It dropped a level 0 times in eight weeks.

summary: quitar from 4, dejar from 8, volver with 2 weeks of up to 1
  week     different   level      from Monday
  1        1           alone      alone
  2        0           alone      alone
  3        0           alone      alone
  4        0           alone      alone
  5        0           alone      alone
  6        0           alone      alone
  7        2           alone      alone
  8        1           alone      alone
  It dropped a level 0 times in eight weeks.
```

- With 6 it doesn’t trip. With 4 it trips once, in the seventh. With 3, in the fourth.
- **A lower number wouldn’t have warned earlier because of this change**, which started in the fifth. It would have tripped earlier by chance. To find out earlier you have to count more often, for example twice a week, or give notice when a source changes.
- **With 12 or more, the bad week gets through.**
- For the summary, with 2 it trips in the eighth week of the first set and in the seventh of this one. With 3 or more, never.
- Sixteen weeks are few. That 6 didn’t trip doesn’t guarantee that it won’t: the table in reading 2 gives 11% every eight weeks.

If your threshold tripped here, it warns too much with these data. You can raise it from now on, or keep it if an alert wrongly put low costs much more than checking a quiet week. Write which of the two and why.

## 7. Five by hand

| Alert | Summary | Priority |
| --- | --- | --- |
| **M-1** | The filter held back a message for `lavadero`, and it wasn’t delivered | **Low**: it came to nothing |
| **M-2** | `gerencia` got in after six failures, from a new address, and now its email is forwarded outside | **High**: they used the account and data are going out |
| **M-3** | `mantenimiento` installed on `hotel-1` the program that was on the list, at its time | **Low**: the records explain it |
| **M-4** | `web-editor` changed a price at 02:10 from its own computer, with no task noted | **Medium**: nothing explains it and there’s no evidence that it was someone else |
| **M-5** | The password for `compras` was typed on an outside page, and nine minutes later someone got in from a new address | **High**: evidence that someone used the account |

1. **M-1 and M-5**, both from `correo`: read with the old scale, 2 looks serious and 5 looks mild. In M-2 and M-3 the severity number is misleading too, but for another reason: it isn’t enough by itself, and you have to read the records.
2. Minutes per alert × 300 ÷ 60. With 4 minutes it’s 20 hours, and in 12 hours 12 × 60 ÷ 4 = 180 fit. Measured with five alerts, the figures are rough.
3. **A possible plan**, with 4 minutes:

> Damián does it and, if Damián is away, Elsa. Both did the drill this month.
> 180 out of 300 fit. In the first week 86 fit, because looking again at the 94 from `correo` takes a little over 6 hours. First `correo` and `ingresos`, because that’s where you see whether someone is using another person’s account.
> The ones that don’t fit go on a “not looked at” list, with the date. If they’re there for more than a week, Elsa asks for hours or tells management.
> Every two weeks, each of them resolves five drawn at random, without help and against the clock. If either gets more than one wrong or takes twice as long, it becomes every week.

“Every two weeks” is our choice. Google’s chapter suggests being on call once or twice a quarter at the least, for another kind of work. Another number is fine if you say why and what result changes it. It’s also fine for the agent to keep proposing in the other sources, if someone decides each one. What isn’t fine is leaving the ones that don’t fit to the agent alone.

## 8. The sheet music publisher

| From the Monday after week | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Label** | alone | alone | proposes | proposes | proposes | proposes | alone | alone |
| **Translation** | alone | alone | alone | alone | by hand | by hand | by hand | proposes |

- **Labels:** from Thursday to Sunday it’s 4 days × 12 = 48 from `pagos`. The other 80 from those days aren’t needed, unless another sign appears.
- **Translations:** since nobody knows when it started, the 7 × 10 = 70 of week 5, at least. Also some from week 4: it gave 1, and that doesn’t guarantee that it hadn’t started. Also look for what repeats in the 8.
- **The answer:** “The 4 is for taking permissions away. To return we ask for three weeks in a row of up to 1, and 3 isn’t up to 1. What’s going up is how sure it says it is, not how often it’s right”.
- **Looking at the answer first** means the sample stops comparing two separate decisions. You save time and lose the signal.
- **The person who’s leaving:** rehearse this week with whoever replaces them, a few labels without help and against the clock, while there’s still someone to ask, and leave the criterion in writing. Changing the name in the plan isn’t enough by itself.
