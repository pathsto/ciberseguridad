---
original: 7882429fdb0e
---

# Ethics, society and work assessment

The pieces to check on your own what you learned in the stage's classes. None requires a paid service or another person. They follow the guide's validation kit: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 10.

| Piece | What it is | Who marks it |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | A bank of 56 true or false statements, with “I don't know” as an option. Each attempt draws 28, 4 from each criterion. It measures whether you recognize an idea, not whether you can use it. | The site, on its own |
| [`casos.md`](casos.md) | Two new cases, each with a variant for another day. An organization uses, or wants to use, an agent that decides something about people. Six questions per case, and at the end a new fact to correct your answer. The decision is yours. | You, with the checklist |
| [`lista.md`](lista.md) | The rubric as boxes you can observe. Each box is ticked only if you copy next to it the sentence or calculation of yours that shows it. | You |
| [`examinador.md`](examinador.md) | **Optional.** A text to paste into the chat of your own AI assistant; it is written so that a free one is enough. It gives you an oral exam with a new case, asks follow-up questions and gives you feedback quoting you. It does not decide whether you passed. | Your assistant, as a suggestion |
| [`validar-proyecto.en.md`](validar-proyecto.en.md) | A text for your assistant to look at your project objective by objective, and a short checklist to do it without an assistant. | You, with that help |

**The assessment is done on paper, with a calculator.** The places, people and numbers in the cases are made up. You do not have to test any system.

**There is no expected conclusion.** No piece says whether your decision is the right one. They look at whether it can be examined: which fact it comes from, who it harms, with which limits, who answers for it and what would change it.

## What it covers and what you validate separately

It covers classes 1 to 14. Class 15 brings them together and adds no new topic, so it has no statements of its own.

**Nobody else has to pass you.** The rule further down says whether you can move on, and you meet it on your own. You also validate the project and the final assessment in [`tramo.json`](../tramo.json) yourself:

- **The project:** the file of a decision about an agent, with its made-up fact sheet and its verification report. You validate it with [`validar-proyecto.en.md`](validar-proyecto.en.md), and you decide whether it is done. It is not part of the rule.
- **The final assessment, without help:** saying who a system affects, comparing options, deciding with reasons, setting limits, saying who answers for it, correcting with a new fact, explaining what you would refuse to do and answering questions from two earlier stages. Those are the cases in this kit; you choose the questions from other stages. You mark yourself with the [checklist](lista.md).
- **The challenges:** the stage has four. They are on the site and are optional. They are not part of the rule and do not hold back anything that comes next.

## The criteria

The true or false test has **seven criteria**, so the result tells you what to review:

| Criterion | Prefix | Classes |
|---|---|---|
| Affected people, harms and benefits | `vf-afe` | 1, 2 and 7 |
| Reasons that clash, and consent | `vf-raz` | 3, 4 and 7 |
| Privacy and errors by group | `vf-dat` | 5, 6 and 7 |
| Surveillance and work | `vf-vig` | 7, 8 and 9 |
| Human review, explanation and complaint | `vf-rev` | 7, 9 and 10 |
| Responsibility and authorization | `vf-res` | 9, 11 and 12 |
| Reporting a flaw and saying no | `vf-avi` | 9, 13 and 14 |

The checklist and the cases use **six criteria**, all of them **essential**. They do not go by class, because when you face a decision nobody tells you which class it belongs to:

1. See who is affected.
2. Compare options.
3. Decide and support the decision.
4. Set limits that work.
5. Say who answers for it.
6. Change with the facts, and know when to refuse.

## In what order

1. **Retrieve.** Take the true or false test until you pass it, with at least a day between one attempt and the next. If a criterion is flagged for review, review those classes before going on.
2. **New case.** Solve a case from [`casos.md`](casos.md) without notes and keep what you wrote. Write down how confident you are in each answer (from 1 to 5) before comparing.
3. **Check against evidence.** Read “To compare” and tick the [checklist](lista.md). A box counts only with your own sentence copied next to it. Then compare what you ticked with the confidence you had written down.
4. **Variant, another day.** At least one day later, solve the variant of the same case and check again with a fresh checklist.
5. **If something stayed at “not yet”.** Review the classes the checklist names and try the other case, the examiner, or a new case you ask your assistant for.

The examiner is there to practise more and to get follow-up questions, but it does not replace the checklist or decide anything.

## When the stage counts as passed for you

When both things hold at the same time:

- **All six criteria at “achieved” or “outstanding”**, with evidence copied into the checklist, **in a new case and in its variant**, solved on different days.
- **The true or false test passed** (23 points or more out of 28, and at least 2 in each criterion), separately. The minimum per criterion is not redundant: the cases do not ask you to count combinations in a spreadsheet without names, read what a study about work counted or decide when a flaw is published. Of that, what is taught in the classes this stage asks you to do is checked only by the test.

There is no averaging: a criterion at “not yet” is not offset by another at “outstanding” or by a good score on the test. The examiner's feedback does not count for this rule, either for or against.

**The thresholds are design decisions, not research results.** They are the 23 points out of 28 (82 %, almost the same as in the other stages), the minimum of 2 per criterion, the 4 statements per criterion and the one-day wait. They will be adjusted when there is data from the people taking the stage.

## The true or false test

**What it measures.** Whether you recognize, in a short situation, who something affects, what a calculation says, when a permission is valid or what a fact falls short of proving. It does not measure whether you can make a decision and support it: that is what the cases and the checklist are for. That is why it is not enough on its own.

**What an attempt looks like.**

