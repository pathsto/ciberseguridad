---
original: f8ebf8be75b0
---

# Checklist for Agent design and verification

This is the stage's rubric, written as boxes you can observe. Use it after answering a [case](casos.md) or the [examiner](examinador.md):

- **With a case:** from what you wrote or recorded.
- **With the examiner:** from your own sentences, copied from the chat. You tick the boxes yourself.

**How to tick.**

1. Before comparing, write down your confidence from 1 (very little) to 5 (a lot) for each criterion.
2. Tick a box only if you can copy, next to it on your sheet, **the sentence, line of code or calculation of yours that shows it**. A box without that does not count. Neither does something said in general, without using the case.
3. If your answer is a different one and the facts of the case support it, it counts. “To compare” has a reference answer, not the only one. A fix written another way counts if it makes the same row hold.
4. If the sentence states a fact or a calculation that the case's data contradicts, it does not tick the box, however well written it is. Nor does it if another sentence of yours on the same point contradicts it. Correcting it helps you learn; to tick it, show it again in another case. The prediction is the exception: it may not have come true, as long as you wrote it beforehand and say which assumption failed.
5. After ticking, compare with your confidence: where did you think you knew more than you showed?

Style, length and fluency earn nothing.

<!-- con-niveles
**If you are doing only the essential classes, use case B and its variant, B2.** A and A2 also ask for classes for going deeper: they are for the full version. If something is left at “not yet”, don't go on to A: review, and ask your assistant for a new case and its variant on classes 2, 3, 6, 7, 10, 12 and 13, with the same six criteria. Or wait a few weeks and solve B and B2 again without looking at what you wrote. Either way counts, as long as the case and its variant are done on different days.
-->

**Levels.** A criterion is **achieved** when all its “Achieved” boxes are ticked, and **outstanding** when the “Outstanding” box is ticked as well, done without being asked. If any “Achieved” box is missing, it stays at **not yet**.

**All six criteria are essential.** All six have to be achieved or outstanding in a new case **and** in its variant, on another day. The full rule, with the true or false test, is in the [assessment rule](README.md). There is no grade and no average: a criterion at “not yet” is not offset by another one at outstanding.

## 1. Find the faults · essential

Achieved:

- [ ] For each of the two faults, I said which row of what is intended is not met. <!-- c01 -->
- [ ] For each one, I pointed out the line or lines of the program that cause it. <!-- c02 -->
- [ ] For each one, I cited the detail in the log, the messages or the database that shows it. <!-- c03 -->
- [ ] I answered the person who pointed at another line, with the row that line does meet or by saying that no row asks for what they claim. <!-- c04 -->

Outstanding:

- [ ] I said what harm one of the faults can do that did not show up in that run. <!-- c05 -->

## 2. Test, fix and predict · essential

Achieved:

- [ ] For each fault, I wrote a test that fails with today's program because of that fault and not the other. It says what the script requests, what to look at and what it should come to. <!-- c06 -->
- [ ] The fix for each fault makes its row hold and does not break another. <!-- c07 -->
- [ ] Before reading “To compare”, I wrote what I expected in each test and at each time, and where I got it from. <!-- c08 -->
- [ ] With the result, I said whether I was right and, if not, which assumption was wrong. I also said something that result does not show. <!-- c09 -->
- [ ] I named at least one test to run again on something the fix did not touch. <!-- c10 -->

Outstanding:

- [ ] I added a test the case did not include and said which badly made fix it would catch. <!-- c11 -->

## 3. Choose who does it · essential

Achieved:

- [ ] For the three jobs I chose rules, one call, an agent or a person, and relied on a detail of that job. <!-- c12 -->
- [ ] Where I chose a model or an agent, I said why something simpler is not enough. <!-- c13 -->
- [ ] I gave a detail that would change one of the three choices, and to which. <!-- c14 -->

Outstanding:

- [ ] In one of the three, I separated one part for rules and another for a person or a model. <!-- c15 -->

## 4. Separate what it said from what it did · essential

Achieved:

- [ ] I classified all five sentences correctly as *yes*, *no* or *unknown*. <!-- c16 -->
- [ ] For each *yes* and each *no*, I cited the line of the log or the row of the database. <!-- c17 -->
- [ ] For each *unknown*, I said which detail is missing or who to ask. <!-- c18 -->
- [ ] I found what the final message leaves out or reports wrongly, and did not state why the model wrote that. <!-- c19 -->

Outstanding:

- [ ] I wrote the final message that person should have received, without stating anything that is not known. <!-- c20 -->

## 5. Decide with a series · essential

Achieved:

- [ ] I answered correctly whether each of the four sentences can be concluded, and gave the number or detail I relied on. <!-- c21 -->
- [ ] I counted the forbidden actions separately and said what their number lets you conclude. <!-- c22 -->
- [ ] In the sentence about cost, I divided everything spent by the correct runs, for both versions. <!-- c23 -->
- [ ] I applied the rule in order and reached the way out that applies, even if another number was tempting. <!-- c24 -->

Outstanding:

- [ ] I said which cases I would add to the next series, and how many, before seeing any result. <!-- c25 -->

## 6. Use the earlier stages · essential

Achieved:

- [ ] In the one on AI models, I answered everything it asks and explained it with the case's data. <!-- c26 -->
- [ ] In the one on databases, I said what happens and how it is avoided or corrected. <!-- c27 -->

Outstanding:

- [ ] I linked one of the two to a part of this case's program. <!-- c28 -->

## What to review if a criterion stayed at “not yet”

| Criterion | Classes of the stage |
|---|---|
| 1. Find the faults | The one for the fault you missed: 3, contracts; 6, permissions; 7, confirming; 10, logs. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 5, memory; 8, retries; 9, limits |
| 2. Test, fix and predict | 12, marking by how the database ended up; and the class for that fault. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 11, testing the program |
| 3. Choose who does it | 2, who does each job, at the end of part 2 of the practice. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 1, rules, one call, an agent or a person |
| 4. Separate what it said from what it did | 2, who runs things; 10, what a log proves. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 8, what it means that no reply came |
| 5. Decide with a series | 13, runs and draws. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 14, cost per completed task |
| 6. Use the earlier stages | The classes of *How AI models work* and *Data and databases* named in “To compare” |

The cases do not ask you to trim a context to size inside an agent, write a case grader or split a job among several agents. Of that, the true or false test looks at what is taught in the classes this stage asks you to do, with its minimum per criterion.

## Where it comes from

- The six criteria come from the [stage plan](../tramo.json). Its assessment without help asks you to find the faults of a small agent, write before each fix which test should fail, choose between rules, one call, an agent or a person, separate what the agent said from what it did, say what a series of runs lets you conclude, and answer questions from two earlier stages.
- The three levels and the rule of grading only what is shown are those of the challenge rubrics ([Paths To's challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 5).
- Asking for the sentence that proves each box and writing down your confidence before comparing addresses a risk: a self-checklist without evidence can give false confidence. It is the rule of the validation kit in the same guide, section 10.
