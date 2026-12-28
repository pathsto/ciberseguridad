---
original: 1ede9ca267e5
---

# Introduction to Security assessment

Five pieces to check what you learned in the stage's 16 classes, without a teacher. None requires a paid service. They follow the guide's validation kit: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 10.

| Piece | What it is | Who marks it |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | A bank of 127 true or false statements, with “I don't know” as an option. Each attempt draws 60, 4 from each criterion. It measures whether you recognize an idea, not whether you can use it. | The site, on its own |
| [`casos.md`](casos.md) | Three new cases, each with a variant for another day. Each case mixes different classes and has eight questions, one per criterion of the checklist. In the fifth you have to choose which control applies. In the last three you draw the system, look for three threats and defend which one comes first. At the end there are two new facts to check what you said. | You, with the checklist |
| [`lista.md`](lista.md) | The rubric as boxes you can observe. Each box is ticked only if you copy next to it the sentence of yours that shows it. | You |
| [`examinador.md`](examinador.md) | **Optional.** A text to paste into the chat of your own AI assistant (a free one works too). It gives you an oral exam with new cases or a 30-minute rehearsal of the final assessment, asks follow-up questions and gives you feedback quoting you. It does not decide whether you passed. | Your assistant, as a suggestion |
| [`validar-proyecto.en.md`](validar-proyecto.en.md) | A prompt for your assistant to look at your project objective by objective, and a short checklist to do it without an assistant. | You, with that help |

## The criteria

The true or false test has **one criterion for each class from 1 to 14, and one more for reviewing and finishing a model**, so the result tells you what to review. Some also ask about an idea from another class:

| Criterion | Prefix | Classes |
|---|---|---|
| Assets, properties and the permissions a task needs | `vf-cia` | 1 |
| Motive, opportunity and evidence | `vf-adv` | 2 |
| Risk, responses and recovery | `vf-rie` | 1 and 3 |
| Authorization and scope | `vf-ley` | 4 |
| Passwords, factors and account recovery | `vf-aut` | 1 and 5 |
| What each observer sees and what TLS covers | `vf-red` | 6 |
| Permissions, queries and output on the web | `vf-web` | 7 |
| Deceptive requests and how to check them | `vf-ing` | 8 |
| Malware, ransomware and recovery | `vf-mal` | 9 |
| Diagram and trust boundaries | `vf-dia` | 10 |
| Threats with STRIDE | `vf-str` | 11 |
| Attack trees and priority | `vf-arb` | 12 |
| Agents, untrusted text and permissions | `vf-age` | 13 |
| Layers and least privilege | `vf-cap` | 14 |
| Roles, reviewing and finishing a model | `vf-rev` | 11, 12, 14, 15 and 16 |

The checklist and the cases use **eight criteria**, all of them **essential**. The first four follow classes 1 to 4. The fifth brings classes 5 to 8 and class 13 together, because in a new case the hard part is choosing which of their controls applies. The last three are those of the stage's final assessment, and bring classes 9 to 14 together:

1. What is protected.
2. Who could and what is on record.
3. Risk and what to do.
4. Within the permission.
5. The control that applies.
6. The system in a diagram.
7. Three threats.
8. Which one first, and with which layers.

## In what order

1. **Retrieve.** Take the true or false test until you pass it, with at least a day between one attempt and the next. If a criterion is flagged for review, review those classes before going on.
2. **New case.** Solve a case from [`casos.md`](casos.md) without notes and keep what you wrote. Write down how confident you are in each answer (from 1 to 5) before comparing.
3. **Check against evidence.** Read “To compare”, stopping to write where it asks you to, and tick the [checklist](lista.md). A box counts only with your own sentence copied next to it. Then compare what you ticked with the confidence you had written down.
4. **Variant, another day.** At least one day later, solve the variant of the same case and check again with a fresh checklist.
5. **If something stayed at “not yet”.** Review the classes the checklist names and try another case, the examiner, or a new case you ask your assistant for.

**How long it takes (an estimate, not measured yet).** The test, between 30 and 40 unhurried minutes, plus about 10 to read the explanations. A case in writing, between two and two and a half hours including the checklist. You can split it after question 5.

The examiner is there to practise more and to get follow-up questions, but it does not replace the checklist or decide anything.

Passing one case and its variant is enough for the rule below. If you are only going to do one pair, choose C: it is the closest to what the final assessment asks for.

## When the stage counts as passed for you

The stage counts as passed for you when both things hold:

