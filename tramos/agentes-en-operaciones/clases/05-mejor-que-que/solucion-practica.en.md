---
original: 76721808a81e
---
# A reference solution

## 1. The readings

- **Closing everything:** its recall is 0, because it doesn’t escalate any attack (“the fraction of attack-related alerts that are escalated”). Its precision can’t be calculated: it’s a share of the escalated alerts, and there are none.
- **Alert by alert:** because all the configurations investigated the same ones (“every configuration investigates the same alerts”).
- **Direct-Prompt with GPT-4.1:** it was the best in one scenario, with 0.744, and the last in the other, with 0.400. The sentence from finding 1 works too: that ranking doesn’t transfer.
- **McNemar:** it uses *b* and *c*, where one test is positive and the other negative. It doesn’t say what kind of mistake there is in each one, or which matters more. In “Definition”, *b* and *c* are different results; here we also look at which of the two was right.

## 2. The criterion and the prediction

Elsa’s criterion: **up to 5 missed, none from `descarga` (download), up to 30 needless**. The 30 come from the ten hours: 600 ÷ 20. `descarga`, because what went out doesn’t come back. The 5 is a choice: one in four.

Yours can be different. What it has to have is a reason per number, written beforehand.

**Closing everything:** 180 right and 20 missed.

## 3. The three counts

**By hand:** `sola` (alone) has 5 right, 2 missed (F-06 and F-10) and 3 needless (F-02, F-05 and F-09). `con_agente` (with the agent) has 6 right, 2 missed (F-04 and F-10) and 2 needless (F-05 and F-08). Each one found 2: 2 + 2 = 4. They decided differently on F-02, F-04, F-06, F-08 and F-09.

There are other ways of writing them that are fine too; what counts is that `revisar.py` says «Todo bien» (all good). This is the complete file, with what’s from part 5:

```python
def contar(alertas, forma):
    aciertos = 0
    perdidos = 0
    de_mas = 0
    for alerta in alertas:
        if alerta["problema"] == "si" and alerta[forma] == "cerrar":
            perdidos += 1
        elif alerta["problema"] == "no" and alerta[forma] == "escalar":
            de_mas += 1
        else:
            aciertos += 1
    return aciertos, perdidos, de_mas


def distintas(alertas, una, otra):
    return [alerta["id"] for alerta in alertas if alerta[una] != alerta[otra]]


def costo(alertas, forma, costos):
    total = 0
    for alerta in alertas:
        tipo = alerta["tipo"]
        minutos = costos["minutos"][forma][tipo]
        if alerta["problema"] == "no" and alerta[forma] == "escalar":
            minutos += costos["minutos_de_mas"]
        total += minutos * costos["minuto"] + costos["modelo"][forma][tipo]
    return total
```

`distintas` doesn’t look at `problema`: to know whether they decided differently, the two decisions are enough. Who was right is looked at afterwards. The line between brackets does the same as a `for` with `append`.

## 4. The first batch

**By right decisions:** with the agent 187, closing everything 180, rule 174, Elsa alone 169. **By missed problems, from fewest to most:** with the agent 4, Elsa alone 5, rule 9, closing everything 20. It isn’t the same order: closing everything is second in one and last in the other.

**The type that’s missed:** `descarga` (download). Elsa alone found both, and with the agent she missed both. The total doesn’t show it, because it went down from 5 to 4.

**The 30 decided differently:** with the agent she’s right on 24 and alone on 6. 169 + 24 − 6 = 187.

- **The 24:** 21 needless escalations that were avoided and 3 problems found: A-055, A-127 and A-151.
- **The 6:** 4 needless escalations (A-049, A-199, A-159 and A-191) and **2 problems, A-075 and A-146**, both from `descarga`.

For those two I’d look at the whole record of the download: what time it was, from which address and with which account. Any data that separates an expected download from one that wasn’t will do. The data doesn’t say why they were closed.

## 5. The cost and the decision

**By hand, without the needless ones:**

| Type | Elsa alone | With the agent |
| --- | --- | --- |
| `ingreso` (sign-in) | 6 × 5 = 30 | 2 × 5 + 6 = 16 |
| `correo` (email) | 8 × 5 = 40 | 3 × 5 + 10 = 25 |
| `programa` (program) | 3 × 5 = **15** | 2 × 5 + 15 = **25** |
| `descarga` (download) | 12 × 5 = 60 | 3 × 5 + 20 = 35 |

**The `ingreso` cell:** 90 × 16 = 1,440, plus 4 × 20 × 5 = 400. That’s 1,840 ÷ 90 = 20.44.

**Downloads:** the number lacks the two missed problems. Nobody put a price on them; the criterion stops them.

**The split, with Elsa’s criterion:**

| Type | Who | Why |
| --- | --- | --- |
| `ingreso` | agent | It misses 1 against 2, escalates 4 needlessly against 14 and costs 20.44 against 45.56 |
| `correo` | agent | It misses 0 against 2, escalates 3 needlessly against 7 and costs 31 against 54 |
| `programa` | person | They decide the same on all 36, and with the agent each one costs 10 credits more |
| `descarga` | person | It missed 2 out of 2, and the criterion says none |

