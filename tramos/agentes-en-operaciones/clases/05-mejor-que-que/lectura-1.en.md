---
original: 16b514da770c
---
# The 90% that finds nothing

## What it’s compared with

An **agent** is a program where a language model chooses the steps: it asks to read something, looks at what came back and uses that to decide what to ask for next. In this class it helps a person decide, for each security alert, whether to **close** it or **escalate** it, that is, pass it on to a longer investigation.

“The agent got 9 out of 10 right” doesn’t say whether it helps. What’s missing is something to compare it with. That’s the **baseline**: the result of the other ways of doing the same thing. It’s worth having at least three:

- **doing nothing**, which here is closing everything;
- **something simple**, such as a fixed rule;
- **what’s done today**, which is usually a person alone.

The comparison counts if they all decide **the same alerts** and are marked against **the same answer**, found out separately. If the agent saw November’s and the person October’s, the difference may come from the month.

## A worked case

Fictional case. A wooden boatyard has 50 alerts. After investigating them all, it’s known that 5 were a problem. A fixed rule escalates the ones that add up the most points.

| | Right | Missed | Found | Needless |
| --- | --- | --- | --- | --- |
| Close everything | 45 out of 50, 90% | 5 | 0 | 0 |
| Fixed rule | 41 out of 50, 82% | 1 | 4 | 8 |

- **Missed:** there was a problem and it was closed.
- **Found:** there was a problem and it was escalated.
- **Needless:** there was nothing and it was escalated anyway.
- **Right:** a problem escalated, or an alert without a problem closed. For the rule, 4 + 37 = 41.

Closing everything has more right decisions and is useless. It wins because almost all the alerts are harmless: it gets those 45 right without looking at any. **When problems are few, counting right decisions rewards whoever doesn’t look for them.**

That’s why the two mistakes are counted separately. They aren’t worth the same: a needless one spends minutes, and a missed one can stay inside for months. And there’s one sum that always has to balance: missed plus found gives the total number of problems.

## What kind of problem

The missed ones aren’t all the same either. For the boatyard, missing a printer warning isn’t the same as missing a change to the account where it gets paid. A total of “1 missed” doesn’t say which. They’re counted **by type of alert**.

## The criterion, before looking

With four ways and three numbers for each, you can always find a count where the one you already liked wins. You avoid that by writing three lines beforehand:

1. how many missed problems are accepted, at most;
2. which type none are accepted from;
3. how many needless escalations can be handled.

The boatyard wrote: “up to 1 missed, none from payments and up to 10 needless”. The fixed rule meets the numbers, and what type the one it missed was is still to be checked. Another place can write other numbers and be right. What doesn’t count is changing them after seeing who won.

Before the check, cover the table and work out how many right decisions closing everything would have if there were 2 problems in 50.

> **Source:** comparing the ways on the same alerts, and separating what share of the attacks was escalated, relies on §4 of [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/abs/2612.08243), by Tsegai and Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation and summary. The case, the counts and the three-line criterion are our own.
