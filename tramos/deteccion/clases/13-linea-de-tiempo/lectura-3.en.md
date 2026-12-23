---
original: bd49465e44e6
---
# Fact, deduction and gap (9 min)

With the times in order, the case still has to be told. That is where assumptions slip in, because a story wants one thing to lead to the next. To make it clear what each thing is, each row is split in three:

| | What goes there | At the planetarium, C1 |
| --- | --- | --- |
| **Fact** | What the log says, and nothing else | The `turno` account switched off the projector from the console |
| **Deduced** | What you add, with the reason | Someone was in the hall: the console does not accept connections from outside |
| **Gap** | What is missing and what would tell | Four people use `turno`, and nobody writes down when |

A quick test for the fact: if to claim it you need **another** log or something you already knew about the place, it is a deduction.

Some words bring in a deduction without warning. “After” claims an order: check whether the clocks give it. “So”, “that is why” and “took the chance to” also claim a reason. That Hugo came in before it went off, if it were known, would not say that he switched it off.

## How far the case goes

NIST’s guide to incident response asks, in RS.AN-03, to determine the sequence of what happened and **which assets and resources were involved in each event**. For that you have to set edges: the first trace, the last one and a list of what was touched. With three words:

- **Certain:** an event shows it within the case. Deducing it is not enough.
- **Maybe:** no event shows it, and there is a gap **with a name** that leaves it open: “the log from that door did not arrive”.
- **Out:** no event shows it and no known gap leaves it open.

“Maybe” without a gap next to it is a loose suspicion. And leaving something in “out” does not declare it innocent: it says that today nothing ties it to the case.

## When a record arrives late

A timeline gets corrected. The response guide from CISA, the United States cybersecurity agency, asks to keep it updated with each finding. When you correct it, what it said before **is not erased**. You write:

| What | Before | Now | Because of | Known from |
| --- | --- | --- | --- | --- |
| The row that changes | What was believed | What is believed | The event that changed it | When that event arrived |

The last column avoids an unfair argument. If on Monday someone decided something with what there was, on Wednesday it has to be possible to see that the data was not there. Notice that they are two different times: when it **happened** and from when it was **known**.

A late record is treated like the rest. It has its clock, its error and its margin. It is easy to forget, precisely because it looks like the missing piece.

## To decide without help

**Fictional case.** The next day a record arrives from the planetarium’s side door, which had been left without a connection:

```text
L1  lateral  marked 21:01:40  Delia comes in
```

That door’s clock is 30 seconds ahead, with ±5. Until yesterday, the report said: “Delia was outside when the projector went off”.

Decide on paper: what corrected time do you give it?, is it known whether it was before C1?, what is left of the sentence in the report and what do you write in the five columns? The answer is at the end of the practice solution.

## To take away

- The corrected time goes next to the marked one, with its margin. The original is not touched.
- Between two clocks, if the margins touch, the order is not known. On the same clock it holds, if nobody adjusted it in between.
- Fact, deduction and gap are kept apart, and a “maybe” carries the name of its gap.
- When something changes, what was believed, why it changed and from when it is known stay in writing.

> **Source:** the sequence and which resources were involved, from RS.AN-03, and recording the facts discovered and the actions taken, from RS.AN-06, in [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), by NIST, public domain in the United States. Changes: paraphrase. Keeping the timeline up to date, with times in UTC and the source of each piece of data, from “Correlate Events and Document Timeline”, in [CISA’s Playbooks](https://www.cisa.gov/sites/default/files/2024-08/Federal_Government_Cybersecurity_Incident_and_Vulnerability_Response_Playbooks_508C.pdf), which are only linked. The three words and the five columns are our own.
