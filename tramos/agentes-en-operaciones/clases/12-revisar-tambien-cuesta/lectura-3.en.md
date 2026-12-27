---
original: 15a4982f5e2c
---
# The day too many arrive

To compare with your notes from reading 2: 2 + 8 ÷ 8 = 3 minutes per alert; 80 fit; with 60 per day, reviewing can take up to 4 − 1 = 3 minutes. Yesterday’s count gives 105 on one side and 100 on the other: 5 are missing, and you have to look for what happened to them.

## A peak can be caused

A peak day can come from a fault or from a special date. Someone can also set it up: they send hundreds of requests that trigger unimportant alerts, and meanwhile do something else that triggers just one. They don’t need to fool anyone. It’s enough for that one to land where nobody gets to look.

That’s why what to do with what doesn’t fit is decided **before** the peak, and written down.

## Three ways out

| Way out | What you gain | What you pay |
| --- | --- | --- |
| **Review faster** | They all get through | Fewer mistakes are seen. And since fewer are redone, the minutes look even better: the number improves just when the control gets worse |
| **Close what doesn’t fit** | There’s no queue | Nobody looks at those, today or later. If there was a real one, it was closed |
| **Leave it waiting** | Nothing is lost from sight | There’s a delay, and someone has to say how long |

The first isn’t always ruled out: maybe reviewing was taking longer than it needed. You test it with proposals whose result is already known, counting how many wrong ones are found with each time.

The third works if what’s waiting is **in plain view** and in an order that isn’t argued about that day.

## A rule the attacker doesn’t write

An order comes from a **fixed rule**: with the same data, it always gives the same. What matters is where that data comes from:

- **The organization sets it:** how important each machine is in the inventory.
- **The system records it, but the attacker can shift it:** what time the alert arrived and how many that machine has had that night. They don’t write those numbers, but they choose when to send and how much.
- **The sender writes it:** the text of a form, an account name. If the rule says “first whatever says urgent”, the attacker writes “urgent”.

No rule handles everything first. Ordering by importance leaves for later a real alert on a machine that matters little. Ordering by arrival leaves for later what arrived behind the noise. The attacker can’t change how important a machine is, but they can choose **which one to send the noise to, when and how much**. You choose the rule knowing what it leaves for last, and you look at how long the one that waits longest ends up waiting.

## A spending limit, and what’s seen when it’s reached

If each proposal is paid for, a peak is paid for too. OWASP’s agent security guide calls the attack that makes you overspend *Denial of Wallet*, and recommends setting token and cost limits. When the limit is reached, the agent stops proposing. The alerts are still there.

The danger is cutting off in silence: an alert with no proposal can be mistaken for one with nothing to report. When the limit is reached, it has to be visible **how many were left with no proposal, which ones they are and who can raise it**. Those are solved by hand, and fewer fit by hand.

## To decide with no help

Fictional case. At a broom factory 100 alerts fit per shift with the agent and 70 arrive per day. One day there were 40 waiting and 240 arrived. Nobody closed anything without looking. Note down:

- **a)** how many are handled that day and how many are left;
- **b)** how many ordinary days it takes until none are left waiting;
- **c)** someone proposes closing the 100 oldest to bring the queue down. Where do they go in the count, and what’s lost?
- **d)** the spending limit is enough for 150 proposals per day, and the 40 that were waiting already had theirs. What does the screen have to show that day?

## To take away

- Each alert with an agent takes the review plus its share of the redoing. The shift says whether they fit.
- There are two limits: how long reviewing can take and how many can arrive. They’re compared with each day, not with the average.
- What doesn’t fit stays in plain view, in a fixed order that doesn’t depend on what the sender of the alert writes.
- Every day the count balances: waiting + came in = handled + closed without looking + left.

> **Source:** *Denial of Wallet*, and setting token, cost and retry limits, adapted from the introduction and from “Do's and Don'ts” in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and application to an alert queue. What to show when the limit is reached, the three ways out and the case are our own.
