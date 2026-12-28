---
original: 97098340baec
---

# Checklist for Data and databases

This is the stage's rubric, written as boxes you can observe. Use it after answering a [case](casos.md) or the [examiner](examinador.md):

- **With a case:** from what you wrote or recorded.
- **With the examiner:** from your own sentences, copied from the chat. You tick the boxes yourself.

**How to tick.**

1. Before comparing, write down your confidence from 1 (very little) to 5 (a lot) for each criterion.
2. Tick a box only if you can copy, next to it on your sheet, **the sentence, calculation or statement of yours that shows it**. A box without that does not count. Neither does something said in general, without using the case.
3. If your answer is a different one and the facts of the case support it, it counts. “To compare” has a reference answer, not the only one. Two different queries that give the rows asked for are worth the same.
4. If the sentence states a fact or a calculation that the case's data contradicts, it does not tick the box, however well written it is. Nor does it if another sentence of yours on the same point contradicts it. Correcting it helps you learn; to tick it, show it again in another case. The prediction is the exception: it may not have come true, as long as you wrote it beforehand and say which assumption failed.
5. After ticking, compare with your confidence: where did you think you knew more than you showed?

Style, length and fluency earn nothing. Nor do you lose anything for a semicolon or a miscopied name, if the statement does what you say.

<!-- con-niveles
**If you're doing only the essential classes:** choose either pair, A and A2 or B and B2. The parts marked “to go deeper” are optional and don't hold back any box.
-->

**Levels.** A criterion is **achieved** when all its “Achieved” boxes are ticked, and **outstanding** when the “Outstanding” box is ticked as well, done without being asked. If any “Achieved” box is missing, it stays at **not yet**.

**All six criteria are essential.** All six have to be achieved or outstanding in a new case **and** in its variant, on another day. The full rule, with the true or false test, is in the [assessment rule](README.md). There is no grade and no average: a criterion at “not yet” is not offset by another one at outstanding.

## 1. Query without losing or repeating rows · essential

Achieved:

- [ ] I said what is wrong with the query or fix that someone in the case proposes, and named the rows that are missing, repeated or mixed up. <!-- c01 -->
- [ ] I wrote a query (or more than one) that answers what was asked. <!-- c02 -->
- [ ] I said how many rows it must give and why, working from the tables. <!-- c03 -->

Outstanding:

- [ ] I added a check total and said which error it would not see. <!-- c04 -->

## 2. Write a rule and test it · essential

Achieved:

- [ ] I said what a rule proposed in the case lets through, what it wrongly stops, or why it cannot be written that way. <!-- c05 -->
- [ ] I wrote a rule that meets what was asked, with a row it accepts and another it rejects. <!-- c06 -->
- [ ] I said what has to be sorted out before adding it, or what it leaves uncovered even when it is there. <!-- c07 -->

Outstanding:

- [ ] I showed a permitted case that a rule stricter than mine would reject. <!-- c08 -->

## 3. All or nothing · essential

Achieved:

- [ ] I said what was saved in the case's database, with the data that shows it. <!-- c09 -->
- [ ] I said what is left if the operation is cut off or fails at the point the case asks about. <!-- c10 -->
- [ ] I named every place you have to look at to know whether it was left halfway. <!-- c11 -->

Outstanding:

- [ ] I said which fault that check would not see. <!-- c12 -->

## 4. Reconstruct a change from the log · essential

Achieved:

- [ ] I said which value was there at each moment the case asks about, with the entry that shows it, or that it is not known and why. <!-- c13 -->
- [ ] I said something the log proves and something it does not. <!-- c14 -->
- [ ] I separated what is known about who made a change from what is not: the role, the person or the reason. <!-- c15 -->

Outstanding:

- [ ] I named an outside fact, which the case does not bring, that would confirm or disprove that value. <!-- c16 -->

## 5. Take a privilege away and say what changes · essential

Achieved:

- [ ] I said what stops working and what keeps working with each proposed change. <!-- c17 -->
- [ ] The privileges I left meet what was intended, with nothing extra. <!-- c18 -->
- [ ] I wrote an attempt that must fail and one that must work, with the role and the code I expect. <!-- c19 -->

Outstanding:

- [ ] I added a control that shows the attempt fails because of the privilege and not something else. <!-- c20 -->

## 6. Recover from a backup · essential

Achieved:

- [ ] I said where it is best to recover from, and what each backup has and lacks given the time it was made. <!-- c21 -->
- [ ] Before reading “To compare”, I wrote what the case asks me to predict and where it comes from. <!-- c22 -->
- [ ] My plan does not overwrite data that is in use or undo something that was changed later. <!-- c23 -->
- [ ] With the new fact, I said whether I was right and, if not, which assumption was wrong. I also said something that fact does not show. <!-- c24 -->

Outstanding:

- [ ] I proposed another check, not in the case, for a doubt that was left open. <!-- c25 -->

## What to review if a criterion stayed at “not yet”

| Criterion | Classes of the stage |
|---|---|
| 1. Query without losing or repeating rows | 3, what is not known; 4, joining tables; 5, counting by groups |
| 2. Write a rule and test it | 3, rules of a table, at the end of part 3 of the practice. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 1, keys; 8, constraints; 16, cleaning up before adding the rule |
| 3. All or nothing | 12, reading 2, two writes that only count together; 14, reading 1, all the changes or none. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 9, transactions; 10, two sessions at once |
| 4. Reconstruct a change from the log | 15, audit logs |
| 5. Take a privilege away and say what changes | 14, taking a privilege away, at the end of part 5 of the practice. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 13, roles and privileges |
| 6. Recover from a backup | 14, backups that can be restored. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 16, checking after repairing |

The cases do not ask you to split a spreadsheet into tables, choose an index, pass parameters from a program or build a `DELETE` from a `SELECT`. Of that, the true or false test looks at what is taught in the classes this stage asks you to do, with its minimum per criterion. The two questions from earlier stages have no box either: if you cannot answer one, go back to that stage.

## Where it comes from

- The six criteria come from the [stage plan](../tramo.json). Its assessment without help asks for a query that joins three tables, a new rule, an operation cut off halfway, a privilege that is taken away, a table recovered from a backup and a value reconstructed from the log. It also asks you to write beforehand what you expect and to say what each result does not show.
- The three levels and the rule of grading only what is shown are those of the challenge rubrics ([Paths To's challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 5).
- Asking for the sentence that proves each box and writing down your confidence before comparing addresses a risk: a self-checklist without evidence can give false confidence. It is the rule of the validation kit in the same guide, section 10.
