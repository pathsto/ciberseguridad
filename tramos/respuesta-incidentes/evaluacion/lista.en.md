---
original: bd21032a9eb9
---

# Checklist for Incident response and digital forensics

This is the stage's rubric, written as boxes you can observe. Use it after answering a [case](casos.md) or the [examiner](examinador.md):

- **With a case:** from what you wrote or recorded.
- **With the examiner:** from your own sentences, copied from the chat. You tick the boxes yourself.

**How to tick.**

1. Before comparing, write down your confidence from 1 (very little) to 5 (a lot) for each criterion.
2. Tick a box only if you can copy, next to it on your sheet, **the sentence or fact of yours that shows it**. A box without a sentence does not count. Neither does something said in general, without using the case.
3. If your answer is a different one and the facts of the case support it, it counts. “To compare” has a reference answer, not the only one.
4. If the sentence states a fact that the case's data contradicts, it does not tick the box, however well written it is. Nor does it if another sentence of yours on the same point contradicts it. Correcting it helps you learn; to tick it, show it again in another case. The prediction is the exception: it may not have come true, as long as you wrote it beforehand and say which assumption failed.
5. After ticking, compare with your confidence: where did you think you knew more than you showed?

Style, length and fluency earn nothing.

**Levels.** A criterion is **achieved** when all its “Achieved” boxes are ticked, and **outstanding** when the “Outstanding” box is ticked as well, done without being asked. If any “Achieved” box is missing, it stays at **not yet**.

**All six criteria are essential.** All six have to be achieved or outstanding in a new case **and** in its variant, on another day. The full rule, with the true or false test, is in the [assessment rule](README.md). There is no grade and no average: a criterion at “not yet” is not offset by another one at outstanding.

## 1. Declare and write down · essential

Achieved:

- [ ] I checked whether something written down beforehand explains what is happening, and said so. <!-- c01 -->
- [ ] My declaration has the six facts. It does not state a cause that is not known yet, and what it asks for closing can be checked. <!-- c02 -->
- [ ] I said which row supports the level, and put the next check within its limit. <!-- c03 -->
- [ ] With what was learned later, I said what changes in the declaration and what does not. <!-- c04 -->
- [ ] In the log, the time something happened and the time it was written down are two separate facts. An announcement does not appear as something done, and a correction goes in another entry. <!-- c05 -->

Outstanding:

- [ ] I said where the log should be kept in this case, and why. <!-- c06 -->

## 2. Stop it · essential

Achieved:

- [ ] I said whether the damage is still going on and whether it can be repaired, with a fact from the case for each. <!-- c07 -->
- [ ] My measure cuts the path the damage takes, and I compared it with the one someone else proposes. <!-- c08 -->
- [ ] I said what I collect before and what I leave for later, and why in that order. <!-- c09 -->
- [ ] I said what is lost and who is left unable to work. <!-- c10 -->
- [ ] I said who authorizes the measure, how it is undone, at what time it is reviewed and which fact would show that it stopped the damage. <!-- c11 -->

Outstanding:

- [ ] I said which trace of my own I add to the machine by collecting those things, and how I write it down. <!-- c12 -->

## 3. Reconstruct · essential

Achieved:

- [ ] I said what the hashes in the case show, something they do not show, and whether the copy can be used. <!-- c13 -->
- [ ] I wrote five facts in UTC, in order, each with its source. <!-- c14 -->
- [ ] For each fact I separated what can be seen from what I deduce, and said what is missing. <!-- c15 -->
- [ ] I said what the date of the file the case asks about really tells. <!-- c16 -->
- [ ] Of the two final questions, I said which one cannot be answered with this disk and which other source would be needed. <!-- c17 -->

Outstanding:

- [ ] I said how I would hand a suspicious file to someone else without opening it, and what I would write down with it. <!-- c18 -->

## 4. Change the credentials · essential

Achieved:

- [ ] I named all the exposed credentials, with the path that leads to each, and said why the others are not. <!-- c19 -->
- [ ] I wrote my prediction before seeing the result. Afterwards I said whether I was right and, if not, which assumption was wrong. <!-- c20 -->
- [ ] In my order, no new credential is written where whoever got in can still read it. <!-- c21 -->
- [ ] I said which machine I make the changes from, and why that one. <!-- c22 -->
- [ ] I decided whether a service should be cut, with what is lost if it is and if it is not. <!-- c23 -->
- [ ] I checked three things: that the old ones do not open anything, that whoever works can go on, and that nothing changed that did not need to. <!-- c24 -->

Outstanding:

- [ ] I said why deleting a key from the file where it was read is not enough. <!-- c25 -->

## 5. Go back to work · essential

Achieved:

- [ ] I separated what was left behind from the way in, and said how I close each one. <!-- c26 -->
- [ ] I decided between cleaning and reinstalling from the permissions whoever got in had and from what was not reviewed or cannot be known. <!-- c27 -->
- [ ] I chose the backup by the first altered record, and said why not the newest one. <!-- c28 -->
- [ ] I said what I do with each of the five operations, with the fact I rely on. <!-- c29 -->
- [ ] I wrote how many rows and what total I expected, and showed the sum. <!-- c30 -->

Outstanding:

- [ ] I said which sign, after opening, would make me roll back, and until when I watch for it. <!-- c31 -->

## 6. Use the earlier stages · essential

Achieved:

- [ ] I answered everything the two questions ask, with facts from the case and not just a definition. <!-- c32 -->
- [ ] For each one I gave the reason, with an idea from the stage it comes from. <!-- c33 -->

Outstanding:

- [ ] I added, without being asked, a limit of one of those two tools in this case. <!-- c34 -->

## What to review if a criterion stayed at “not yet”

| Criterion | Classes of the stage |
|---|---|
| 1. Declare and write down | 1, the six facts, the levels and the log |
| 2. Stop it | 2, what is lost first and your own traces; 3, the six measures, the path of the damage and the permission |
| 3. Reconstruct | 4, the three hashes and what they do not show; 5, the dates, UTC time, fact and deduction, and what a disk cannot tell |
| 4. Change the credentials | 6, how far the exposed ones reach, the order and the three checks |
| 5. Go back to work | 8, what was left behind and the way in, clean or reinstall, the backup and the operations |
| 6. Use the earlier stages | The ones “To compare” names, in answer 6 of your case |

The cases do not ask you to sort out what an agent did or undo it, which is class 7. Nor do they ask what changes when a disk is mounted read-only. The true or false test looks at that, with its minimum per criterion.

## Where it comes from

- The six criteria come from the [stage plan](../tramo.json). Its objective asks you to decide what to stop, keep the evidence, explain what happened and what is not known, and return to work in a checked state. Its assessment without help adds putting the credential changes in order and answering questions from two earlier stages.
- The three levels and the rule of grading only what is shown are those of the challenge rubrics ([Paths To's challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 5).
- Asking for the sentence that proves each box and writing down your confidence before comparing addresses a risk: a self-checklist without evidence can give false confidence. It is the rule of the validation kit in the same guide, section 10.
