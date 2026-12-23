---
original: 291c3dd87e5b
---
# What’s certain, what’s possible and what hasn’t arrived (9 min)

A rule that can only answer “alert” or “no alert” forces you to make things up when the log isn’t enough. There are three situations where that happens.

## Repeated lines and ties

In the `eventos` (events) table this stage uses, the `repite` column marks a line that is the same as an earlier one from the same source: it holds the `id` of the first. It may be a batch that was sent twice, or two identical events in the same second. The log doesn’t let you know which.

Something similar happens with ties. If a failure and the successful sign-in have the same time, down to the second, you don’t know which came first. The order they appear in the table doesn’t tell you.

The way out is to count twice:

- **Certain failures:** with no `repite`, and at least one second before the successful sign-in.
- **Possible failures:** all the ones in the window, including the repeated and the tied ones.

Back to the nursery’s rule, three failures in five minutes:

| Certain | Possible | Result |
| --- | --- | --- |
| 3 or more | — | **alert** (`avisa`) |
| fewer than 3 | 3 or more | **doubtful** (`dudoso`): it goes on a separate list |
| fewer than 3 | fewer than 3 | **no** |

In SQL these are two windows. The one for the possible failures ends at `CURRENT ROW`, which brings the ties along. The one for the certain failures ends one second earlier, and its `FILTER` also asks for `repite IS NULL`:

```sql
RANGE BETWEEN 300 PRECEDING AND 1 PRECEDING
```

A doubtful case isn’t a weak alert. It says that the log isn’t enough, and what you’d have to find out.

## Two times in each row

`hora` says when something happened. `hora_llegada` (arrival time) says when the system that keeps the logs received it. They almost always differ by seconds. If a machine loses its connection, it can be hours.

The window is measured with `hora`, because the question is what happened close to what. Measuring it with `hora_llegada` puts together what **travelled** together: a machine that was offline for a day delivers everything in the same second.

`hora_llegada` answers another question: **what was known at each moment**. With `WHERE hora_llegada <= '2026-11-18T15:10:00Z'` you see the table as it was at 15:10. A rule that gave no alert at that time can give one later, without anyone touching it. That’s why a “no alert” carries the time you looked.

## Choosing the time limit

No time limit is free:

| If the time limit is… | What you gain | What you lose |
| --- | --- | --- |
| Shorter | Fewer alerts for people who make a mistake every so often | Whoever tries a password now and then, in no hurry |
| Longer | Slower sequences show up | Attention: it also gathers failures that have nothing to do with each other |

Someone who knows the time limit can wait. That doesn’t make the rule useless: you have to write next to it what it doesn’t see.

## Close doesn’t mean because of

**Fictional case.** At the nursery, the watering turns off every day at 06:00:00. Today, at 06:00:03, Dino’s sign-in to the computer at the entrance failed. Did the watering cause it?

Three seconds catch the eye and prove nothing. You have to look for a piece of data that speaks about the relationship: whether the failure has its own cause written down, whether that cause is earlier than the watering, whether the two things share a machine. If the original line says that Dino’s account has been suspended since yesterday, the watering isn’t needed in the explanation.

## To decide without help

**Fictional case.** Another morning at the nursery, with the same rule: three failures and then a successful sign-in, within five minutes. Everything arrived right away, except where noted.

```text
id   hora      identidad  resultado  repite  note
w1   07:30:00  Marga      fallo
w2   07:31:10  Marga      fallo
w3   07:31:10  Marga      fallo      w2
w4   07:33:00  Marga      fallo              arrived at 08:20:00
w5   07:34:00  Marga      éxito
```

What did the rule answer at 07:40? And at 08:30? Write it down with both counts, before the check. The answer is at the end of the practice solution.

## To take away

- “Close” is written with a number, an edge and an order, before looking at the data.
- The window comes from each event. The change of hour on the clock has no reason to cut anything.
- If reaching the number takes a repeated line or a tie, the case is left doubtful.
- A “no alert” holds for what had arrived up to that moment, and with that time limit.