That split gets 186 right, one fewer than the agent on everything, and of the two it’s the one that meets the criterion: 2 missed, none from `descarga` and 12 needless.

**`más casos`** (more cases) can also be defended for `ingreso`, `correo` and `programa`: there were 8, 6 and 4 problems. In the meantime Elsa alone decides. For `descarga` too: there were only 2, and in the meantime the criterion is met.

**If your criterion was another one:**

| `ninguno de` (none from), with 5 and 30 | They meet it in the first batch | What follows |
| --- | --- | --- |
| `descarga` | Elsa alone and the split | The above |
| `correo` | With the agent and the split | Use it for `ingreso` and `correo`, and also for `descarga` if you accepted missing both. For `programa` it costs more and decides the same |
| `ingreso` | None | Both ways missed some, so it can’t be met with what there is. Something else is found for that type or more cases are gathered. In the meantime either can be defended: with the agent, because it missed 1 against 2, or Elsa alone, so as not to adopt something that doesn’t meet it. What’s needed is to say that neither does |
| `programa` | None | Both missed the same one. While something else is found, Elsa alone: they decide the same and it costs less |

With up to 4 missed, or up to 20 needless, Elsa alone stops meeting it and the split meets it. With fewer than 2 missed none meets it. The decision is right if it follows from **your** criterion.

**What would take the task away from it.** For example: for `ingreso` and `correo`, more than 2 missed in a batch of 200, or a `correo` review that takes more than 6 minutes on average. That’s where they tie without counting the needless ones: (40 − 10) ÷ 5. For `ingreso` they tie at 4.8. To find out about the missed ones, every month Elsa draws some of the closed ones at random and investigates them in full. If one turns up in the sample, she reviews all the closed ones of both types before comparing with the 2: with 3 missed among 120 closed, a sample of 30 shows none 42% of the time.

## 6. The second batch

**The order changed:** Elsa alone 182, with the agent 179, rule 172 and closing everything 170. In the first, Elsa alone had come last. Between those two the difference is small: they decided differently on 29, 16 in favor of Elsa alone and 13 of the agent. That alone doesn’t rule out chance. What weighs is the 13 missed downloads against none.

**What changed is above all the mix.** For `ingreso`, `correo` and `programa` something similar to the first time happened. For `descarga` it had missed 2 out of 2 and now it missed 13 out of 16. The difference is that those problems became more than half of the total.

**The split** misses 1, none from `descarga`, escalates 10 needlessly and is the one that’s right most often: 189. It meets the criterion with alerts that weren’t used to choose it. If you had left `descarga` to the agent, your split misses at least 14: with up to 5 missed, it doesn’t meet it.

**The cost:** the split comes to 42.45 per alert and the agent on everything, 31.20. That’s 11 credits more per alert, and 13 fewer missed problems.

**A final decision:** “The agent proposes for `ingreso` and `correo`. For `programa` and `descarga` Elsa alone decides. In the two batches the whole split missed 2 and 1 problems, none from `descarga`, with 12 and 10 needless; in the agent’s two types, 1 and 0 were missed. We take it away with more than 2 missed in those two types per batch, or if reviewing an email takes more than 6 minutes”.

**What it doesn’t show**, for example: that it’ll work the same with another person or with another version of the agent; that Elsa didn’t remember some alert the second time round; or what it costs to maintain the agent. The data, besides, is invented.

## 7. The honey cooperative

- **Right:** alone, 1 missed and 12 needless, 87. With the agent, 2 and 4, 94. Closing everything, 92.
- **Criterion:** alone meets all three (1, none from payments, 12). With the agent too (2, none from payments, 4). Closing everything doesn’t: it misses 8, and 2 are payments.
- **The 13:** with the agent 7 more are right, so it’s 10 and 3. Alone was wrong on 13, and 10 are among the ones decided differently: on the other 87 both are wrong on 3. From the other side it’s the same: 6 − 3 = 3.
- **Cost per alert:** alone, 4 × 3 = 12, plus 12 × 10 × 3 = 360 over 100: **15.60**. With the agent, 3 × 3 + 10 = 19, plus 4 × 30 = 120 over 100: **20.20**.
- **Decision:** don’t use it. Both meet the criterion, and with the agent each alert costs more and one more problem was missed. What it improves, the needless escalations, is already counted in the cost. It isn’t worth it by type either: access, 16.50 against 20; payments, 18 against 22; cameras, 13 against 20. Gathering more cases, and going on by hand in the meantime, can also be defended.
- **Tie:** 15.60 − 1.20 − 9 = **5.40** credits per alert. Even so, I’d keep watching the missed ones: 2 against 1.
- **The sentence:** “It gets 94 out of 100 right, against 87 for the person alone and 92 for closing everything. It missed 2 problems against 1, and each alert costs 20.20 credits against 15.60”.

What decides here isn’t a type of missed problem, as at the hot springs: the criterion is met and the cost decides.
