---
original: 5fdc0aa50e3d
---
# It appears, it does not appear or it cannot be seen (8 min)

A search ends in one of three ways. The last two give **zero rows** and mean very different things.

| Answer | When you can write it |
| --- | --- |
| **It appears** | There is at least one row like the one you said you would see |
| **It does not appear** | There is none, and the source records that action and was complete on every machine and over the whole period. If a stretch is missing, it holds only for the rest, and you say so |
| **It cannot be seen** | No source records that action |

## Two questions before believing the zero

**1. Does the source record that action?** A log of changes doesn’t record reads. That there’s no read in it says nothing: there wouldn’t be one either if everyone read all day long. You answer this with the **source’s card**, which says what it keeps and what it doesn’t.

**2. Was the source working?** In this stage, each source on each machine sends one **signal** per hour, even when nothing happens. It’s kept as one more row, with `accion` “señal” (signal). If they are all there, there was a log. If one is missing, there is no data for that time.

Counting them is quick. With two machines and a period of three days there should be 2 × 3 × 24 = 144. If you count 144, the source is complete. If you count 139, five hours are missing, and you have to find out which.

It has a limit. The signal says that the source was working **at that time**. A ten-minute failure between two signals goes unnoticed.

## If a part is missing

The answer splits in two: “it does not appear” where there is a log, and “it can’t be known” in the gap. Both go with their dates. What doesn’t work is stretching “it does not appear” over the gap, or throwing out everything else because a while is missing. On the practice card you write that as `no aparece`, with the missing stretch in `huecos`. “It cannot be seen” is kept for when no source records the action.

A gap matters if it’s **from the source, the machine and the period** you’re searching. One in another source doesn’t change your answer.

## And if the query is what’s failing?

Zero rows is also what a badly written query gives: `'nadai'` instead of `'nadia'`, or a machine that doesn’t exist. It doesn’t report any error.

You rule that out with a **control test**: making the same query find something you know is there. For example, running it over a longer period that includes a known login by that account. If it brings it back, it can recognize it. If it doesn’t, what needs fixing is the query.

## To complete

**Fictional case.** The astronomy club searches for whether the account of Omar, who left the club, moved the telescope between 3 and 9 August. The query gives zero rows. `control`’s card says that it records every movement. Of that week’s 168 signals, all 168 are there.

The control test is missing. Omar used the telescope for the last time on 20 July. Write down what you would change in the query to do it and what should come out.

Then complete the answer: “No movement by the account `omar` appears in the `control` log of `cupula`, between … and …, with … signals out of …”. The answer is at the end of the practice solution.

## The rule

**Every “it does not appear” says where and between which dates you searched.** Without that, whoever reads it understands “it didn’t happen”, and that’s a different sentence.

> **Source:** the case, the table and the rule are our own. The idea of watching that a log keeps arriving is in step D of [Introduction to logging for security purposes](https://www.ncsc.gov.uk/guidance/introduction-logging-security-purposes), from the United Kingdom’s National Cyber Security Centre, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: paraphrase and our own example.
