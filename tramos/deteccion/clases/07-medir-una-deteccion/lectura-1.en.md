---
original: ee25503cd98f
---
# The same hit rate, another day (8 min)

A detection rule raises an alert when it sees something that could be a problem. Before it’s used, it’s tested: it’s given events whose answer is already known, and you count how often it’s right. That result is true. What tends to go wrong is carrying it as it stands into everyday work.

## Two different questions

You can do two sums with a rule’s alerts, and both sound like “how often it’s right”:

- **Precision**: of the alerts it raised, how many were true? You divide by the **alerts**.
- **Sensitivity** (*recall*): of the problems there were, how many raised an alert? You divide by the **problems**.

The top number is the same in both: the problems with an alert. The bottom one changes.

The names bring two mix-ups. Sensitivity goes by *recall* in most texts about alerts. And “precision”, when people talk about estimates, means something else: how much the number would change with another sample. Here it’s always the share of alerts that were true.

> **For reference only:** the two definitions, applied to alerts, in “Alerting Considerations”, from [The Site Reliability Workbook, chapter 5](https://sre.google/workbook/alerting-on-slos/). Paraphrase.

## A worked case

**Fictional case.** A rowing club keeps its members’ details. A rule raises an alert when someone seems to be taking the list without permission. It’s tested with 50 downloads without permission and 50 normal ones:

| | With an alert | Without an alert |
| --- | --- | --- |
| Without permission | 45 | 5 |
| Normal | 1 | 49 |

- **Sensitivity:** 45 out of 50, 90%.
- **Alerts by mistake:** 1 out of 50 normal ones, 2%.
- **Precision:** there were 45 + 1 = 46 alerts, and 45 were true. That’s 98%.

Now the rule starts watching an ordinary day, with 5,000 events and 2 downloads without permission. If it behaves as it did in the test:

1. **The problems.** It raises an alert on 90% of 2: 1.8 are expected.
2. **What’s normal.** That leaves 4,998 events. It raises an alert by mistake on 2%: almost 100.
3. **The alerts.** 1.8 + 100 makes about 102.
4. **The precision.** 1.8 out of 102: fewer than 2 in every 100.

The rule is the same and it makes mistakes just as rarely. What changed is the **base rate**: what share of the events is a problem, before looking at any alert. In the test it was half. On an ordinary day, 2 in 5,000.

## Who chose that 98%

This is the same rule with different numbers of problems in 5,000 events:

| Problems | True alerts | Alerts by mistake | Precision |
| --- | --- | --- | --- |
| 500 | 450 | 90 | 83% |
| 50 | 45 | 99 | 31% |
| 2 | 1.8 | 100 | 2% |

The precision of the test depends on how many cases of each kind the person who built it put in. With half and half, almost any reasonable rule looks good. That’s why it can’t be announced as if it were the everyday one.

Sensitivity and the share of alerts by mistake carry over better, because each is measured within a single group. But they also assume something: that the cases in the test **are like** the ones that will arrive. If the 50 downloads without permission were all alike, that 90% is about that form and no other.

## To take away from this block

You take two numbers from the test, not one: on how many problems it raises an alert and on how many normal events it makes a mistake. With them and the base rate of the place you work out what to expect. The real precision is measured later, with the real alerts. That’s the next block.

> **Source:** that precision and sensitivity share the top number and differ in the bottom one is adapted from [Precisión y exhaustividad](https://es.wikipedia.org/w/index.php?title=Precisi%C3%B3n_y_exhaustividad&oldid=165808233), by Wikipedia contributors, in Spanish, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary and application to alerts. The club and its numbers are our own.
