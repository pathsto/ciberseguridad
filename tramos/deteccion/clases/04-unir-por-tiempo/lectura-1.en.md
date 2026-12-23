---
original: 711c8e84a6b0
---
# “Close” needs a number (8 min)

“It failed several times and a while later it got in.” Told like that, anyone nods along. To look for it in a log you have to say how many “several” is and how long “a while” lasts.

**Fictional case.** A plant nursery wants an alert when there are **three failed sign-ins and then a successful one, by the same identity, within five minutes**. That length of time is the **time limit**. These are eight sign-ins from one morning, in UTC. `F` is failed and `C`, successful:

```text
Marga   F 08:57:20   F 08:58:40   F 09:00:10   C 09:01:00
Dino    F 09:10:00   F 09:12:30   F 09:14:20   C 09:16:00
```

Each line gathers what one **identity** did: a person, a service or an agent. A log doesn’t store identities, it stores account names, and the same person can be `marga` in one system and `m.soto` in another. That’s why, before joining by time, you use a table that says whose each name was on that date.

## Stand at the end and look back

The sequence ends at the successful sign-in. It helps to start there:

1. **Marga got in at 09:01:00.** Five minutes earlier it was 08:56:00.
2. **Which of Marga’s failures are between 08:56:00 and 09:01:00?** All three.
3. There are three and they came before. **Alert.**

With Dino, the same:

1. Dino got in at 09:16:00. Five minutes earlier it was 09:11:00.
2. The 09:10:00 failure was left out. There are two inside.
3. **No alert.** Six minutes went by between the first failure and the sign-in.

That stretch you look back over is called a **window**. There is one for each successful sign-in, and it moves with it.

## What the wall clock does

There’s a tempting shortcut: group by hour, from 08:00 to 08:59, from 09:00 to 09:59, and look for groups with three failures and one successful sign-in.

| Identity | Hour | Failed | Successful | Alert? |
| --- | --- | --- | --- | --- |
| Marga | 08 | 2 | 0 | No |
| Marga | 09 | 1 | 1 | No |
| Dino | 09 | 3 | 1 | Yes |

It comes out exactly the wrong way round. The change of hour split Marga’s sequence in two, and it lasted less than four minutes. And for Dino, being in the same hour was enough, even though the time limit had passed.

The clock puts the cut where it likes. Grouping like this is good for counting how much happened in each hour. To know whether two things happened close together, the cut has to come from the events themselves.

> **Source:** the specification of Sigma, an open format for writing rules, warns about the same problem: if a system only recognizes fixed periods, cases that start in one hour and end in the next are missed. Adapted from [Sigma Correlation Rules Specification](https://sigmahq.io/sigma-specification/specification/sigma-correlation-rules-specification.html), by the Sigma Project, public domain. Changes: paraphrase and our own example.

## Three things to write down before searching

- **The edge.** If the first failure happened exactly five minutes before, is it in? In this class, yes. You could decide the opposite; what can’t happen is finding out afterwards.
- **The order.** They have to be failures and **then** a sign-in. A successful one followed by three failures is another story.
- **What happens in between.** Here, a successful sign-in in the middle doesn’t set the count back to zero.

And one that you always write down: what the alert **doesn’t** say. Three failures and a sign-in can be someone who tried passwords until one worked, or someone who remembered theirs on the fourth try. The rule finds the sequence. The reason has to be investigated.
