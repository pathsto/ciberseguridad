---
original: 282a1aacfe87
---

# Checklist for Detection and security operations

This is the stage's rubric, written as boxes you can observe. Use it after answering a [case](casos.md) or the [examiner](examinador.md):

- **With a case:** from what you wrote or recorded.
- **With the examiner:** from your own sentences, copied from the chat. You tick the boxes yourself.

**How to tick.**

1. Before comparing, write down your confidence from 1 (very little) to 5 (a lot) for each criterion.
2. Tick a box only if you can copy, next to it on your sheet, **the sentence or calculation of yours that shows it**. A box without a sentence does not count. Neither does something said in general, without using the case.
3. If your answer is a different one and the facts of the case support it, it counts. “To compare” has a reference answer, not the only one.
4. If the sentence states a fact or a calculation that the case's data contradicts, it does not tick the box, however well written it is. Nor does it if another sentence of yours on the same point contradicts it. Correcting it helps you learn; to tick it, show it again in another case. Predictions are the exception: they may not have come true, as long as you wrote them beforehand and say which assumption failed.
5. After ticking, compare with your confidence: where did you think you knew more than you showed?

Style, length and fluency earn nothing.

**Levels.** A criterion is **achieved** when all its “Achieved” boxes are ticked, and **outstanding** when the “Outstanding” box is ticked as well, done without being asked. If any “Achieved” box is missing, it stays at **not yet**.

**All six criteria are essential.** All six have to be achieved or outstanding in a new case **and** in its variant, on another day. The full rule, with the true or false test, is in the [assessment rule](README.md). There is no grade and no average: a criterion at “not yet” is not offset by another one at outstanding.

## 1. Review the sources and join · essential

Achieved:

- [ ] I answered the three questions with “it can”, “partly” or “it cannot”, and the case's data supports all three. <!-- c01 -->
- [ ] For each one I quoted a signal count or what the card says. For the one that can be answered partly, I said which part. <!-- c02 -->
- [ ] For each event the case asks about, I said who it belongs to or why it has no identity or is doubtful, and by which row. <!-- c03 -->

Outstanding:

- [ ] I said which log I would ask for first and which of the case's questions it would help answer. <!-- c04 -->

## 2. Find why a rule stayed silent and fix it · essential

Achieved:

- [ ] I named the part of the rule that let the event through, and showed it with rows from the case. <!-- c05 -->
- [ ] I wrote a fix that raises an alert for that event and not for the similar ones that are allowed. <!-- c06 -->
- [ ] Before reading “To compare”, I wrote what I expected for today's rows and for the new tests, and why. <!-- c07 -->
- [ ] With the fact, I said whether I was right and, if not, which assumption failed. <!-- c08 -->
- [ ] I said something that fact does not show. <!-- c09 -->

Outstanding:

- [ ] I proposed another test and said which mistake it would uncover. <!-- c10 -->

## 3. Order the cases · essential

Achieved:

- [ ] I gave each case the value of each factor, with the fact it comes from. The missing value stayed in sight. <!-- c11 -->
- [ ] I did the sums and the order comes from them, also for the tie and for the case the calendar explains, if there are any. <!-- c12 -->
- [ ] I said what changes and what does not when the weight the case names is moved. <!-- c13 -->

Outstanding:

- [ ] I said which value I would look for first because it may change the order. <!-- c14 -->

## 4. Investigate and build the timeline · essential

Achieved:

- [ ] I wrote at least three explanations, and each one I ruled out is contradicted by a line or by a search in a complete source, which I quoted. <!-- c15 -->
- [ ] I corrected the times with their margin, showed at least one calculation and did not lose the marked time. <!-- c16 -->
- [ ] For each pair the case asks about, I said whether the order is known and why. <!-- c17 -->
- [ ] I closed with one of the four outcomes and said which fact would make me change it. <!-- c18 -->

Outstanding:

- [ ] I said what my next query would be and what it would give under each explanation left standing. <!-- c19 -->

## 5. Separate what is proven and decide · essential

Achieved:

- [ ] I classified the four sentences, and no line in the case contradicts my classification. <!-- c20 -->
- [ ] I quoted the line for the proven and the refuted ones. For the compatible ones I gave another explanation, and for the ones that cannot be known, the log that is missing. <!-- c21 -->
- [ ] I decided whether to escalate using a written criterion from the case, and to whom. If not, I said why none is met. <!-- c22 -->
- [ ] I said what I do first, and answered whether it is still happening, whether it is on the list and whether it can be undone. <!-- c23 -->

Outstanding:

- [ ] I wrote what I would say or note down: what I need from the person who answers and by when or, if it is not escalated, what would make me reopen the case. <!-- c24 -->

## 6. Use ideas from two earlier stages · essential

Achieved:

- [ ] I answered the question from Data and databases with the case's rows and counts. <!-- c25 -->
- [ ] I answered the question from System security and identity with the case's account, machine or permission. <!-- c26 -->
- [ ] I answered every part of both questions. <!-- c27 -->

Outstanding:

- [ ] I connected one of the two answers with the rule that stayed silent or with the investigation, without the question asking for it. <!-- c28 -->

## What to review if a criterion stayed at “not yet”

| Criterion | Classes in the stage |
|---|---|
| 1. Review the sources and join | 1, what a log can answer; 2, what is missing and what is not understood; 3, who a name belongs to |
| 2. Find why a rule stayed silent and fix it | 3, a name is valid in one source and between two dates; 6, testing a rule and the exception that silences too much. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 4, time limits and windows; 15, the rule that stayed silent |
| 3. Order the cases | 10, the queue and its weights. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 9, adding context |
| 4. Investigate and build the timeline | 12, competing explanations; 13, clocks and margins |
| 5. Separate what is proven and decide | 13, fact, deduction and gap; 14, criteria and what to stop. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 5, what a row says |
| 6. Use ideas from two earlier stages | The class numbers are in the case's “To compare” |

The cases do not ask you to turn lines into one common shape, measure a rule's precision, build the coverage table or count a shift's load. Of that, the true or false test looks at what is taught in the classes this stage asks you to do, with its minimum per criterion.

## Where it comes from

- The six criteria come from the [stage plan](../tramo.json). Its assessment without help asks you to review sources, join them, fix a rule that let a case through, order five cases, investigate the first with its timeline, separate what is proven from what is missing, decide whether to escalate and answer questions from two earlier stages.
- The three levels and the rule of grading only what is shown are those of the challenge rubrics ([Paths To's challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 5).
- Asking for the sentence that proves each box and writing down your confidence before comparing addresses a risk: a self-checklist without evidence can give false confidence. It is the rule of the validation kit in the same guide, section 10.
