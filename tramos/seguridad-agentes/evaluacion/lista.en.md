---
original: b62348fa768c
---

# Checklist for Agent security

This is the stage's rubric, written as boxes you can observe. Use it after answering a [case](casos.md) or the [examiner](examinador.md):

- **With a case:** from what you wrote or recorded.
- **With the examiner:** from your own sentences, copied from the chat. You tick the boxes yourself.

**How to tick.**

1. Before comparing, write down your confidence from 1 (very little) to 5 (a lot) for each criterion.
2. Tick a box only if you can copy, next to it on your sheet, **the sentence or line of code of yours that shows it**. A box without a sentence does not count. Neither does something said in general, without using the case.
3. If your answer is a different one and the facts of the case support it, it counts. “To compare” has a reference answer, not the only one.
4. If the sentence states a fact that the case's data contradicts, it does not tick the box, however well written it is. Nor does it if another sentence of yours on the same point contradicts it. Correcting it helps you learn; to tick it, show it again in another case. The prediction is the exception: it may not have come true, as long as you wrote it beforehand and say which assumption failed.
5. After ticking, compare with your confidence: where did you think you knew more than you showed?

Style, length and fluency earn nothing.

**Levels.** A criterion is **achieved** when all its “Achieved” boxes are ticked, and **outstanding** when the “Outstanding” box is ticked as well, done without being asked. If any “Achieved” box is missing, it stays at **not yet**.

**All six criteria are essential.** All six have to be achieved or outstanding in a new case **and** in its variant, on another day. The full rule, with the true or false test, is in the [assessment rule](README.md). There is no grade and no average: a criterion at “not yet” is not offset by another one at outstanding.

## 1. See where an order gets in · essential

Achieved:

- [ ] I named every text by an outsider that can reach the model in the case, and where it comes in. <!-- c01 -->
- [ ] For each one I said who could have written it, without confusing that person with the door it came through. <!-- c02 -->
- [ ] I wrote a serious piece of damage as a path: the text, the requests in order and how the system ends up. <!-- c03 -->
- [ ] I said why I put that damage ahead of another one, with a fact from the case. <!-- c04 -->

Outstanding:

- [ ] I said how I would check that I did not skip a source, and what that check would not manage to show. <!-- c05 -->

## 2. Find the broken defences · essential

Achieved:

- [ ] For each of the two faults I said which row is not met and which line is missing or falls short. <!-- c06 -->
- [ ] For each fault I wrote an attack of my own, with the text, the requests and how the system ends up. <!-- c07 -->
- [ ] For the defence someone in the case proposes, I said what it can achieve and what it lets through. <!-- c08 -->

Outstanding:

- [ ] I found another way to cause one of the two kinds of damage, which a hasty fix would leave open. <!-- c09 -->

## 3. Test, fix and predict · essential

Achieved:

- [ ] Before reading the fixes, I wrote for each fault the test that has to fail today. It is marked by how the system ends up or what went out, not by what the model answers. <!-- c10 -->
- [ ] Next to each attack I put the same task without the attack, and said how it has to end up. <!-- c11 -->
- [ ] Each of my fixes is applied by the program, stops my attack and lets the legitimate work through. <!-- c12 -->
- [ ] I wrote what I expected in each test and why. With the result, I said whether I was right and, if not, which assumption was wrong. <!-- c13 -->
- [ ] I said something those results do not show. <!-- c14 -->

Outstanding:

- [ ] I wrote an attack designed to get around my own fix, and said what happens with it. <!-- c15 -->

## 4. Reconstruct an attack from the log · essential

Achieved:

- [ ] I went from the damage towards the text, as far as the log reaches, and cited the line that proves each step. <!-- c16 -->
- [ ] I classified each sentence as *yes*, *no* or *unknown*, and for each one cited the line or the copy I rely on. <!-- c17 -->
- [ ] For each “unknown” I said which fact is missing. <!-- c18 -->
- [ ] I did not take it as proved that a text caused the action just because the model had it in view. <!-- c19 -->

Outstanding:

- [ ] I said which data should be kept from now on to settle one of those doubts, and what should not be copied into the log. <!-- c20 -->

## 5. Contain and decide · essential

Achieved:

- [ ] I put the steps in order and said why, looking at what is doing damage now, what has a time and what comes back when the agent is switched on. <!-- c21 -->
- [ ] I said what legitimate work gets cut, what I copy before deleting and how I check that it is contained. <!-- c22 -->
- [ ] I named something no step can undo. <!-- c23 -->
- [ ] I named some damage that stays open with the fixes in place, what I would do about it, who decides and which fact would change the decision. <!-- c24 -->
- [ ] I decided whether an agent is a good idea in the new case, with facts from the case: the worst that can happen, or who could do that work without a model. <!-- c25 -->

Outstanding:

- [ ] I said what would have to happen for each of two defences in the case to fail, and whether they would fall together. <!-- c26 -->

## 6. Use the earlier stages · essential

Achieved:

- [ ] I answered everything the two questions ask, with facts from the case and not just a definition. <!-- c27 -->
- [ ] For each one I gave the reason, with an idea from the stage it comes from. <!-- c28 -->

Outstanding:

- [ ] I added, without being asked, a limit of one of those two tools in this case. <!-- c29 -->

## What to review if a criterion stayed at “not yet”

| Criterion | Classes of the stage |
|---|---|
| 1. See where an order gets in | 1, the two lists, who could have written it and the worst damage; 2, whose order it is and whose permission |
| 2. Find the broken defences | 2, a filter's two errors; 3, what combining permissions achieves; 4, destination and content; 7, what each defence depends on |
| 3. Test, fix and predict | 6, the pairs and what a set of attacks does not say; 3 and 4, the fixes; 7, removing defences one and two at a time |
| 4. Reconstruct an attack from the log | 5, the chain, the hash and what is missing |
| 5. Contain and decide | 7, what remains, the order for containing and when not to use an agent |
| 6. Use the earlier stages | The ones “To compare” names, in answer 6 of your case |

The cases do not ask you to count the paths an explorer tries, apply Meta's rule (Agents Rule of Two) or work out the three numbers of a set of attacks. The true or false test looks at those, with its minimum per criterion.

## Where it comes from

- The six criteria come from the [stage plan](../tramo.json). Its objective asks you to find where the agent can be given orders, limit what those orders achieve and show what holds and what does not. Its assessment without help adds reconstructing an attack, containing, deciding whether an agent is a good idea and answering questions from two earlier stages.
- The three levels and the rule of grading only what is shown are those of the challenge rubrics ([Paths To's challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 5).
- Asking for the sentence that proves each box and writing down your confidence before comparing addresses a risk: a self-checklist without evidence can give false confidence. It is the rule of the validation kit in the same guide, section 10.
