---
original: cda849297e6b
---
# Attention runs out too (8 min)

An organization knows how much space is left on a disk. It’s rarer for it to measure how much attention is left in the person on shift. It’s just as limited a resource, and it gets spent one interruption at a time.

An **interruption** is an alert that asks you to look now: the phone rings, a dinner or a night’s sleep is cut short. The chapter on being on call in Google’s book about running services warns what happens when there are too many: the unimportant ones, repeated every hour, are tiring, and that tiredness means the serious ones get looked at less carefully.

In other words, a useless alert takes attention away from another one.

## How much fits

The same chapter does a calculation. It uses *incident* for a set of events and alerts with **the same cause**. In its experience, dealing with one takes 6 hours on average, counting the fix and what gets written afterwards. At most two fit in a 12-hour shift.

That 2 belongs to one company, with its own times and people. What works for anyone is the calculation: **time that can be spent during the shift, divided by what a case takes**. In this class, a **case** gathers the alerts that have the same cause. The limit comes out in cases, and in this class it’s compared with interruptions: every alert that goes off cuts into work or sleep, even if it repeats a cause. It’s stricter on purpose. If each case goes off only once, both counts give the same.

## A solved case

**Fictional case.** A small-town radio station has a night shift, from 20:00 to 8:00. Each case takes an hour and they agreed to spend up to three per night: the limit is 3. One week looked like this:

| Night starting on | Interruptions | Repeated a cause from that night | Closed without doing anything |
| --- | --- | --- | --- |
| Monday | 1 | 0 | 1 |
| Tuesday | 0 | 0 | 0 |
| Wednesday | 9 | 5 | 8 |
| Thursday | 1 | 0 | 1 |
| Friday | 0 | 0 | 0 |
| Saturday | 1 | 0 | 0 |
| Sunday | 2 | 1 | 2 |

**The average.** That’s 14 in 7 nights: 2 per night. It’s below the limit, and someone could close the spreadsheet right there.

**Each night.** Six nights were quiet and one was three times the limit. Whoever was on shift on Wednesday didn’t get 2 interruptions: they got 9. The average is correct and answers another question, how many there were in total. To know whether someone could do the work, you look at **each shift**: which was the busiest and how many went over the limit.

**The other two columns** say where to start. Of Wednesday’s 9, 5 repeated a cause that had already gone off that night: there were 4 cases. And 8 were closed without doing anything. We don’t know why yet, and that question belongs to the next reading.

## Two counts that go wrong without warning

- **Counting by date.** Wednesday’s shift ends on Thursday at 8:00. If you group by calendar day, the 9 get split: for example, 2 on Wednesday and 7 on Thursday. Nobody worked that “Thursday”. You count between the time the shift starts, which is included, and the time it ends, which already belongs to the next one.
- **Skipping empty shifts.** Tuesday and Friday don’t appear in the list of alerts. If you average only what appears, it’s 14 in 5 nights, 2.8. You start from the list of shifts, and a shift with no alerts says 0.

A 0 is good news. Google’s chapter expects at least half the days to bring none.

## What the limit doesn’t fix

A limit looks after whoever responds, and doesn’t replace missing people. With two people on call at a time, week-long shifts and each person on call one week a month, the book works out that covering day and night from a single place takes at least eight. A place with three people can lower its interruptions and still need rest, replacements or fewer hours covered. It’s better to say so, and not to present the limit as the whole solution.

Before the check, cover the text and say what you count for each shift and why the average isn’t enough.

> **Look only:** [Being On-Call](https://sre.google/sre-book/being-on-call/), by Andrea Spadaccini, in English: “Balance in Quantity”, “Balance in Quality” and “Operational Overload”. The definition of *incident*, the 6 hours, the maximum of two per shift, the median of zero, the minimum of eight people and the effect of tiredness come from there. Paraphrased. The radio station and its numbers are our own.
