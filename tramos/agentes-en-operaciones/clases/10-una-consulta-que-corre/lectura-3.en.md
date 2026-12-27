---
original: fe05f52b94c8
---
# What an empty search says

To compare with your notes from reading 2: by hand there are 4, because 22 and 24 count. The query gives 2, because comparing a blank with `T-9` isn’t true. You add `OR tarjeta IS NULL`, in parentheses with the other comparison.

## Four endings

A 2026 study set several agents to investigate security alerts. Its program separates three results for each query: with rows, empty and error. And it points out that an empty result speaks only about the chosen query: it doesn’t prove there are no logs that matter.

They also counted what happened next. In that study, attacks with two or more empty queries were escalated less often than those with none. The authors warn that this doesn’t prove the empty results are the cause.

Here we split the empty result in two, depending on whether the source was complete:

| Ending | What you can write |
| --- | --- |
| **With rows** | What there is. If the source has gaps, “at least” |
| **No rows, complete source** | On those devices and at those hours, none is recorded |
| **No rows, source with gaps** | None is recorded, and there’s a period nobody could look at. It isn’t known |
| **Error** | The query couldn’t be made. Nothing is known |

A **complete source** is one that sent all its logs for that period. Whether it’s complete is found out separately: a device that was switched off and one where nothing happened return the same zero rows.

## The limit

The program doesn’t show everything either. It has a **row limit**: if there are too many rows, it shows the first ones. To know whether it cut them off, it asks for one more than the limit. With a limit of 100 it asks for 101: if 101 arrive, there were more.

That warning is about the program’s own cut. If the SQL has its own `LIMIT 100`, a hundred arrive, and the program has no way of knowing there were others.

## The sentence that goes with the number

A number alone can’t be reviewed. Each result carries a sentence put together by the program: **what was searched, where, between which hours and how many rows there were**. If it was cut off or logs are missing, it says so too.

Fictional case. At the kite factory they ask about Monday night, from 19:00 to 21:00, and the program answers:

> I searched for storeroom openings in the source aperturas, from 2026-12-07T19:00:00Z until 2026-12-07T21:00:00Z. Rows: 0.

The `Z` at the end means UTC. The sentence lets you see the mistake: it should have been 22:00 and 00:00.

The sentence has a limit. The hours are the ones the query itself uses. “Storeroom openings”, on the other hand, was written by the agent. If the SQL looks at another door, the sentence knows nothing about it. That’s for you to compare.

## To decide without help

Note what you’d write in each case at the factory:

- **a)** They ask whether anyone opened the office on Sunday. Zero rows. The office’s reader was offline from 14:00 to 16:00 and saved nothing.
- **b)** They ask the same about the workshop. Zero rows. The workshop’s reader sent everything.
- **c)** They ask who earns the most. The program answers `not authorized`.

## To take with you

- The program sets the limits: open it to read, and allow only the tables that are needed.
- That a query runs doesn’t mean it answers your question. You compare the period, what a row is, the blanks and where it ends.
- You count a small case by hand before looking at the result.
- Zero rows in a source with gaps, and an error, both mean “it isn’t known”.

> **Source:** the three results of a query, how far an empty one reaches and what happened with the attacks, adapted from §§3.3 and 5.3 of [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/abs/2612.08243), by Tsegai and Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary. Splitting the empty result in two, the sentence and the cases are our own.
