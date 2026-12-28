---
original: 0763ff356798
---
# What was known at that time (8 min)

When you review an incident you already know how it ended. Whoever decided in the middle didn't. That difference is misleading: once the ending is known, the signs seem to have been in plain sight. It is called **hindsight bias**.

PagerDuty's guide suggests telling the facts forwards, from before the incident, and not backwards from the end.

## Two times for each row

To be able to do that, each row of the timeline carries two times:

- **`hora_hecho`**: when it happened.
- **`hora_se_supo`**: when someone in the organization knew it.

You look at a decision only with the rows whose **second** time is before it. An email that arrived at 9:00 and nobody read until 15:00 wasn't known at 11:00, even though it was there.

## A worked case

**Fictional case.** At a skating rink, at 22:10, Nadia refunded 30 tickets. The cancellation notice was false.

| | Happened | Known | What |
| --- | --- | --- | --- |
| 1 | 21:50 | 23:30 | Someone gets in with the account of Bruno, who organizes the sessions, from a computer never used before |
| 2 | 22:00 | 22:00 | The box office screen shows “Session cancelled. Refund the tickets” |
| 3 | 22:10 | 22:10 | Nadia gives the refunds |
| 4 | 22:15 | 22:40 | Bruno, at home, says that nothing was cancelled |

**Known at 22:10:** that the screen said “Session cancelled”. Cancellations always come that way.
**Not known:** that someone had used Bruno's account. It was known at 23:30.

## Describe, don't explain

Etsy's guide gives a rule for asking: replace “why” with “how” or “what”. “Why didn't you call Bruno?” asks for a defence. “What was the screen showing?” asks for a fact.

| Explains or judges | Describes |
| --- | --- |
| Nadia didn't check | The screen didn't show who had entered the notice or from where |
| Nadia rushed | There were 30 people at the box office and the notice said “refund” |
| Nadia should have called | … |

The right-hand column does more than sound kind: **that is where the things you can change are.** From “Nadia rushed” you get “be more careful”. From “the screen didn't show who” you get a screen that shows it.

Describing isn't hiding what happened either. Nadia gave the refunds and the notice was false: both things stay written down.

## To complete

In the last row, write on your sheet a description to take the place of “Nadia should have called”. Think about what you would need to know about the phone, the rule or the usual practice at that box office. The case doesn't say: write it as a question. There is a possible answer at the end of the practice solution.

> **Source:** hindsight bias, telling the facts forwards and asking “what” and “how”, from [Blameless](https://github.com/PagerDuty/postmortem-docs/blob/master/docs/culture/blameless.md), by PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: paraphrase. Looking for descriptions and not explanations, and asking what could be seen, adapted from [The Art of Asking Questions](https://github.com/etsy/DebriefingFacilitationGuide/blob/master/guide/05-the-art-of-asking-questions.md), by Etsy, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: cuts and our own examples. The two times per row and the skating rink are our own.
