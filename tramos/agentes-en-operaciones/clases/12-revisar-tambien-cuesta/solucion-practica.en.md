---
original: 4fbe857eec65
---
# Solution: how many fit in a shift

Your words, your predictions, your rule and your cap can be different. The calculations have to give the same.

## 1. The two readings

- **CoVe** spent the most tokens in every comparison and came last or second to last: “ranks last or second to last”.
- **Yes, there is.** Self-Consistency spent between 4 and 11 times as much as Direct-Prompt and had a higher F1 in four out of six: “it has the higher F1 score in four of the six pairs”. Looking at the five ways together, spending more didn’t come with better decisions.
- **They don’t say so** because the ways of working differ in more than one thing: “The configurations differ in control flow and revision procedure”.
- **OWASP** asks you to limit tokens, cost, retries and tool chains: “Enforce token, cost, retry, and tool-chain limits”.

## 2 and 3. An ordinary day

- Each alert: 2 + 6 ÷ 5 = **3.2 minutes**.
- By hand 480 ÷ 6 = **80** fit, and 40 are left per day. With the agent 480 ÷ 3.2 = **150** fit.
- The 120 take 120 × 3.2 = **384 minutes**. 96 are left over.
- **Review limit:** 480 ÷ 120 − 1.2 = **2.8 minutes**.
- **Alert limit:** **150**.

The agent also saves 6 − 3.2 = 2.8 minutes per alert. That it matches the limit is a coincidence: they’re two different calculations.

In the last table, at 2.8 minutes exactly 120 fit and at 3, 114 do. At 4.8 the agent takes the same as by hand, 6 minutes, and from there on it’s better not to use it if time is all you’re after.

One way of writing the three calculations and a rule:

```python
def por_alerta(revisar, a_mano, cada):
    return revisar + a_mano / cada


def tope_revisar(turno, llegan, a_mano, cada):
    return turno / llegan - a_mano / cada


def no_cierran(dias):
    fallan = []
    anterior = None
    for d in dias:
        entro = d["esperaban"] + d["entraron"]
        salio = d["atendidas"] + d["cerradas"] + d["quedan"]
        if entro != salio:
            fallan.append(d["dia"])
        elif anterior is not None and d["esperaban"] != anterior["quedan"]:
            fallan.append(d["dia"])
        anterior = d
    return fallan


def regla(alerta):
    return (-alerta["importancia"], alerta["dia"], alerta["hora"])
```

Yours can be different: it’s valid if `revisar.py` says “All good”. The most common mistake in `no_cierran` is forgetting the closed ones.

**Without running anything:** day 2 doesn’t balance, because 10 + 90 = 100 and there are 40 on the other side, and neither does day 3, because it starts with 5 and the previous day had left 0.

## 4. The peak

```text
1. Review faster
300 alerts in 480 minutes: 1.6 for each one. Redoing one in 5 takes 1.2. That leaves 0.4 for reviewing.
Saved trial, with 40 of the agent's proposals already investigated. Eight were wrong.
  at 2 minutes each: found 8 of the 8 wrong ones
  at 0.4 minutes each: found 3 of the 8 wrong ones

2. Close what doesn't fit
        day    waiting    came in    handled     closed       left
          1          0        120        120          0          0
          2          0        300        150        150          0
          3          0        120        120          0          0
          4          0        120        120          0          0
          5          0        120        120          0          0
          6          0        120        120          0          0
          7          0        120        120          0          0
The count balances on all seven days.

3. Leave it waiting
        day    waiting    came in    handled     closed       left
          1          0        120        120          0          0
          2          0        300        150          0        150
          3        150        120        150          0        120
          4        120        120        150          0         90
          5         90        120        150          0         60
          6         60        120        150          0         30
          7         30        120        150          0          0
The count balances on all seven days.
```

- **Faster.** 480 ÷ 300 = 1.6 minutes for each one, and redoing takes 1.2. That leaves 0.4: about 24 seconds. In the trial, at 2 minutes none of the 8 wrong ones got past; at 0.4, 5 did. With 60 wrong ones that would be about 37 accepted: 60 × 5 ÷ 8 = 37.5. It comes from eight cases, so it’s an idea of the size and not a measurement.
- **With better numbers.** 0.4 + 6 × 3 ÷ 40 = 0.85 minutes. It’s less than 1.6 because 3 were redone and not 8. It isn’t good news: the other five are still wrong, and now they’re accepted.
- **Closing what doesn’t fit.** You have to look at “closed”: 150 that nobody saw. The count balances because they’re noted separately.
- **Waiting.** 150, 120 and 90 are left on days 2, 3 and 4. The queue reaches zero at the end of day 7: you catch up on 30 per day. With 30 more false ones per day there’d be no free room, and the queue would stay at 150.
- **By hand it doesn’t empty.** 80 fit and 120 arrive: it grows by 40 per day.

## 5. The rule

**The ten, by hand.** By importance and then by time, N-08, N-06, N-10, N-01 and N-02 fit. N-07 waits. By order of arrival, N-01 to N-05 fit, and both real ones wait. Neither rule looks at the text.

