---
original: 21b367c1fe9a
---
# What deserves to interrupt someone (8 min)

An alert is a message from a program to a person. It fixes nothing on its own: it’s useful if whoever receives it can decide something. And each one has a cost: it cuts into work, a meal or sleep. When too many arrive, people start to skim them, and the important one slips by among the rest.

Google’s book on running services proposes that an alert that interrupts should meet four conditions: it calls for urgency, there’s something to do, that response needs thinking, and the problem is new. If the response is always the same, it’s better to automate it. If it can wait until the morning, it goes on a to-do list.

The book talks about services that go down, and there the damage shows. In security, sometimes nobody complains while data is being copied or files are being changed. That’s why this class takes the book’s questions and adds another one: what’s at stake.

## Severity is a starting point

Almost every tool puts a number on each alert. In Suricata, a program that compares traffic with rules, the number usually comes from the class that the rule’s author gave it, and **1 is the highest**. That person doesn’t know what your server keeps, what was planned for today or whether the request worked. If the alert says `allowed`, Suricata didn’t stop the request; it doesn’t say what the server answered.

The number says “this kind of thing can be serious”. It doesn’t say “this, here and now, comes first”. For that you look at three things:

1. **What’s at stake.** Which host it is, what it keeps and whether what’s lost can be recovered.
2. **What evidence there is.** What other records show, besides the alert.
3. **What changes if it waits.** Is it still happening? Is there a time after which it gets worse?

With that, each alert ends up in one of three places:

| Decision | When |
| --- | --- |
| **Now** | The records show something that goes on, nothing planned explains it and waiting can make it worse |
| **Wait** | There’s an unanswered question, but no sign that waiting a few hours makes anything worse |
| **Close** | It’s over, a record explains it completely and there’s nothing left to do. You note down which one |

These are this class’s rules, not a standard’s. Another organization can use others. What doesn’t change is that they’re written before the first alert goes off.

## A solved case

**Fictional case.** At an umbrella factory it’s 17:20. There are two alerts and time for one:

| | Time | Severity | Alert |
| --- | --- | --- | --- |
| 1 | 17:02 | 1 | A host tries ports on `moldes` |
| 2 | 17:11 | 3 | Wrong passwords on `pedidos` |

Severity points to the first. Before following it, you look both up in the other files:

- **Alert 1.** The calendar says: “Tuesdays from 17:00 to 17:30, port inventory from `10.4.1.9`”. Today is Tuesday, the source is that host and the ports are the ones on the list. It was a planned test and leaves nothing pending. **You close it** and note down the calendar line.
- **Alert 2.** The `pedidos` log shows 60 failed attempts with the `ventas` account and, at 17:14, **one that got in**. Since then, that session has been downloading one invoice per second. Nothing in the calendar explains it. **It goes now**.

The severity wasn’t wrong: trying ports can be serious and mistyping a password happens every day. What decided it was what each alert didn’t carry.

Notice, too, what was **not** said. It isn’t proven that “they got in to steal”. We know there were 60 failures, one login and many downloads. Who is doing them gets found out later, and you don’t need to know it to act.

> **For reference only:** [Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/), by Rob Ewaschuk, in English: the conditions for interrupting a person. [Meta Keywords](https://docs.suricata.io/en/suricata-7.0.10/rules/meta.html), by Suricata, in English: a rule’s class and its priority. Paraphrased.
>
> **Source:** that incidents aren’t handled in order of arrival, and that priority considers the asset, the impact, the time and whether it can be recovered, comes from [SP 800-61r3](https://doi.org/10.6028/NIST.SP.800-61r3), RS.MA and RS.MA-03, by NIST, public domain in the United States. Changes: summary; the three decisions and the case are our own.
