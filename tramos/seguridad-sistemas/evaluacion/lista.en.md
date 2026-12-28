---
original: 6463aa645651
---

# Checklist for Systems security and identity

This is the stage's rubric, written as boxes you can observe. Use it after answering a [case](casos.md) or the [examiner](examinador.md):

- **With a case:** from what you wrote or recorded.
- **With the examiner:** from your own sentences, copied from the chat. You tick the boxes yourself.

**How to tick.**

1. Before comparing, write down your confidence from 1 (very little) to 5 (a lot) for each criterion.
2. Tick a box only if you can copy, next to it on your sheet, **the sentence of yours that shows it**. A box without a sentence does not count. Neither does something said in general, without using the case.
3. If your answer is a different one and the facts of the case support it, it counts. “To compare” has a reference answer, not the only one.
4. If the sentence states a fact that the case's data contradicts, it does not tick the box, however well written it is. Nor does it if another sentence of yours on the same point contradicts it. Correcting it helps you learn; to tick it, show it again in another case. The prediction is the exception: it may not have come true, as long as you wrote it beforehand and say which assumption failed.
5. After ticking, compare with your confidence: where did you think you knew more than you showed?

Style, length and fluency earn nothing.

**Levels.** A criterion is **achieved** when all its “Achieved” boxes are ticked, and **outstanding** when the “Outstanding” box is ticked as well, done without being asked. If any “Achieved” box is missing, it stays at **not yet**.

**All six criteria are essential.** All six have to be achieved or outstanding in a new case **and** in its variant, on another day. The full rule, with the true or false test, is in the [assessment rule](README.md). There is no grade and no average: a criterion at “not yet” is not offset by another one at outstanding.

## 1. Find what drifted · essential

Achieved:

- [ ] I found the three things that drifted, each with the row it breaks and the output that shows it. <!-- c01 -->
- [ ] For each one I said what could happen because of it. <!-- c02 -->
- [ ] I named what changed without drifting, and which part of the row allows it. <!-- c03 -->
- [ ] I named the row that no output is enough to check, and what I would look at it with. <!-- c04 -->

Outstanding:

- [ ] I pointed out an output that looks reassuring and said which part of the problem it does not show. <!-- c05 -->

## 2. Repair, predict and test again · essential

Achieved:

- [ ] I wrote a fix for each thing that drifted, and none of them opens something the table does not allow. <!-- c06 -->
- [ ] Before reading “To compare”, I wrote what I expected in each test of the two rounds. <!-- c07 -->
- [ ] I said where my prediction comes from: what is read at each login and what only when something is reloaded, restarted or retired. <!-- c08 -->
- [ ] With the new fact, I said whether I was right and, if not, which assumption was wrong. I also said something that fact does not show. <!-- c09 -->
- [ ] I named something else to test again: something that has to work and something that has to fail. <!-- c10 -->

Outstanding:

- [ ] I said how I would go back if a fix goes wrong, or in what order to apply them so as not to lock myself out. <!-- c11 -->

## 3. Read what a log shows · essential

Achieved:

- [ ] I classified the five sentences correctly. <!-- c12 -->
- [ ] For the ones that are shown, I quoted the line and the field. <!-- c13 -->
- [ ] For the ones that are not, I said which line contradicts them or what is missing to know. <!-- c14 -->

Outstanding:

- [ ] I said which new record would be needed to decide one of those that are not shown, gathering as little personal data as possible. <!-- c15 -->

## 4. Decide whether a token is accepted · essential

Achieved:

- [ ] I decided both correctly. <!-- c16 -->
- [ ] I named the field that decides the rejection, and what it is compared with. <!-- c17 -->
- [ ] I said why something odd in the other one is not enough to reject it. <!-- c18 -->
- [ ] I said two things the accepted token does not say. <!-- c19 -->

Outstanding:

- [ ] I said what would change if whoever receives it did not make that check, with an example from the case. <!-- c20 -->

## 5. Explain a decision about permissions · essential

Achieved:

- [ ] For each proposal in the case I said what it achieves and what it does not, or what it leaves too open. <!-- c21 -->
- [ ] My choice gives only what is needed: I said who, what and on what. <!-- c22 -->
- [ ] I gave one test that has to pass and one that has to fail, with the account that does them. <!-- c23 -->

Outstanding:

- [ ] I said when that permission should be looked at again, or who answers for it. <!-- c24 -->

## 6. Use ideas from two earlier stages · essential

Achieved:

- [ ] I answered the one from Computer architecture and operating systems, and said why with a fact from the case. <!-- c25 -->
- [ ] I answered the one from Introduction to security, and said why with a fact from the case. <!-- c26 -->

Outstanding:

- [ ] I used one of those ideas in another answer of the same case. <!-- c27 -->

## What to review if a criterion stayed at “not yet”

| Criterion | Classes of the stage |
|---|---|
| 1. Find what drifted | 1, accounts; 3 and 4, logging in; 5, sudo and setuid; 6, services; 9, versions. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 7, profiles; 15, the same, different or I couldn’t check it |
| 2. Repair, predict and test again | 4, reloading and testing with a client; 6, restarting; 10, rotating and retiring. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 7, loading a profile and restarting; 15, repairing and testing again |
| 3. Read what a log shows | 11, who did what; 14, an agent's log |
| 4. Decide whether a token is accepted | 14, a service's permission and an agent's. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 13, the identity token |
| 5. Explain a decision about permissions | 5, sudo rules; 6, what a service needs; 8, permissions on Windows. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 12, what closing an account cuts off |
| 6. Two earlier stages | The ones “To compare” names in that case |

The cases do not ask you to work out a one-time code, order a PAM file or check a repository's signature. Of that, the true or false test looks at what is taught in the classes this stage asks you to do, with its minimum per criterion.

## Where it comes from

- The six criteria come from the [stage plan](../tramo.json). Its assessment without help asks you to find and repair a machine that drifted from its table in more than one place, to say before each change what you expect, to read a log, decide two tokens, explain a decision about permissions and answer questions from two earlier stages.
- The three levels and the rule of grading only what is shown are those of the challenge rubrics ([Paths To's challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 5).
- Asking for the sentence that proves each box and writing down your confidence before comparing addresses a risk: a self-checklist without evidence can give false confidence. It is the rule of the validation kit in the same guide, section 10.
