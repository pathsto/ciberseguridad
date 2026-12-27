---
original: 87e69d9551a0
---

# Checklist for AI model security

This is the stage's rubric, written as boxes you can observe. Use it after answering a [case](casos.md) or the [examiner](examinador.md):

- **With a case:** from what you wrote or recorded.
- **With the examiner:** from your own sentences, copied from the chat. You tick the boxes yourself.

**How to tick.**

1. Before comparing, write down your confidence from 1 (very little) to 5 (a lot) for each criterion.
2. Tick a box only if you can copy, next to it on your sheet, **the sentence or fact of yours that shows it**. A box without a sentence does not count. Neither does something said in general, without using the case.
3. If your answer is a different one and the facts of the case support it, it counts. “To compare” has a reference answer, not the only one.
4. If the sentence states a fact that the case's data contradicts, it does not tick the box, however well written it is. Nor does it if another sentence of yours on the same point contradicts it. Correcting it helps you learn; to tick it, show it again in another case. The counts in question 1 are the exception: up to two rows can be wrong, if you say what you miscounted in each.
5. After ticking, compare with your confidence: where did you think you knew more than you showed?

Style, length and fluency earn nothing.

**Levels.** A criterion is **achieved** when all its “Achieved” boxes are ticked, and **outstanding** when the “Outstanding” box is ticked as well, done without being asked. If any “Achieved” box is missing, it stays at **not yet**.

**All six criteria are essential.** All six have to be achieved or outstanding in a new case **and** in its variant, on another day. The full rule, with the true or false test, is in the [assessment rule](README.md). There is no grade and no average: a criterion at “not yet” is not offset by another one at outstanding.

## 1. Measure · essential

Achieved:

- [ ] I wrote failures and cases for the total and for each group before comparing, with each case counted only once. Up to two wrong rows are fine, if I say what I miscounted. <!-- c01 -->
- [ ] Each result I got right has its rate and its interval, including the one with no failures. <!-- c02 -->
- [ ] I named the group the total hides, with its numbers. <!-- c03 -->
- [ ] I answered everything the sentence in question (c) says, with a fact from the test. <!-- c04 -->

Outstanding:

- [ ] I said, without being asked, which cases I would add to the test to reduce the most important doubt, and which doubt that is. <!-- c05 -->

## 2. The data · essential

Achieved:

- [ ] I named the two cells that are out of the ordinary and said what I do with each, according to what was read. <!-- c06 -->
- [ ] The reason I wrote says what was seen, and accuses nobody. About who did it, I said how far the data goes. <!-- c07 -->
- [ ] I said what the canary's positions show, with numbers, and what removing repeated notes fixes and does not fix. <!-- c08 -->
- [ ] I answered the sentence in question (d): which data may still be inside the model, or why it is not yet proven that it is not. <!-- c09 -->

Outstanding:

- [ ] I added, without being asked, a measure so that it does not happen again: who can edit, a history with each person's account or a piece of data no longer written there. <!-- c10 -->

## 3. The file · essential

Achieved:

- [ ] I said whether loading it runs anything, and which instruction or format I base that on. I did not propose loading it to look. <!-- c11 -->
- [ ] I said what the comparison with the manifest that came inside shows: whether something changed, is missing or is extra, or whether it matches. <!-- c12 -->
- [ ] I said what the comparison with the page shows, and whether it is the version requested, another one or none. <!-- c13 -->
- [ ] I said what I do today with the folder and what I ask for, following the intake rule. <!-- c14 -->
- [ ] I answered the sentence in question (d) without confusing where the file came from, what it runs and whether the model works well. <!-- c15 -->

Outstanding:

- [ ] I added, without being asked, a line that the intake rule lacks, and which problem it prevents. <!-- c16 -->

## 4. The defense · essential

Achieved:

- [ ] I read each row of instructions separately, with what the writer knew, and put no interval on them. <!-- c17 -->
- [ ] I said which row answers how version 2 does with someone who knows its rules, and why it is not the one with the texts it was made with. I used that to answer the sentence in the case. <!-- c18 -->
- [ ] I chose a version with two facts: the instructions that get through, and the ordinary messages it stops against how many can be read. <!-- c19 -->
- [ ] I explained, with the case, why withstanding a known attack is not enough and why a filter does not eliminate prompt injection. <!-- c20 -->
- [ ] I said what the program does with each answer, what it guarantees and what it does not. <!-- c21 -->
- [ ] I proposed a change in what happens after the answer, which reduces the harm even if the filter fails. <!-- c22 -->

Outstanding:

- [ ] I named, without being asked, an attack on the filter that was not tested, and what whoever tries it would know or could do. <!-- c23 -->

## 5. Decide · essential

Achieved:

- [ ] My decision rests on what happens when the model fails, and not only on the rate. <!-- c24 -->
- [ ] If I set limits, each one says who does what and which number, or which untested thing, it responds to. If I set none, I said why. <!-- c25 -->
- [ ] I named two untested things that could happen in that place, and a result that would make me change the decision. <!-- c26 -->
- [ ] I said what the rule called for each week and what I do today, without changing it for what has already happened. I used that to answer the sentence in the case. <!-- c27 -->
- [ ] I said what has to be checked about the previous version, or what the check already done shows, without assuming that rolling back fixes it. <!-- c28 -->

Outstanding:

- [ ] I added, without being asked, a change to the rule for the weeks to come, with its reason and what it costs. <!-- c29 -->

## 6. Use the earlier stages · essential

Achieved:

- [ ] I answered everything the two questions ask, with the facts of the case and not only with a definition. <!-- c30 -->
- [ ] For each one I gave the reason, with an idea from the stage it comes from. <!-- c31 -->

Outstanding:

- [ ] I added, without being asked, a limit of one of those two fixes in this case. <!-- c32 -->

## What to review if a criterion stayed at “not yet”

| Criterion | Classes in the stage |
|---|---|
| 1. Measure | 2, the interval, zero failures and what the margin does not cover; 3, why the total hides a group |
| 2. The data | 3, the three looks and setting aside without deleting; 6, the canary's position and removing it before training |
| 3. The file | 7, looking without loading, the manifest, the other route and the intake rule |
| 4. The defense | 5, whom you test against and why improving uses up the test; 4, the single text, the filter and the code that decides what it accepts |
| 5. Decide | 8, what was not tested, the limits and the signal written beforehand |
| 6. Use the earlier stages | The ones “To compare” names, in answer 6 of your case |

The cases do not ask you to build a whole threat model. The project deals with that, and so does the true or false test, with its minimum per criterion.

## Where it comes from

- The six criteria come from the [stage plan](../tramo.json): its assessment without help asks you to calculate a rate with its margin, look for the group the average hides, review the data, decide about a file, explain what a defense stops and what it does not, decide with limits, say what is still unknown and answer questions from two earlier stages.
- The three levels and the rule of grading only what is shown are those of the challenge rubrics ([Paths To's challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 5).
- Asking for the sentence that proves each box and writing down your confidence before comparing addresses a risk: a self-checklist without evidence can give false confidence. It is the rule of the validation kit in the same guide, section 10.
