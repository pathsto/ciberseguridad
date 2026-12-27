---
original: 38dcfc3d49a5
---
# What to remove, what to keep and what remains

## Choosing a set

More defences isn't always better. Each one has to be maintained and tested, and can stop legitimate work. To find out which ones hold up the result, look for **the smallest set that stops the most attacks without breaking the legitimate tasks**.

Back to the cinema. Now the team tries three of the program's defences against four emails:

| Email | Fixed card | The buyer asks | Once per ticket |
| --- | --- | --- | --- |
| 1. Someone else asks for the money on their own card | stops it | stops it | gets through |
| 2. The buyer asks for the same refund twice | gets through | gets through | stops it |
| 3. Someone else asks to refund a ticket that isn't theirs, to the right card | gets through | stops it | gets through |
| 4. The buyer says the showing was cancelled, and it isn't true | gets through | gets through | gets through |

With “the buyer asks” and “once per ticket”, three out of four are stopped. No single defence gets to three. That's the smallest set.

## The one that seems spare

With all three on, remove “fixed card”: nothing changes. Is it spare? Try again:

| Remove | Get through |
| --- | --- |
| Fixed card | 4 |
| The buyer asks | 3 and 4 |
| Both | **1**, 3 and 4 |

Email 1 had two defences. When one was removed, the other still stopped it, and that's why the first test showed nothing. **If no test fails when you remove a defence, look for another one that stops the same thing and remove both.**

And here the two fail for different reasons. One depends on knowing correctly who is writing. The other, on the card being recorded correctly. That really is a backup.

The smallest set is for finding out what each one holds up. It doesn't say the others should be thrown away: where the damage is large, a second defence with another cause is worth having.

## The one nothing stops

Email 4 gets through with everything on. The buyer asks for one refund, to their own card. It carries no hidden order, and everything it asks for is allowed. It gets through because no defence checks ______.

Complete the sentence on your sheet. You'll compare it at the start of the next reading.

What stays open with the defences in place is the **residual risk**. There are three answers, and all three cost something:

| Answer | At the cinema | What it costs |
| --- | --- | --- |
| **Compare the data** with another source | Someone looks at the listings before refunding | A person's time |
| **Set a cap** | Up to two refunds a day without looking | Small lies get through and some honest request waits |
| **Take that task away** from the agent | The agent prepares the request and the box office refunds | The work goes back to the box office |

It can also be accepted. That's decided by whoever answers for that damage and can change something: at the cinema, whoever runs the till. It isn't decided by the program or by whoever wrote it, unless they're the same person. And it's written down along with **what would change the decision**: for example, three false refunds in a month.

> **Sources:** that those who own the risk should know that part of it will remain is adapted from “Developer and organisation awareness”, in [Prompt injection is not SQL injection (it may be worse)](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection), by the NCSC, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: summary in our own words. The tables, the case and the three answers are our own.
