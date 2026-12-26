---
original: fc3ea6971b6d
---
# A written criterion for ordering (8 min)

Once the cases are built, someone has to decide which one goes first. NIST’s guide for responding to incidents says they shouldn’t be handled in order of arrival, because there aren’t enough resources for everything. It proposes deciding with risk factors: how important the machine is, what the impact is, whether it can be recovered.

## Why not use the tool’s severity

Each tool assigns severity with its own scale and its own reasons. One marks “high” what another marks “2”. And none of them knows what your machine holds or what was planned for today. It’s useful as a piece of data, not as an order.

## Three factors and their weights

Each factor is worth 3, 2 or 1:

| Factor | 3 | 2 | 1 |
| --- | --- | --- | --- |
| **Importance:** what is at stake | high | medium | low |
| **Evidence:** how firm it is | two sources | one source | hint |
| **Waiting:** whether waiting makes things worse | now | today | same |

- **Two sources** are two different logs that show what is worrying. A **hint** may point to a problem, but doesn’t show it: a wrong password, or an address that appears on a list. Twelve alerts from the same rule are still one source speaking twelve times.
- **Now** means it’s still going on and gets worse all the time. **Today**, that there’s a known hour after which it’s worse.

The **weight** says how much each factor counts. The score is the sum of weight times value, and the highest goes first.

## A worked example

**Fictional case.** At the bird observatory they chose these weights: importance 2, evidence 1, waiting 2. `veleta` is a machine that measures the wind.

| Case | Severity | Alerts | Importance | Evidence | Waiting | Sum | Score |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B1, fichas | medium | 3 | high | two sources | now | 2×3 + 1×3 + 2×3 | 15 |
| B5, camara | low | 1 | **no data** | one source | same | 2×3 + 1×2 + 2×1 | 10? |
| B2, fichas | medium | 1 | high | hint | same | 2×3 + 1×1 + 2×1 | 9 |
| V1, veleta | high | 25 | low | hint | same | 2×1 + 1×1 + 2×1 | 5 |

V1 has the highest severity and 25 alerts, and it goes last. The number of alerts isn’t part of the sum: it measures how much a rule insists, not how much harm there is.

Case B6 is missing: high importance, one source, and at 12:00 the copy that holds those records gets overwritten. Do the sum before going on.

## When a value is missing

`camara` isn’t in the inventory. That it’s missing doesn’t mean it matters little. If it counted as 1, the machines nobody wrote down would always end up last, and they’re the ones you know least about.

In this example it counts as 3, and the score carries a question mark. There’s another reasonable option: counting it as 2. What you don’t do is treat it as the lowest value, or hide that it’s missing.

Counting it high has a cost: if many values are missing, everything goes up. That’s why the mark is also a task: finding out that value may take less time than investigating the case.

## When the calendar explains it

A case that the calendar explains **in full** goes after the others. It doesn’t close itself: first someone compares the time, the machine and the amount. If a single alert in the case is left unexplained, the case isn’t planned, even if the other five are.

> **Source:** not handling incidents in order of arrival, using risk factors and the examples of factors come from RS.MA, R1, R2 and N2, in [SP 800-61r3](https://doi.org/10.6028/NIST.SP.800-61r3); that each tool uses different scales and reasons, from §5.2.2 of [SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf). Both are from NIST, public domain in the United States. Changes: summary. The three factors with their values, the weights and the case are our own.
