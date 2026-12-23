---
original: 2a9b05a0ec0d
---
# The cases first, then the rule (8 min)

## From the hypothesis to its parts

**Fictional case.** A rowing club keeps the logs of two sources in a single table: `cuentas` (accounts), where access cards are created, and `puerta` (door), the reader at the boathouse. Someone wrote this hypothesis:

> Someone creates a card and uses it straight away to get into the boathouse. You’d see a card being created and, up to 300 seconds later, an opening with that same card. The creation and the opening can fall in the same second. Cards created by the `carga-anual` (yearly load) service don’t count. If there’s no record of who created the card, it counts all the same.

A **detection rule** is that hypothesis written as a search that runs on its own and raises an alert when it finds something. It has five parts:

| Part | At the club |
| --- | --- |
| Which event is searched for | An opening of the boathouse |
| What had to happen nearby | A card being created |
| What joins them | The same card |
| Within what time limit | From 0 to 300 seconds later, with both edges included |
| What is excepted | Creations known to be by `carga-anual` |

## The cases, before writing anything

Before writing the rule it helps to decide what it has to do with concrete events. If the cases are written afterwards, it’s easy to copy what the rule already does, mistakes included.

These all start from the same thing: `ana` creates card 88 at 9:00:00.

| Case | What changes | Alert? | Why |
| --- | --- | --- | --- |
| 1 | 88 opens at 9:02:00 | Yes | It’s what is being searched for |
| 2 | It opens at 9:05:00 | Yes | That’s exactly 300 seconds, and the edge is included |
| 3 | It opens at 9:05:01 | No | One second too late |
| 4 | At 9:02:00, card 31 opens | No | It’s another card |
| 5 | 88 opened at 8:58:00 | No | It was before the card was created |
| 6 | `carga-anual` created the card | No | It’s the exception |
| 7 | The creation doesn’t say who did it | Yes | Nothing shows it’s the exception |

Notice two things.

**Each case that raises no alert changes only one thing.** If it were another card and it also opened an hour later, the rule would stay silent and you wouldn’t know which of the two conditions did it. One of them could be badly written without anyone noticing.

**The edge is tested on both sides.** Case 2 uncovers a rule that cuts off early. Case 3, one that cuts off late. A case at two minutes uncovers neither.

## Two ways of being wrong

A rule can raise an alert when it shouldn’t: that’s a **false positive**. Or it can stay silent when it should have raised one: a **false negative**. The first gets noticed, because someone receives the alert and complains. The second makes no noise. That’s why there’s more than one case that must raise an alert, and why they also cover the unusual: the edge and the missing piece of data.

There’s a third situation, which isn’t the rule’s: if the logs didn’t arrive, the rule stays silent without having looked at anything. Its silence only means something for the hours in which the source was sending.

> The club case is made up. The division into parts and the table are our own.
