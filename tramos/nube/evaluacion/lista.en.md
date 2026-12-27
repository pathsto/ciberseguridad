---
original: 2d13fac4b148
---

# Checklist for Cloud and container security

This is the stage's rubric, written as boxes you can observe. Use it after answering a [case](casos.md) or the [examiner](examinador.md):

- **With a case:** from what you wrote or recorded.
- **With the examiner:** from your own sentences, copied from the chat. You tick the boxes yourself.

**How to tick.**

1. Before comparing, write down your confidence from 1 (very little) to 5 (a lot) for each criterion.
2. Tick a box only if you can copy, next to it on your sheet, **the sentence or fact of yours that shows it**. A box without a sentence does not count. Neither does something said in general, without using the case.
3. If your answer is a different one and the facts of the case support it, it counts. “To compare” has a reference answer, not the only one.
4. If the sentence states a fact that the case's data contradicts, it does not tick the box, however well written it is. Nor does it if another sentence of yours on the same point contradicts it. Correcting it helps you learn; to tick it, show it again in another case. What you predicted is the exception: the results of the eight requests and the ones that were going to change. There can be up to two mistakes there, if you wrote them before comparing and say which line you misread in each one.
5. After ticking, compare with your confidence: where did you think you knew more than you showed?

Style, length and fluency earn nothing.

**Levels.** A criterion is **achieved** when all its “Achieved” boxes are ticked, and **outstanding** when the “Outstanding” box is ticked as well, done without being asked. If any “Achieved” box is missing, it stays at **not yet**.

**All six criteria are essential.** All six have to be achieved or outstanding in a new case **and** in its variant, on another day. The full rule, with the true or false test, is in the [assessment rule](README.md). There is no grade and no average: a criterion at “not yet” is not offset by another one at outstanding.

## 1. Decide the requests · essential

Achieved:

- [ ] I wrote the eight results before comparing, and six or more match. <!-- c01 -->
- [ ] For each request I got right that was allowed or forbidden, I named the line or the list that decides it. If it could not be evaluated, I said what stopped it. <!-- c02 -->
- [ ] For the two rejected requests, I said in which one adding an `Allow` is enough and in which it is not, and why. <!-- c03 -->
- [ ] For each difference from the data, I wrote which line I misread. If there was none, I wrote that down. <!-- c04 -->

Outstanding:

- [ ] I added a request the case does not have, one that would show an excess permission, with the result it gives today. <!-- c05 -->

## 2. Go back to what was decided · essential

Achieved:

- [ ] I named every difference that shows today and, for each one, whether it goes back or stays. <!-- c06 -->
- [ ] I relied on the written request: whether it is approved, whether it is still valid, whether it says exactly that and whether it breaks another decision. If there is no request, I said so. <!-- c07 -->
- [ ] In question (b), I said which two pieces come together, and who reaches what if that change is made. <!-- c08 -->
- [ ] In my order, each place has its reason: who reaches what today, or which work is cut off. If something is open to anyone, it goes first, and nothing is uncovered before closing what was underneath. <!-- c09 -->
- [ ] I predicted which requests change their result after the fixes. For each one I got wrong, I said what I misread. <!-- c10 -->
- [ ] I said what I do or what I write with the command's answer in question (e), and something that answer does not tell me. <!-- c11 -->

Outstanding:

- [ ] I added a test so that one of these changes does not slip past again, and said how I check that the test warns me. <!-- c12 -->

## 3. The container and an agent's code · essential

Achieved:

- [ ] I named the limits that were lost, including those lost by not writing anything. <!-- c13 -->
- [ ] For each one I said what comes within reach and which option I change, without removing something the program needs. <!-- c14 -->
- [ ] I answered whether what someone in the case says is true, with the field or the fact I rely on. <!-- c15 -->
- [ ] I said whether a container is enough for the agent's code, with the reason: whose the kernel is and how far that code is trusted. <!-- c16 -->
- [ ] I separated that from what the program is given: I said which folder or which key I take away, because another kind of separation does not protect it. <!-- c17 -->

Outstanding:

- [ ] I said how I would check that the program still does its job after taking something away. <!-- c18 -->

## 4. The log · essential

Achieved:

- [ ] All five sentences have one of the three verdicts: the log shows it, the log contradicts it or it can't be known. <!-- c19 -->
- [ ] For the ones the log shows or contradicts, I quoted the event and the field, or why an absence is enough as proof. <!-- c20 -->
- [ ] For the ones that can't be known, I said which fact is missing. <!-- c21 -->
- [ ] I did not say which person did something if the log shows only an identity or a session. <!-- c22 -->
- [ ] I rewrote the ones that do not hold, without claiming more than there is. <!-- c23 -->

Outstanding:

- [ ] I said what I would change in the configuration to be able to answer, next time, one of the ones that can't be known. <!-- c24 -->

## 5. The provider · essential

Achieved:

- [ ] For each of the four tasks I said whose it is, according to what was contracted. Where the contract is not enough, I wrote the question instead of assuming. <!-- c25 -->
- [ ] For the other three I said whether I check it or ask for it, and with what evidence. <!-- c26 -->
- [ ] For each piece of evidence, I said something it does not show. <!-- c27 -->
- [ ] I answered the sentence in question (b) with what that evidence lets me say. <!-- c28 -->

Outstanding:

- [ ] I said, without being asked, what I would do while the provider does not answer. <!-- c29 -->

## 6. Use the earlier stages · essential

Achieved:

- [ ] I answered everything the two questions ask, with the facts of the case and not only with a definition. <!-- c30 -->
- [ ] For each one I gave the reason, with an idea from the stage it comes from. <!-- c31 -->

Outstanding:

- [ ] I added, without being asked, a limit of one of those two tools in this case. <!-- c32 -->

## What to review if a criterion stayed at “not yet”

| Criterion | Classes in the stage |
|---|---|
| 1. Decide the requests | 2, how it is decided, the wildcards and the fact that does not come; 5, the policy, the list and the block |
| 2. Go back to what was decided | 8, the four questions, the two pieces and the order; 3, the ways to trim and the table with both sides; 4, if the difference is in a credential |
| 3. The container and an agent's code | 6, the limits, what comes within reach and when it is not enough |
| 4. The log | 7, who is “who” and the three verdicts |
| 5. The provider | 1, the four tasks, and checking or asking |
| 6. Use the earlier stages | The ones “To compare” names, in answer 6 of your case |

The cases do not ask about signed links or about the steps to change a key without cutting off the work. The true or false test looks at that, with its minimum per criterion.

## Where it comes from

- The six criteria come from the [stage plan](../tramo.json): its assessment without help asks you to decide access requests, find and fix what changed, explain what is up to the provider, what can be claimed from the log and whether a container is enough for an agent's code, and answer questions from two earlier stages.
- The three levels and the rule of grading only what is shown are those of the challenge rubrics ([Paths To's challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 5).
- Asking for the sentence that proves each box and writing down your confidence before comparing addresses a risk: a self-checklist without evidence can give false confidence. It is the rule of the validation kit in the same guide, section 10.
