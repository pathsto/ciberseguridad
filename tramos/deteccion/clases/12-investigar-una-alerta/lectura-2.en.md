---
original: 4e37bc11c1c8
---
# The next query is the one that separates best (8 min)

With the explanations written down, you can query anything. There isn’t time for everything, so you have to choose. The question isn’t “what is still unknown?” but **“which answer would be different depending on which one is true?”**.

## Predict before you run it

**Fictional case.** At a radio station, the account `mesa` deleted 25 recordings on Tuesday. There are three explanations:

- **R1.** The scheduled cleanup, which runs at night on `servidor` and deletes whatever is more than a year old.
- **R2.** Someone on the team got the folder wrong, working on `estudio`.
- **R3.** Another person used `mesa`’s password from another computer.

Before running each query, you write down what it would give in each case:

| Query | If it is R1 | If it is R2 | If it is R3 | Different answers |
| --- | --- | --- | --- | --- |
| a. How many did `mesa` delete this month? | 25 or more | 25 or more | 25 or more | 1 |
| b. Were they more than a year old? | all | any | any | 2 |
| c. Which machine were they deleted from? | `servidor` | `estudio` | another | … |

Query **a** sounds useful and changes nothing: it gives the same in all three cases. Query **b** sets R1 apart from the rest.

**To complete:** what number goes in the last cell, and which one would you run first? Write the reason in one sentence. The answer is at the end of the solution to the practice.

If two queries separate equally well, the first to go is the one that looks at something that can be lost, such as a log that is deleted after a few days. After that, the cheapest.

## If the answer wasn’t in the table

Sometimes something comes up that no explanation expected. For example, that the recordings were deleted from `servidor`, at 11 in the morning. It isn’t the cleanup, which runs at night, and it isn’t `estudio`.

You don’t force the answer to fit. An explanation is missing: maybe someone ran the cleanup by hand. You add a column, write down when and why, and go back over the rows that were already there.

## Writing down each query

Each query leaves a line in the **investigation log**: what time it was run, what was queried and what it gave.

```text
time                  query                                              rows
2026-06-10T14:05:11Z  logins by mesa to estudio, 9 June, 0 to 24 UTC    3
2026-06-10T14:09:40Z  runs of the cleanup, 9 June, 0 to 24 UTC          0
```

It is good for three things:

- **repeating it.** Another person, or you in a month, can run the same thing and compare;
- **not cheating by accident.** If you ran eight queries and only mention the two you liked, it shows;
- **showing what gave nothing.** A search with zero rows is also a result, and it is easy to forget.

“I checked the cleanup and there was nothing” is no use: it doesn’t say where, or between which hours.

The British cyber security centre, the NCSC, asks for what is done when reviewing an alert or investigating an incident to be recorded. It gives a practical reason: checking later that no alerts were closed without a good reason.

> **Source:** recording the actions taken when triaging an alert, from “Triage quality”, in [Incidents (Incident Management)](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/incidents), by the UK National Cyber Security Centre, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: paraphrase. Looking for the evidence that separates most is from Heuer’s step 3 (reference only, in the previous reading). The radio station, the count of different answers and the investigation log format are this class’s own.