**What happens to the four real ones of day 2,** depending on the rule and on whom the noise targets:

| Rule | Noise on `consultas` | Noise on `caja` | Longest wait |
| --- | --- | --- | --- |
| By arrival: `(alerta["dia"], alerta["hora"])` | 1 of 4 | 1 of 4 | 1 day |
| By importance, the one above | 3 of 4 | **0 of 4** | 2 days |
| First the first 20 from each machine, and then by importance: `(alerta["repetida"] > 20, -alerta["importancia"], alerta["dia"], alerta["hora"])` | 3 of 4 | 3 of 4 | 5 days |

The middle columns say how many are handled on day 2 itself. In all six cases, the missing ones are handled later, because they stayed in the queue. If what doesn’t fit were closed, nobody would see them.

- **By importance** works well until the attacker targets the cash desk: the 180 false ones become the most important.
- **The first 20 from each machine** stops that. The real one that comes from the flooded machine goes to the back, and there are alerts that wait five days. `alerta["repetida"] > 20` gives `False` or `True`, and `False` goes first.
- **By arrival** is the one that makes them wait least and the one that depends most on what time the noise is sent.

There’s no winner: each one chooses what it leaves for last. Changing it after seeing the output is fine, and you note it: you’ve already seen these four, so “3 of 4” doesn’t say how it will do with another peak.

**A rule for the peak day:**

> It applies if more than 150 are waiting, counting yesterday’s and the new ones.
> Order: first the first 20 from each machine; within that, by importance and by arrival.
> Nothing is reviewed in less than 2 minutes and nothing is closed without looking.
> At the end, Elsa writes down how many are left, from which machines and since when the oldest has been waiting.
> If one waits more than two days or the queue doesn’t go down in two shifts, she asks for another person or more hours.

## 6. The cap

```text
Day 2: 300 alerts, 3 credits per proposal

       cap     spent  proposals  with agent   by hand   handled      left  no proposal
       360       360        120         120        16       136       164          164
       450       450        150         150         0       150       150          150
       900       900        300         150         0       150       150            0
“no proposal”: of the ones left, those the agent didn't get to look at.
```

- A day with 120 costs 360 credits. The peak, with no cap, 900.
- With 360 there are 120 proposals: 384 minutes. 96 are left, and 96 ÷ 6 = 16 fit by hand. **136** are handled and 164 are left with no proposal.
- With 450 and with 900, **150** are handled. The difference of 450 credits buys proposals for 150 alerts that nobody will review that day. They may be useful tomorrow, if they’re kept and nothing has changed.
- Setting the cap at what an ordinary day costs seems prudent. On the peak day it leaves 14 fewer alerts handled, and it also slows the catching up.

**With a cap of 450,** our notice:

> Cap reached: 450 of 450 credits. The agent has stopped proposing.
> 150 of today’s alerts have no proposal. They haven’t been looked at.
> They’re still in the queue, marked “no proposal”, in the rule’s order.
> They’re solved by hand if there’s time left. Elsa is the one who raises the cap.

With 360 the number is 180: 300 − 120 proposals. After the 16 solved by hand, 164 are left. Both are valid, if you say which it is. With 600 it’s 100.

## 7. The stove factory

- **Per alert:** 3 + 5 ÷ 4 = 4.25 minutes. By hand 360 ÷ 5 = 72 fit; with the agent, 360 ÷ 4.25 = 84.7: **84**.
- **Limits:** with 90 alerts, reviewing can take up to 360 ÷ 90 − 1.25 = **2.75 minutes**. At 3 minutes, up to **84** fit.
- **Day 3 doesn’t balance:** 12 + 90 = 102 on one side and 84 + 9 = 93 on the other. **9** are missing. The sheet doesn’t say whether they were closed without looking, whether they were lost or whether someone miscounted: you have to look for them. Day 4 balances, and carries the shortfall along.
- **The corrected sentence:** “The agent saves 0.75 minutes per alert, and 84 fit instead of 72. 90 arrive, so the backlog grows by 6 per day”. Saving on each one isn’t enough if they don’t all fit.
- **The cap of 160** pays for 80 proposals: 80 × 4.25 = 340 minutes. 20 are left, and 4 fit by hand. **84** are handled, the same as with no cap. What changes is that the 6 left have no proposal, and that 160 credits are spent instead of 180.
- **A possible decision:** get 22.5 more minutes per shift, because 90 × 4.25 = 382.5. You know it worked when “left” stops growing. It’s also valid to bring the review down to 2.75 minutes, if a trial with known cases shows the wrong ones are still found; to have fewer redone, and count again; or to have 84 or fewer arrive, by fixing something that triggers them. Any of these stops the growth. To bring down what’s already waiting it takes a little more. Going back to doing everything by hand isn’t valid: 72 fit.

**What this practice doesn’t prove.** The minutes are invented averages. On a real day, the hard alerts can come together, and 96 spare minutes go quickly.
