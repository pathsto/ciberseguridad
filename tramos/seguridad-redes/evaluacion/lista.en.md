---
original: 8350ff624c6e
---

# Checklist for Network security and monitoring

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

## 1. Write what you expect before looking · essential

Achieved:

- [ ] I wrote which requests had to get through and which did not, before seeing the results. <!-- c01 -->
- [ ] For each request that had to get through, I said which planned row allows it. <!-- c02 -->
- [ ] I said which requests had to raise a notice, and which did not. <!-- c03 -->

Outstanding:

- [ ] I pointed out an access or a notice that needs checking and that none of the requests in the round tests. <!-- c04 -->

## 2. Locate the three faults · essential

Achieved:

- [ ] I found the rule too many in the filter and the request that shows it. <!-- c05 -->
- [ ] I found which traffic the sensor does not see and the line or the location that explains it. <!-- c06 -->
- [ ] I found why an alert does not arrive, and at which step it is cut. <!-- c07 -->
- [ ] For the sensor fault and the alert fault, I quoted two facts that close in on the cut: where the request is and where it no longer is. <!-- c08 -->
- [ ] I said why the sensor tests came out fine even though there were faults. <!-- c09 -->

Outstanding:

- [ ] I said how to make a sensor test notice one of the three faults. <!-- c10 -->

## 3. Fix, predict and test again · essential

Achieved:

- [ ] I wrote a fix for each fault, and none of them lets through something that was not planned or cuts something that was. <!-- c11 -->
- [ ] Before reading “To compare”, I wrote what I expected in each round the case asks about, and where it comes from: the rule, the sensor's location or the script. <!-- c12 -->
- [ ] With the new fact, I said whether I was right and, if not, which assumption failed. <!-- c13 -->
- [ ] I said something the new fact does not show. <!-- c14 -->
- [ ] I named what has to be tested again: something allowed, something forbidden and something that has to raise a notice. <!-- c15 -->

Outstanding:

- [ ] I said how I would go back if a fix cuts something necessary. <!-- c16 -->

## 4. Tell the incident with quotes · essential

Achieved:

- [ ] I told the facts in order and quoted the line for each one. <!-- c17 -->
- [ ] I converted the times to the same reference and showed the calculation. <!-- c18 -->
- [ ] I joined different records through something they share, such as the address, the port or the time, and named it. <!-- c19 -->
- [ ] I said something those records fall short of saying. <!-- c20 -->

Outstanding:

- [ ] I said which mistake someone would have made without checking the time, the lease or the place of the capture. <!-- c21 -->

## 5. Separate what is proven from what is suspected · essential

Achieved:

- [ ] I classified the five sentences, and no line in the case contradicts my classification. <!-- c22 -->
- [ ] For the proven and the refuted ones, I quoted the line that shows it. <!-- c23 -->
- [ ] For the compatible ones, I gave another explanation the facts also allow. <!-- c24 -->
- [ ] For one compatible sentence, I chose a record that would decide it and said why it gathers less data about people than another one. <!-- c25 -->

Outstanding:

- [ ] I rewrote one of the sentences that is not proven so that it says only what the records show. <!-- c26 -->

## 6. Use ideas from two earlier stages · essential

Achieved:

- [ ] I answered the Data networks question with the case's addresses, machines or packets. <!-- c27 -->
- [ ] I answered the Introduction to security question with an example from the case. <!-- c28 -->
- [ ] I answered every part of both questions. <!-- c29 -->

Outstanding:

- [ ] I connected one of the two answers with one of the three faults or with the incident, without the question asking for it. <!-- c30 -->

## What to review if a criterion stayed at “not yet”

| Criterion | Classes of the stage |
|---|---|
| 1. Write what you expect before looking | 1, who uses each service; 2, what can be reached. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 15, the test table |
| 2. Locate the three faults | 4 and 5, inbound and outbound rules; 8, what passes through the sensor. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 7, what each place sees; 12 and 13, rules and exceptions; 15, the five steps |
| 3. Fix, predict and test again | 4, before and after. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 13, what is lost by silencing; 15, testing everything again |
| 4. Tell the incident with quotes | 8, flows; 9, leases, queries and time zones. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 7, clocks and zones |
| 5. Separate what is proven from what is suspected | 9, what each record proves; 14, what you write about an alert. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 10, what encrypted traffic proves |
| 6. Use ideas from two earlier stages | The class numbers are in the case's “To compare” |

The cases do not ask you to work out a baseline, compare ARP replies or read a tunnel's configuration. Of that, the true or false test looks at what is taught in the classes this stage asks you to do, with its minimum per criterion.

## Where it comes from

- The six criteria come from the [stage plan](../tramo.json). Its assessment without help asks you to write what you expect, find three faults, repair them, explain an incident, separate what is proven from what is suspected and answer questions from two earlier stages.
- The three levels and the rule of grading only what is shown are those of the challenge rubrics ([Paths To's challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 5).
- Asking for the sentence that proves each box and writing down your confidence before comparing addresses a risk: a self-checklist without evidence can give false confidence. It is the rule of the validation kit in the same guide, section 10.