- **All eight criteria at “achieved” or “outstanding”**, with evidence copied into the checklist, **in a new case and in its variant**, solved on different days.
- **The true or false test passed** (49 points or more out of 60, and at least 2 in each criterion), separately. The minimum per criterion is not redundant: the checklist brings several classes together in criteria 5, 7 and 8, and each pair of cases asks for only some of their controls. What secures each class one by one is its minimum in the test.

There is no averaging: a criterion at “not yet” is not offset by another at “outstanding” or by a good score on the test. The examiner's feedback does not count for this rule, either for or against.

The threshold of 49 points out of 60 (almost 82 % of the points, close to the pilot's 16 out of 20) and the minimum of 2 per criterion are Paths To design decisions, not thresholds set by research. They will be adjusted when there is data from the people taking the stage.

**If you had already done the assessment when it covered classes 1 to 7.** Your saved attempts are still there. If the test you passed had no statements from classes 8 to 16, take a new one: that one is not enough for this rule. Cases A and B and their variants are the same, with three more questions at the end. Those three criteria need a new attempt.

## What you validate separately

**Nobody else has to pass you.** The rule above says whether you can move on, and you meet it on your own. You also validate the project and the final assessment in [`tramo.json`](../tramo.json) yourself:

- **The project:** the threat model of an everyday system that you choose, published with its verification report. Validate it with the prompt in [`validar-proyecto.en.md`](validar-proyecto.en.md), which you paste into your assistant, or with the short checklist on that same page. Then you decide whether it is done. It is not part of the rule above.
- **The final assessment:** 30 minutes without help with a system you have not seen. You draw its diagram, find three threats and defend which one you would deal with first. Those are questions 6 to 8 of the cases. You do them against the clock, out loud or in writing, and mark yourself with the [checklist](lista.md). If you want follow-up questions, use the [examiner](examinador.md).
- **The challenges:** problems with no steps or hints, for practice. There is one today, [Audit a workshop's server](../desafios/01-auditar-taller/consigna.md), on classes 1 to 3. You validate them yourself too. They do not hold back “passed for you” or anything that comes next. My progress, on the site, shows whether you marked its tests as passed, but it does not ask for that to count the stage as passed.

**Cordel Azul does not count as your project.** It is class 16's prepared system and it is there for practice, but its full reference is published. The cases in this kit do not count either, for the same reason. If you do not have a system of your own, choose another one: a fictional one you make up yourself, or a disposable one that you set up for practice and can delete.

## The true or false test

**What it measures.** Whether you recognize an affected property, a permission that falls short, a STRIDE category, a path that is cut or what a control covers when you see it in a short case. It does not measure whether you can defend a decision in a new case: that is what the cases and the checklist are for. That is why it is not enough on its own to pass.

**What an attempt looks like.**

- 60 statements are drawn from the bank: 4 from each of the 15 criteria, in shuffled order. The criterion comes from the id: `vf-cia-01` belongs to criterion `vf-cia`.
- Each statement has three answers: **True**, **False** and **I don't know**.
- Score: **+1** for a correct answer, **−1** for a wrong one, **0** for “I don't know”.
- You pass with **49 points or more out of 60** and **at least 2 points in each criterion**. A criterion with fewer than 2 points is flagged for review and the attempt does not pass, even if the total is enough.
- The 49 are points, not correct answers: each wrong answer takes one away. Some examples that reach the total: 49 correct and 11 “I don't know”; 51 correct, 2 wrong and 7 “I don't know”. If you answer all 60, you need 55 correct: with 54 correct and 6 wrong you score 48 and do not pass. In each criterion, the 2 points are met with 3 correct and 1 wrong, or with 2 correct and 2 “I don't know”. That is 15 minimums at once: two wrong answers in the same criterion already flag it for review.
- When the attempt closes, the score per criterion is shown, along with each statement, its answer and its explanation. The explanations name the class to review.
- If you do not pass, review and try again with a new draw. **Wait at least a day before another attempt.** Each criterion has between 7 and 12 statements and 4 are drawn, so on the second attempt you have already seen, on average, between 33 % and 57 % of the ones you get with their answers, and on the third, between 56 % and 82 %. If you're doing only the essential classes, the test asks only about classes 1 to 14, and there are between 6 and 10 statements per criterion: on the second attempt you have already seen, on average, between 42 % and 67 % of the ones you get, and on the third, between 65 % and 89 %. That is why it is better to wait more than a day. If you try again straight away, you pass by remembering what you saw, not by knowing it. Waiting a day also spaces out your practice.

**Why you cannot pass by guessing.** With +1 and −1, guessing on a true or false statement adds 0 on average, and “I don't know” always adds 0. Probability of passing, counting the 49 points and all fifteen minimums, depending on how many of the 60 statements you really know:

| You know | Guessing the rest | “I don't know” for the rest |
|---|---|---|
| 0 | less than 1 in a billion | 0 |
| 40 | 1.3 % | 0 |
| 44 | 6.7 % | 0 |
| 46 | 13.8 % | 0 |
| 48 | 26.0 % | 0 |
| 49 | 34.2 % | 75.4 % |
| 52 | 64.4 % | 90.9 % |
| 55 | 88.0 % | 98.3 % |

The calculation is exact and assumes two things: that what you do not know is spread at random across the criteria, and that each guess is right half the time. If what you do not know gathers in one criterion, passing is harder.

**When to say “I don't know”.** If you would be answering at random, say “I don't know”: if you know 49 or more, you have a better chance of passing than by guessing. If you know fewer, you will not pass that way, and guessing saves you only now and then: one time in seven if you know 46. It is better to review what the result flags. If you have a reason to choose an answer, even if you are not sure, answer: as long as you are right more than half of those times, on average it adds points.

**How the bank is written.**

- 65 true statements and 62 false ones; 8 per criterion (7 in `vf-ley`, 10 in `vf-rie` and `vf-aut`, and 12 in `vf-rev`), with true and false ones in each.
- Each one rests on a short case or on a sentence from the classes. None depends on a word like “always” or “never” to be false. So that they cannot be answered by their form, some true ones say “enough” or “shows” and some false ones deny or qualify, and some of the ones that repeat a definition from the class change a term and are false. There are also some that are false because they are too cautious, and true ones that state something outright.
- The bank does not use the situations in [`casos.md`](casos.md), so that the cases cannot be answered from memory. The ideas do come back, because they are the ones in the classes.
- The explanations say why and which class to review. Some help with another statement in the same criterion: one more reason to wait a day.
- Everything comes from the stage's classes and their sources. The cases are fictional, like those in the classes.

## Sources

- Scoring with a penalty for wrong answers and the option not to answer in true or false tests: Burton (2004), [Multiple choice and true/false tests: reliability measures and some implications of negative marking](https://doi.org/10.1080/02602930410001689153); Burton (2005), [Multiple-choice and true/false tests: myths and misapprehensions](https://doi.org/10.1080/0260293042003243904); Lesage, Valcke and Sabbe (2013), [Scoring methods for multiple choice assessment in higher education](https://doi.org/10.1016/j.stueduc.2013.07.001); Frary (1988), [Formula Scoring of Multiple-Choice Tests (Correction for Guessing)](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x). Frary warns that with partial knowledge it usually pays to answer, and says this scoring is viewed as inappropriate for most classroom testing. It is used here anyway, as a design decision, because telling “I don't know” apart from “I think so” matters and because the test can be retaken.
- Analytic rubric, levels and feedback by criterion: see “Where it comes from” in the [checklist](lista.md). Rubrics help assess more consistently when they have clear examples and criteria: Jonsson and Svingby (2007), [The use of scoring rubrics](https://doi.org/10.1016/j.edurev.2007.05.002).
- Retrieving from memory and spacing attempts (that is why the variant is on another day): Carpenter, Pan and Butler (2022), [The science of effective learning with spacing and retrieval practice](https://www.nature.com/articles/s44159-022-00089-1). It is a good basis for practice, not proof of transfer to distant cases.
- Marking yourself with a checklist: Double, McGrane and Hopfenbeck (2020), [The impact of peer assessment on academic performance](https://doi.org/10.1007/s10648-019-09510-3), found that peer assessment helps, on average, compared with no assessment, and found no significant difference compared with self-assessment. A self-checklist can give false confidence; that is why evidence is required and compared with the confidence you wrote down.
- Advancing by mastery and retrying: Kulik, Kulik and Bangert-Drowns (1990), [Effectiveness of mastery learning programs](https://doi.org/10.3102/00346543060002265). It summarizes programmes with support; it does not prove the specific threshold or self-study alone.
- A general-purpose assistant can improve practice and worsen what is done afterwards without help; one with limits softened that in the study: Bastani and colleagues (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). That is why the examiner is optional and does not decide.
- Checking without help what was practised with help: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 6.