- 28 statements are drawn from the bank: 4 from each criterion, in shuffled order. The criterion comes from the id (`vf-afe-…`, `vf-raz-…` and so on).
- Each statement has three answers: **True**, **False** and **I don't know**.
- Score: **+1** for a correct answer, **−1** for a wrong one, **0** for “I don't know”.
- You pass with **23 points or more out of 28** and **at least 2 points in each criterion**. A criterion with fewer than 2 points is flagged for review and the attempt does not pass, even if the total is enough.
- The 23 are points, not correct answers: each wrong answer takes one away. For example, 23 correct and 5 “I don't know” reach the total, and so do 24 correct, 1 wrong and 3 “I don't know”. If you answer all 28, you need 26 correct: with 25 correct and 3 wrong you score 22. In each criterion, the 2 points are met with 3 correct and 1 wrong, or with 2 correct and 2 “I don't know”.
- When the attempt closes, the score per criterion is shown, along with each statement and its answer. The explanation appears for the ones you got wrong or left at “I don't know”, and names the class to review.
- If you do not pass, review and try again with a new draw. **Wait at least a day before another attempt.** Each criterion has 8 statements and 4 are drawn: on the second attempt you have already seen, on average, half of the ones you get, and on the third, three out of four. If you're doing only the essential classes, the test asks only about classes 7 and 9, and there are between 6 and 7 statements per criterion: on the second attempt you have already seen, on average, between 57 % and 67 % of the ones you get, and on the third, between 82 % and 89 %. That is why it is better to wait more than a day. If you try again straight away, you may pass by remembering what you saw.

**Is it better to guess or to say “I don't know”?** A correct answer adds 1, a wrong one takes away 1 and “I don't know” adds 0. Guessing adds 0 on average.

- **If you know 23 or more, and at least 2 in each criterion, it pays to say “I don't know” for the rest:** you are sure to pass. Guessing can make you fail. For example, you know 26 and the 2 you are missing are in the same criterion: if you get both wrong, you score 24, but that criterion ends up at 0 and you do not pass.
- **If you are missing either of those two things, you do not pass with “I don't know”.** By guessing you may pass by luck, at most half the time. That result does not say you know the subject. “I don't know” shows you what to review before another attempt.

This is the probability of passing, with the minimum per criterion included, if you guess all the ones you do not know:

| You know | Probability of passing by guessing the rest |
|---|---|
| 0 | less than 2 in a million |
| 18 | between 4 % and 5 % |
| 20 | between 10 % and 14 % |
| 21 | between 16 % and 23 % |
| 22 | between 23 % and 34 % |
| 23 | between 31 % and 50 % |
| 24 | between 31 % and 69 % |
| 25 | between 50 % and 88 % |
| 26 | between 75 % and 100 % |

The lowest number applies when the ones you do not know are gathered in as few criteria as possible. The highest, when they are spread as evenly as possible across the seven. The calculations assume that each guessed statement comes out right half the time and that you get none of the ones you know wrong. The values are rounded.

**How the bank is written.**

- 28 true statements and 28 false ones: 4 and 4 in each criterion.
- True and false statements are of similar length, so that they cannot be answered by their form. None asks what you would decide: they ask about a calculation, a fact or a criterion from the classes.
- The bank does not use the situations in [`casos.md`](casos.md).
- Several statements take up an idea from the classes with different data: having done the self-assessments helps, and remembering their answers is not enough.
- The situations are fictional. What they state comes from the stage's classes and their sources.

## Sources

All of them are linked and explained in our own words; no text was copied from any.

**For the cases.** The fact sheets, numbers and notices are our own. The criteria they are compared with come from the classes, which link their sources. These are the ones used most:

- Who is affected and who bears the cost: [The Menlo Report](https://www.dhs.gov/sites/default/files/publications/CSD-MenloPrinciplesCORE-20120803_1.pdf), §§C.1, C.3 and C.4.
- What a person who oversees needs, and why an approval can reassure without protecting: Green (2022), [The flaws of policies requiring human oversight of government algorithms](https://arxiv.org/abs/2109.05067).
- Entering only where there is authorization: principle 2.8 of the [ACM code, in Spanish](https://web.archive.org/web/20250917084747/https://www.acm.org/about-acm/code-of-ethics-in-spanish), which admits exceptions. The rule of this path is stricter: on someone else's system, only with written authorization.
- What to look at to choose when a flaw is published: [Disclosure Timing](https://certcc.github.io/CERT-Guide-to-CVD/howto/coordination/disclosure_timing/), from the CERT/CC guide, in English.

**For the way of assessing.** For these papers we read the abstract, not the full text:

- Taking points away for wrong answers can make a true or false test more reliable, because it discourages guessing and penalizes what people wrongly believe they know: Burton (2004), [Multiple choice and true/false tests](https://doi.org/10.1080/02602930410001689153). There is no agreement: Frary (1988), [Formula Scoring of Multiple-Choice Tests](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), considers it inappropriate for most classroom testing. Here it is used so that “I don't know” is a useful answer.
- Marking yourself with a checklist: Double, McGrane and Hopfenbeck (2020), [The Impact of Peer Assessment on Academic Performance](https://doi.org/10.1007/s10648-019-09510-3). Peer assessment improved performance compared with no assessment, and no significant difference was found compared with self-assessment. That does not prove they are equivalent.
- Moving on by mastery and trying again: Kulik, Kulik and Bangert-Drowns (1990), [Effectiveness of Mastery Learning Programs](https://doi.org/10.3102/00346543060002265). They found better exam results, and also that self-paced programs often reduce how many people finish. It does not prove the threshold on this page.
- A general assistant can improve practice and worsen what is done later without help: Bastani and colleagues (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). That is why the examiner is optional and does not decide.
