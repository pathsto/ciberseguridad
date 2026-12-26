---
original: 98e565372cdd
---
# When you can say “before” (9 min)

At the planetarium, two people came in more or less when the projector went off. These are the times, already corrected:

```text
P1  puerta   21:00:50 ±4  Delia leaves
P2  puerta   21:03:11 ±4  Hugo comes in
P3  puerta   21:03:13 ±4  Nora comes in
C1  consola  21:03:15 ±3  the turno account switches off the projector
```

The list is sorted. A list always is: some row has to go on top. That does not mean the order is known.

## Two different clocks: see whether the margins touch

P2 happened between 21:03:07 and 21:03:15. C1, between 21:03:12 and 21:03:18.

```text
P2  Hugo comes in   21:03:07 |--------| 21:03:15
C1  it goes off          21:03:12 |------| 21:03:18
```

There is a stretch that belongs to both. Hugo may have come in before or after it went off, and the times do not say. You do not need to draw it every time:

> **If the distance is less than or equal to the sum of the margins, the order is in doubt.**

| Pair | Distance | Sum of margins | Is the order known? |
| --- | --- | --- | --- |
| P1 and C1 | 145 s | 7 s | Yes: Delia left first |
| P2 and C1 | 4 s | 7 s | No |
| P3 and C1 | 2 s | 7 s | No |

When the distance is **equal** to the sum, the margins touch at one point and the two things may have happened at once. That is why that edge is also doubt.

## The same clock: the error is the same

P2 and P3 are 2 seconds apart, and their margins add up to 8. By the rule above they would be in doubt. But **the same clock** recorded them. If it was 203 seconds fast when Hugo came in, it was also 203 fast when Nora did: both times shift together. Hugo came in first.

> **Two events from the same clock, with different times and no adjustment in between, keep their order.**

What counts is the **clock**, not the file. Two logs written by the same computer share the error. If someone set the clock right between the two events, the marks can no longer be compared just like that: first you correct each one with the error that held at its moment.

## Doubts do not chain

A is at 10:00:00, B at 10:00:05 and C at 10:00:10. They are three clocks, all with ±3. A and B are in doubt, because 5 is less than 6. So are B and C. And A with C? They are 10 seconds apart: A came first, for certain. Each pair is looked at on its own.

## What logic puts in order

Sometimes the clocks are not enough and something else is. For a server to hand over a file, someone had to ask for it: the request comes first, even if the corrected times say the opposite by one second.

That order is useful, and you have to say where it comes from. It is written as a **deduction**, with its reason. The list of pairs in doubt says only what the clocks allow.

## To complete

Later that night two more things happened. The door’s clock was set right when it showed 21:30:00. From then on it is 0 seconds ahead, with ±1.

```text
P4  puerta   marked 22:04:58  Delia comes in
C2  consola  marked 22:04:20  the turno account deletes the report on the show
```

Complete it on paper, before the check:

- P4, corrected: ______ ± ___. I used the row for ______ because ______.
- C2, corrected: ______ ± ___.
- Distance: ___. Sum of margins: ___.
- Can you say which came first? ______

The answer is at the end of the practice solution.

> **Source:** the two rules are our own and come from the sum with intervals. That with logs from several machines the apparent order can be false, from “Inconsistent Timestamps”, §2.3.1 of [SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf), by NIST, public domain in the United States.
