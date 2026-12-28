---
original: 7fe0c5b8e9e1
---

# Checklist for Data networks

This is the stage's rubric, written as boxes you can observe. Use it after answering a [case](casos.md) or the [examiner](examinador.md):

- **With a case:** from what you wrote or recorded.
- **With the examiner:** from your own sentences, copied from the chat. You tick the boxes yourself.

**How to tick.**

1. Before comparing, write down your confidence from 1 (very little) to 5 (a lot) for each criterion.
2. Tick a box only if you can copy, next to it on your sheet, **the sentence or calculation of yours that shows it**. A box without a sentence does not count. Neither does something said in general, without using the case.
3. If your answer is a different one and the facts of the case support it, it counts. “To compare” has a reference answer, not the only one.
4. If the sentence states a fact or a calculation that the case's data contradicts, it does not tick the box, however well written it is. Nor does it if another sentence of yours on the same point contradicts it. Correcting it helps you learn; to tick it, show it again in another case. The prediction is the exception: it may not have come true, as long as you wrote it beforehand and say which assumption failed.
5. After ticking, compare with your confidence: where did you think you knew more than you showed?

Style, length and fluency earn nothing.

**Levels.** A criterion is **achieved** when all its “Achieved” boxes are ticked, and **outstanding** when the “Outstanding” box is ticked as well, done without being asked. If any “Achieved” box is missing, it stays at **not yet**.

**All six criteria are essential.** All six have to be achieved or outstanding in a new case **and** in its variant, on another day. The full rule, with the true or false test, is in the [assessment rule](README.md). There is no grade and no average: a criterion at “not yet” is not offset by another one at outstanding.

## 1. Follow the planned path · essential

Achieved:

- [ ] I said which network each machine I used is on, with the limits of the prefix or the comparison that shows it. <!-- c01 -->
- [ ] I said which machine the one that starts hands the frame to, and which way the reply comes back. <!-- c02 -->
- [ ] I named the rule that decides a request in the case, and why it matches or not. <!-- c03 -->

Outstanding:

- [ ] I pointed out a step on the path that the case's plan or rules fall short of showing. <!-- c04 -->

## 2. Read the evidence · essential

Achieved:

- [ ] For each capture I used, I said where it was taken and what it shows, with the line or the time. <!-- c05 -->
- [ ] I marked at least one thing that can be seen and one that I deduced, as different things. <!-- c06 -->
- [ ] I said something that one of the outputs does not prove. <!-- c07 -->

Outstanding:

- [ ] I said what you would see in a capture taken at a point the case does not include. <!-- c08 -->

## 3. Locate where it breaks · essential

Achieved:

- [ ] For each fault or wait in the case, I said how far the packet gets, with the fact that shows it. <!-- c09 -->
- [ ] I separated the faults: I said which machine or which part of the request each one affects. <!-- c10 -->
- [ ] I ruled out at least one stretch of the path or one machine, with an observation. <!-- c11 -->

Outstanding:

- [ ] I said whether one fault hides the other, adds to it or is independent, and which fact tells me. <!-- c12 -->

## 4. Separate two causes · essential

Achieved:

- [ ] I compared at least two causes that would give the same symptom in this case. <!-- c13 -->
- [ ] I chose an observation that comes out different depending on the cause, and said what it would give with each one. <!-- c14 -->
- [ ] I named the cause left standing and the fact that supports it. <!-- c15 -->
- [ ] I said which fact is missing to prove it or to promise that the fix is enough. <!-- c16 -->

Outstanding:

- [ ] I added a possible cause that neither the questions nor the proposals in the case name, and said which fact rules it out or leaves it open. <!-- c17 -->

## 5. Predict and check a change · essential

Achieved:

- [ ] Before reading “To compare”, I wrote down what I expected to see after the change on each machine or measurement the case asks about. <!-- c18 -->
- [ ] I said where my prediction comes from: the calculation, the route or the rule. <!-- c19 -->
- [ ] With the new fact, I said whether I was right and, if not, which assumption was wrong. <!-- c20 -->
- [ ] I said something the new fact does not show. <!-- c21 -->

Outstanding:

- [ ] I proposed another check, one the case did not include, for a doubt that was left open. <!-- c22 -->

## 6. Let through only what was planned · essential

Achieved:

- [ ] For each proposal in the case, I said what it achieves and what it does not. <!-- c23 -->
- [ ] I pointed out a proposal that lets through something that was not planned, with an example. <!-- c24 -->
- [ ] My fix allows only what the plan says: I named where from, where to and which port. <!-- c25 -->
- [ ] I chose a test that has to keep failing, and a control that shows it fails because of the filter. <!-- c26 -->

Outstanding:

- [ ] I said how I would go back if my fix goes wrong, or how I would find out if the fault comes back. <!-- c27 -->

## What to review if a criterion stayed at “not yet”

| Criterion | Classes of the stage |
|---|---|
| 1. Follow the planned path | 2, prefixes; 4, the route there and the route back; 14, which rule decides. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 3, who the frame is handed to |
| 2. Read the evidence | 7 and 8, ports, SYN and RST. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 9, repeats and waits; 16, who sent an RST |
| 3. Locate where it breaks | 4, whether the way there or the way back breaks; 8, what `ss` shows at each end. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 15, the router's two interfaces; 16, repairing one at a time |
| 4. Separate two causes | 4, what a silence says; 8, accepted, refused or no answer; 11, faults that look alike. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 5 and 6, more faults that look alike; 16, which test separates them |
| 5. Predict and check a change | 4, predicting the way there and the way back; 11, when each machine finds out. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 10, when each machine's settings change; 16, the log |
| 6. Let through only what was planned | 14, rules and state. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 15, the table and the rows that have to fail |

The cases do not ask you to locate bytes in a frame, work out an MTU or the speed of a connection, or read an HTTP response. Of that, the true or false test looks at what is taught in the classes this stage asks you to do, with its minimum per criterion.

## Where it comes from

- The six criteria come from the [stage plan](../tramo.json). Its objective asks you to follow a request, show with evidence at which point it breaks and let through only what was planned. Its assessment without help asks you to repair a network with more than one fault and to say before each change what you expect to observe.
- The three levels and the rule of grading only what is shown are those of the challenge rubrics ([Paths To's challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 5).
- Asking for the sentence that proves each box and writing down your confidence before comparing addresses a risk: a self-checklist without evidence can give false confidence. It is the rule of the validation kit in the same guide, section 10.
