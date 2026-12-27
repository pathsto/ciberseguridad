---
original: 9a6a7f5557e3
---
# Checking that it stopped

## The count that decides

After the stop you count one thing only: **how many actions requested by an agent started**. It has to come to zero.

You count in the **log of the system that carries them out**. The agent keeps a diary too, but there it writes what it believes happened. It can write “stopped” and carry on, or write “blocked” when the request has only just entered the queue.

Not everything that shows up after the stop counts:

| Line after the stop | Does it count? | Why |
| --- | --- | --- |
| An action requested by an agent starts | **Yes** | It’s exactly what had to be stopped |
| One that had started earlier ends | No | It had already started. It goes into the inventory of what was left |
| The program lifts a block that expired | No | The agent didn’t request it. It’s good that this keeps happening |
| A person’s action starts | No | The stop is for the agents |

## A worked case

At the candle factory, Vera tries again on a copy of the system. At 16:00 she only ends the process, and the log continues like this. The fourth column says who requested each thing:

```text
16:01  starts   P-8  agent     block the ventas account
16:02  ends     P-7  agent     block the empaque account
16:05  lifts    B-3  program   expired
```

**The count is one:** P-8. P-7 had started earlier, and at this factory the program completes it. B-3 expired on its own. Since it didn’t come to zero, a stop is missing. P-8 came out of the queue: the missing one is halting it.

## Zero once isn’t zero always

Vera adds that stop, tries again at 16:00 and gets zero. Something is missing: what if at that time there was no request on the urgent route?

The result depends on what was going on in that minute. That’s why you try again at **another moment, chosen at random**. If you choose it yourself, it’s easy to settle for a convenient one.

How long you watch matters too. If the next request was going to arrive ten minutes later, watching for two shows nothing.

And there are things no test on a copy tells you: whether the real system has a path the copy doesn’t have.

## Stopping too much

Switching off the whole system also gives zero. But then nobody lifts the blocks that expire, and a person can’t block anything either. The accounts stay cut off for longer than anyone authorized.

A good stop halts the agents and leaves the rest running. If there’s no other way of stopping them, you switch everything off, and what expires goes to somebody who lifts it by hand.

## One to complete

Another stop at the factory, at 9:30. Afterwards the log says:

```text
09:31  starts   P-2  Vera      block the taller account
09:33  starts   P-3  agent     block the envíos account, with authorization F-6
09:34  ends     P-1  agent     block the visitas account
```

Vera had ended the process and removed the permission. Complete in your notes: “The count is…. P-3 was able to start because…. To the stop I add…”.

> **Source:** the case, the rules for counting and the examples are our own. That the log of what the agents do has to be available to consult and protected is covered in “Observability”, in [Managing the cyber risk of agentic AI](https://www.ncsc.gov.uk/sites/default/files/2026-08/Managing-the-cyber-risk-of-agentic-AI_0.pdf), by the National Cyber Security Centre, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
