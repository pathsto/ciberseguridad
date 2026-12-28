---
original: 0089aee35b49
---

# Checklist for Applied cryptography

This is the stage's rubric, written as boxes you can observe. Use it after answering a [case](casos.md) or the [examiner](examinador.md):

- **With a case:** from what you wrote, ran or recorded.
- **With the examiner:** from your own sentences, copied from the chat. You tick the boxes yourself.

**How to tick.**

1. Before comparing, write down your confidence from 1 (very little) to 5 (a lot) for each criterion.
2. Tick a box only if you can copy, next to it on your sheet, **the sentence, test, output or calculation of yours that shows it**. A box without that does not count. Neither does something said in general, without using the case.
3. If your answer is a different one and the facts of the case support it, it counts. “To compare” has a reference answer, not the only one.
4. If the sentence says something that the program or the case's data contradicts, it does not tick the box, however well written it is. Nor does it if another sentence of yours on the same point contradicts it. Correcting it helps you learn; to tick it, show it again in another case. The prediction is the exception: it may not have come true, as long as you wrote it beforehand and say which assumption failed.
5. After ticking, compare with your confidence: where did you think you knew more than you showed?

Style, length and fluency earn nothing.

<!-- con-niveles
**If you're doing only the essential classes:** choose the pair A and A2. B and B2 are for the full version. If something is left at “not yet”, don't go on to B: review, and ask your assistant for a new case and its variant on classes 1, 5, 6, 7, 8, 9, 11 and 12, with the same six criteria. Or wait a few weeks and solve A and A2 again without looking at what you wrote. Either way counts, as long as the case and its variant are done on different days.
-->

**Levels.** A criterion is **achieved** when all its “Achieved” boxes are ticked, and **outstanding** when the “Outstanding” box is ticked as well, done without being asked. If any “Achieved” box is missing, it stays at **not yet**.

**All six criteria are essential.** All six have to be achieved or outstanding in a new case **and** in its variant, on another day. The full rule, with the true or false test, is in the [assessment rule](README.md). There is no grade and no average: a criterion at “not yet” is not offset by another one at outstanding.

## 1. Read the program and say which promise it breaks · essential

Achieved:

- [ ] I found at least two different faults in the program, and for each one I pointed to the line that causes it or to what is missing. <!-- c01 -->
- [ ] For each one I said which promise of the case it breaks. <!-- c02 -->
- [ ] For each one I said what someone would do to take advantage of it, without assuming they guess a key or break the algorithm. <!-- c03 -->
- [ ] I named one good decision and what it prevents. <!-- c04 -->

Outstanding:

- [ ] I found all the faults that “To compare” names before reading it and before running anything. <!-- c05 -->

## 2. Write the test that has to fail · essential

Achieved:

- [ ] Before touching the program, I wrote a test for each fault I found, or said which line gives it away and why no result shows it. <!-- c06 -->
- [ ] Each test has a control that has to pass, and changes a single thing with respect to that control. <!-- c07 -->
- [ ] I wrote what a well-made program gives and what I thought this one would give. <!-- c08 -->

Outstanding:

- [ ] I named a test that looks useful and that this program already passes, and said why it does not see the fault. <!-- c09 -->

## 3. Fix and check · essential

Achieved:

- [ ] I ran each test before and after the fix, or followed it on paper and wrote “read”, and compared the result with what I had written. <!-- c10 -->
- [ ] After the fix, my tests give what a well-made program has to give, and the controls still pass. <!-- c11 -->
- [ ] My fix uses pieces from the library or those that were already there, without inventing an algorithm. <!-- c12 -->
- [ ] I said something that is not shown even if all the tests pass. <!-- c13 -->

Outstanding:

- [ ] I said whether one fix changes the result of another test or they are independent, and which output tells me. <!-- c14 -->

## 4. Choose tools and say what is left unprotected · essential

Achieved:

- [ ] For each request I said what has to be protected and against whom. <!-- c15 -->
- [ ] For each request I chose a tool, or none, and said who holds each key, if there is one. <!-- c16 -->
- [ ] In at least one, I said why another known tool is not enough or is not needed. <!-- c17 -->
- [ ] For each tool I chose, I said something that is left unprotected. <!-- c18 -->

Outstanding:

- [ ] I said which fact of the case, if it were different, would make me choose another tool. <!-- c19 -->

## 5. Predict what happens with an exposed key or a repeated nonce · essential

Achieved:

- [ ] Before reading “To compare”, I wrote what I expected in each situation the case asks about. <!-- c20 -->
- [ ] I said where each prediction comes from: who holds which key, or which value was repeated. <!-- c21 -->
- [ ] With the fact, I said whether I was right and, if not, which assumption was wrong. <!-- c22 -->
- [ ] I said what is not solved by changing the key or the nonce, or what else has to be done. <!-- c23 -->

Outstanding:

- [ ] I proposed another test, not in the case, for a doubt that was left open, and said what I expect from it. <!-- c24 -->

## 6. Use ideas from two earlier stages · essential

Achieved:

- [ ] I answered both questions, and both answers are supported by a calculation, a trace or a fact. <!-- c25 -->
- [ ] I showed the steps of one and the reason for the other: I did not give only the result. <!-- c26 -->
- [ ] I used one of the two to say something about the case or about the tool behind it. <!-- c27 -->

Outstanding:

- [ ] In another question of the case I used an idea from an earlier stage that nobody asked me for, and said which one. <!-- c28 -->

## What to review if a criterion stayed at “not yet”

| Criterion | Classes of the stage |
|---|---|
| 1. Read the program and say which promise it breaks | 5, 6, 7 and 11, what each piece promises. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 4, what a MAC promises; 15, faults that cannot be seen; 16, the table of fields |
| 2. Write the test that has to fail | 1, 5 and 11, the smallest test for each wrong statement, in the solution to the guide with errors. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 15, the test and its control; 16, changing a single thing |
| 3. Fix and check | 5, fixing and running the same test again, in the practice. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 15, fix and repeat; 16, use, move or remove |
| 4. Choose tools and say what is left unprotected | 1, against whom and who holds the key; 5 and 11, one by one. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 3, 4 and 10, the other tools; 16, what is not needed |
| 5. Predict what happens with an exposed key or a repeated nonce | 6, nonces; 8, derived keys; 11 and 12, retired keys. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 13, what changes and what cannot be recovered |
| 6. Use ideas from two earlier stages | The classes of the other stages that “To compare” names. In case A, the remainder calculation is also in class 9 of this stage |

The cases do not ask you to count attempts or bits, check a certificate chain or put together an inventory of algorithms. Of that, the true or false test looks at what is taught in the classes this stage asks you to do, with its minimum per criterion.

## Where it comes from

- The six criteria come from the assessment without help in the [stage plan](../tramo.json): reading a program with more than one fault and saying which promise each one breaks; writing, before fixing, which test should fail; running them before and after; choosing tools and saying what is left unprotected; predicting the effect of repeating a nonce or exposing a key; and answering questions from two earlier stages.
- The three levels and the rule of grading only what is shown are those of the challenge rubrics ([Paths To's challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 5).
- Asking for the sentence that proves each box and writing down your confidence before comparing addresses a risk: a self-checklist without evidence can give false confidence. It is the rule of the validation kit in the same guide, section 10.
