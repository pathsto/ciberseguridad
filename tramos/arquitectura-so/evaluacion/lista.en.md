---
original: 32d4c02a17c3
---

# Checklist for Computer Architecture and Operating Systems

This is the stage's rubric, written as boxes you can observe. Use it after answering a [case](casos.md) or the [examiner](examinador.md):

- **With a case:** from what you wrote or recorded.
- **With the examiner:** from your own sentences, copied from the chat. You tick the boxes yourself.

**How to tick.**

1. Before comparing, write down your confidence from 1 (very little) to 5 (a lot) for each criterion.
2. Tick a box only if you can copy, next to it on your sheet, **the sentence or calculation of yours that shows it**. A box without a sentence does not count. Neither does something said in general, without using the case.
3. If your answer is a different one and the facts of the case support it, it counts. “To compare” has a reference answer, not the only one.
4. If the sentence states a fact or a calculation that the case's data or “To compare” contradicts, it does not tick the box, however well written it is. Nor does it if another sentence of yours on the same point contradicts it. Correcting it helps you learn; to tick it, show it again in another case. The prediction is the exception: it may not have come true, as long as you wrote it beforehand and say which assumption failed.
5. After ticking, compare with your confidence: where did you think you knew more than you showed?

Style, length and fluency earn nothing.

**Levels.** A criterion is **achieved** when all its “Achieved” boxes are ticked, and **outstanding** when the “Outstanding” box is ticked as well, done without being asked. If any “Achieved” box is missing, it stays at **not yet**.

**All five criteria are essential.** All five have to be achieved or outstanding in a new case **and** in its variant, on another day. The full rule, with the true or false test, is in the [assessment rule](README.md). There is no grade and no average: a criterion at “not yet” is not offset by another one at outstanding.

## 1. Read the evidence · essential

Achieved:

- [ ] I named what each output I used shows, with the line or the number from the case. <!-- c01 -->
- [ ] I said which program, process, file or folder has the problem, and which fact tells me. <!-- c02 -->
- [ ] I marked at least one thing that can be seen and one that I deduced, as different things. <!-- c03 -->

Outstanding:

- [ ] I said what one of the case's outputs falls short of showing. <!-- c04 -->

## 2. Separate the causes · essential

Achieved:

- [ ] I compared at least two causes that would give the same symptom in this case. <!-- c05 -->
- [ ] I chose an output that comes out different depending on the cause, and said what it would give with each one. <!-- c06 -->
- [ ] I named the cause left standing and the fact from the case that supports it. If the case asks for a calculation, I did it and it fits the data. <!-- c07 -->

Outstanding:

- [ ] I added a possible cause that neither the questions nor the proposals in the case name, and said which fact rules it out or leaves it open. <!-- c08 -->

## 3. Repair · essential

Achieved:

- [ ] I proposed a change that acts on the cause, and not only on the symptom. <!-- c09 -->
- [ ] I separated what I would do today to recover the service from what stops it coming back. <!-- c10 -->
- [ ] For each proposal in the case, I said what it achieves and what it does not. <!-- c11 -->
- [ ] My fix does not delete data or open more permissions than needed, and I said what I would save before touching anything. <!-- c12 -->

Outstanding:

- [ ] I said how I would go back if my fix goes wrong, or how I would find out if the failure comes back. <!-- c13 -->

## 4. Explain the mechanism · essential

Achieved:

- [ ] I explained why it happens, with what the kernel, the process, the file or the mount do in this case. <!-- c14 -->
- [ ] I explained why something similar does work, or used to work, with the same mechanism. <!-- c15 -->
- [ ] I used the case's terms (process, thread, descriptor, inode, link, mount) without swapping one for another. <!-- c16 -->

Outstanding:

- [ ] I used the same explanation to say what would happen in a situation the case does not include. <!-- c17 -->

## 5. Predict and check · essential

Achieved:

- [ ] Before reading “To compare”, I wrote down what I expected to see, with a number, a text or a relationship that could turn out wrong. <!-- c18 -->
- [ ] I said where my prediction comes from: the calculation or the step in the mechanism. <!-- c19 -->
- [ ] With the new fact, I said whether I was right and, if not, which assumption was wrong. <!-- c20 -->
- [ ] I said something the new fact does not show. <!-- c21 -->

Outstanding:

- [ ] I proposed another check, one the case did not include, for a doubt that was left open. <!-- c22 -->

## What to review if a criterion stayed at “not yet”

| Criterion | Classes of the stage |
|---|---|
| 1. Read the evidence | 4, what `ps` and its columns say; 7, what a `strace` trace shows; 8, names and inodes; 13, what a server answers. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 5, threads in `ps` |
| 2. Separate the causes | 8, the disk that does not empty; 9, permissions along a path; 13, written, loaded and at boot. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 15, what changes between two machines; 16, “A test that separates, one change at a time” |
| 3. Repair | 9, the smallest change that is enough; 11, exit codes in Bash; 13, writing down each change. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 14, scripts that can be run twice; 16, the nursery practice |
| 4. Explain the mechanism | 4, processes; 7, descriptors; 8, files and links; 10, containers. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 5, threads; 6, processes on Windows and Linux |
| 5. Predict and check | 13, the check that counts and the picture from before. <!-- con-niveles To go deeper:--><!-- sin-niveles -->Also:<!-- /sin-niveles --> 15, checking on another machine; 16, “The oral's three steps” |

The cases do not ask for cache calculations, page tables, Windows or PowerShell. Of that, the true or false test looks at what is taught in the classes this stage asks you to do, with its minimum per criterion.

## Where it comes from

- The five criteria come from what [the stage plan](../tramo.json) asks for: how to isolate the cause of a system failure and which test tells you whether the repair worked, and its assessment without help, which asks you to diagnose and repair, explain a decision, predict the effect of a change and check it.
- The three levels and the rule of grading only what is shown are those of the challenge rubrics ([Paths To's challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 5).
- Asking for the sentence that proves each box and writing down your confidence before comparing addresses a risk: a self-checklist without evidence can give false confidence. It is the rule of the validation kit in the same guide, section 10.
- Feedback by criterion, saying what was missing and what to review instead of giving just a grade, follows Hattie and Timperley (2007), [The Power of Feedback](https://doi.org/10.3102/003465430298487).
