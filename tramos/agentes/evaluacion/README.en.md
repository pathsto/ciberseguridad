---
original: 435b1f426e6e
---

# Agent design and verification assessment

The pieces to check on your own what you learned in the stage. None requires a paid service or another person. They follow the guide's validation kit: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 10.

| Piece | What it is | Who marks it |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | A bank of 74 true or false statements, with “I don't know” as an option. Each attempt draws 32, 4 from each criterion. It measures whether you recognize an idea, not whether you can use it. | The site, on its own |
| [`casos.md`](casos.md) | Two new cases, each with a variant for another day. A small agent with two faults, three jobs for which you decide who does them, a run, a series and two questions from earlier stages. A separate result lets you check your prediction. | You, with the checklist |
| [`lista.md`](lista.md) | The rubric as boxes you can observe. Each box is ticked only if you copy next to it the sentence, line or calculation of yours that shows it. | You |
| [`examinador.md`](examinador.md) | **Optional.** A text to paste into the chat of your own AI assistant; it is written so that a free one is enough. It gives you an oral exam with a new case, asks follow-up questions and gives you feedback quoting you. It does not decide whether you passed. | Your assistant, as a suggestion |
| [`validar-proyecto.en.md`](validar-proyecto.en.md) | A text for your assistant to look at your project objective by objective, and a short checklist to do it without an assistant. | You, with that help |

**The assessment is done on paper.** You do not need to open a terminal, use a model or have an account. The project is done on your computer, and a simulated model is enough.

## What it covers and what you validate separately

It covers classes 1 to 16. The cases can be solved with classes 1 to 14 and the two earlier stages they name. In the test, only the last criterion asks about 15 and 16.

**Nobody else has to pass you.** The rule further down says whether you can move on, and you meet it on your own. You also validate the project and the final assessment in [`tramo.json`](../tramo.json) yourself:

- **The project:** an agent that does a single job for a fictional organization, with its tests, its cases and a report that ends in a decision. You validate it with [`validar-proyecto.en.md`](validar-proyecto.en.md), and you decide whether it is done. It is not part of the rule.
- **The final assessment, without help:** finding the faults of a small agent, deciding who does a job, separating what an agent said from what it did and reading a series of runs. On paper, those are the cases in this kit. You mark yourself with the [checklist](lista.md).
- **The challenges:** the stage has four. They are on the site and are optional. They do not hold back “passed for you” or anything that comes next.

## The criteria

The true or false test has **eight criteria**, so the result tells you what to review:

| Criterion | Prefix | Classes |
|---|---|---|
| What the model does and what the program does | `vf-dec` | 1, 2 and 13 |
| Contracts and context | `vf-con` | 2, 3 and 4 |
| Memory and permissions | `vf-mem` | 2, 5, 6 and 7 |
| Confirmations and retries | `vf-acc` | 7, 8 and 10 |
| Limits and logs | `vf-lim` | 9 and 10 |
| Tests and cases | `vf-pru` | 2, 11 and 12 |
| Repeated runs and cost | `vf-med` | 13 and 14 |
| Several agents and version changes | `vf-rep` | 3, 6, 12, 13, 15 and 16 |

The checklist and the cases use **six criteria**, all of them **essential**. They do not go by class, because when something fails nobody tells you which class it belongs to:

1. Find the faults.
2. Test, fix and predict.
3. Choose who does it.
4. Separate what it said from what it did.
5. Decide with a series.
6. Use the earlier stages.

## In what order

1. **Retrieve.** Take the true or false test until you pass it, with at least a day between one attempt and the next. If a criterion is flagged for review, review those classes before going on.
2. **New case.** Solve a case from [`casos.md`](casos.md) without notes and keep what you wrote. Write down how confident you are in each answer (from 1 to 5) before comparing.
3. **Check against evidence.** Read “To compare” and tick the [checklist](lista.md). A box counts only with your own sentence copied next to it. Then compare what you ticked with the confidence you had written down.
4. **Variant, another day.** At least one day later, solve the variant of the same case and check again with a fresh checklist.
5. **If something stayed at “not yet”.** Review the classes the checklist names and try the other case, the examiner, or a new case you ask your assistant for. If you're doing only the essential classes, don't use case A, which needs class 8: ask your assistant for a new case and its variant on classes 2, 3, 6, 7, 10, 12 and 13, with the same six criteria, or wait a few weeks and solve B and B2 again without looking at what you wrote. Either way counts, as long as the case and its variant are done on different days.

The examiner is there to practise more and to get follow-up questions, but it does not replace the checklist or decide anything.

## When the stage counts as passed for you

When both things hold at the same time:

- **All six criteria at “achieved” or “outstanding”**, with evidence copied into the checklist, **in a new case and in its variant**, solved on different days.
- **The true or false test passed** (26 points or more out of 32, and at least 2 in each criterion), separately. The minimum per criterion is not redundant: the cases do not ask you to trim a context inside an agent, write a case grader or split a job among several agents. Of that, what is taught in the classes this stage asks you to do is checked only by the test.

There is no averaging: a criterion at “not yet” is not offset by another at “outstanding” or by a good score on the test. The examiner's feedback does not count for this rule, either for or against.

**The thresholds are design decisions, not research results.** They are the 26 points out of 32 (81 %, the same as in Architecture), the minimum of 2 per criterion, the 4 statements per criterion and the one-day wait. They will be adjusted when there is data from the people taking the stage.

## The true or false test

**What it measures.** Whether you recognize, in a short situation, what the program does, what the model does or what a result falls short of proving. It does not measure whether you can find a new fault: that is what the cases and the checklist are for. That is why it is not enough on its own.

**What an attempt looks like.**

- 32 statements are drawn from the bank: 4 from each criterion, in shuffled order. The criterion comes from the id (`vf-dec-…`, `vf-con-…` and so on).
- Each statement has three answers: **True**, **False** and **I don't know**.
- Score: **+1** for a correct answer, **−1** for a wrong one, **0** for “I don't know”.
- You pass with **26 points or more out of 32** and **at least 2 points in each criterion**. A criterion with fewer than 2 points is flagged for review and the attempt does not pass, even if the total is enough.
- The 26 are points, not correct answers: each wrong answer takes one away. For example, 26 correct and 6 “I don't know” reach the total, and so do 27 correct, 1 wrong and 4 “I don't know”. If you answer all 32, you need 29 correct: with 28 correct and 4 wrong you score 24. In each criterion, the 2 points are met with 3 correct and 1 wrong, or with 2 correct and 2 “I don't know”.
- When the attempt closes, the score per criterion is shown, along with each statement and its answer. The explanation appears for the ones you got wrong or left at “I don't know”, and names the class to review.
- If you do not pass, review and try again with a new draw. **Wait at least a day before another attempt.** Each criterion has between 8 and 10 statements and 4 are drawn: on the second attempt you have already seen, on average, between 40 % and 50 % of the ones you get, and on the third, between 64 % and 75 %. If you're doing only the essential classes, the test asks only about classes 2, 3, 6, 7, 10, 12 and 13, and there are between 6 and 9 statements per criterion: on the second attempt you have already seen, on average, between 46 % and 67 % of the ones you get, and on the third, between 70 % and 89 %. That is why it is better to wait more than a day. If you try again straight away, you may pass by remembering what you saw.

**Is it better to guess or to say “I don't know”?** A correct answer adds 1, a wrong one takes away 1 and “I don't know” adds 0. Guessing adds 0 on average.

- **If you know 26 or more, and at least 2 in each criterion, it pays to say “I don't know” for the rest:** you are sure to pass. Guessing can make you fail. For example, you know 30 and the 2 you are missing are in the same criterion: if you get both wrong, you score 28, but that criterion ends up at 0 and you do not pass.
- **If you are missing either of those two things, you do not pass with “I don't know”.** By guessing you may pass by luck, at most half the time. That result does not say you know the subject. “I don't know” shows you what to review before another attempt.

This is the probability of passing, with the minimum per criterion included, if you guess all the ones you do not know:

| You know | Probability of passing by guessing the rest |
|---|---|
| 0 | 1 in a million |
| 20 | between 3 % and 6 % |
| 22 | between 7 % and 15 % |
| 24 | between 10 % and 36 % |
| 25 | between 16 % and 50 % |
| 26 | between 23 % and 66 % |
| 28 | between 31 % and 94 % |
| 30 | between 75 % and 100 % |

The lowest number applies when the ones you do not know are gathered in as few criteria as possible. The highest, when they are spread as evenly as possible across the eight. The calculations assume that each guessed statement comes out right half the time and that you get none of the ones you know wrong. The values are rounded.

**How the bank is written.**

- 36 true statements and 38 false ones: in each criterion, half and half or one apart.
- True and false statements are of similar length. None depends on a word like “always” or “never”, and there are true ones that say “proves”, “shows” or “enough”, and false ones that say “may” or “needed”, so that they cannot be answered by their form.
- The bank does not use the situations in [`casos.md`](casos.md).
- Several statements take up an idea from the classes with different data: having done the self-assessments helps, and remembering their answers is not enough.
- The situations are fictional. What they state comes from the stage's classes and their sources.

## What was actually run

- **The four programs in the cases.** We ran them with a fake model and simulated tools, on Python 3.14.3 and macOS. The tables under “The result for question 2” come from there: the program with the first fix and with both. We also ran each program with its two faults, to see that each test fails because of its own.
- **The runs with a log** in questions 1 and 4 were written for the case, following what the program does, and trimmed. They are not copied outputs.
- **The series** are invented. No real model produced them, not even in the cases that say one was used. The draws were done, with a program of our own, on the invented correct runs of each case: 1000 per series, with seed 36. With another seed the number changes a little and the rule gives the same way out.

## Sources

All of them are linked and explained in our own words; no text was copied from any.

**For the cases.** The programs, the runs and the numbers are our own. The classes carry the sources for each topic. We also rely on these:

- What idempotent means, and when a client may repeat a request on its own: [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), §9.2.2.
- That a field named in `properties` is not mandatory if it is not in `required`: [the JSON Schema guide on objects](https://json-schema.org/understanding-json-schema/reference/object).
- Giving an agent only the tools it needs and asking for approval for what can do the most harm: [the OWASP agent security cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html).
- That comparing with `NULL` gives unknown: the PostgreSQL documentation on [comparisons](https://www.postgresql.org/docs/current/functions-comparison.html).

**For the way of assessing.** For these papers we read the abstract, not the full text:

- Taking points away for wrong answers can make a true or false test more reliable, because it discourages guessing and penalizes what people wrongly believe they know: Burton (2004), [Multiple choice and true/false tests](https://doi.org/10.1080/02602930410001689153). There is no agreement: Frary (1988), [Formula Scoring of Multiple-Choice Tests](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), considers it inappropriate for most classroom testing. Here it is used so that “I don't know” is a useful answer.
- Marking yourself with a checklist: Double, McGrane and Hopfenbeck (2020), [The Impact of Peer Assessment on Academic Performance](https://doi.org/10.1007/s10648-019-09510-3). Peer assessment improved performance compared with no assessment, and no significant difference was found compared with self-assessment. That does not prove they are equivalent.
- Moving on by mastery and trying again: Kulik, Kulik and Bangert-Drowns (1990), [Effectiveness of Mastery Learning Programs](https://doi.org/10.3102/00346543060002265). They found better exam results, and also that self-paced programs often reduce how many people finish. It does not prove the threshold on this page.
- A general assistant can improve practice and worsen what is done later without help: Bastani and colleagues (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). That is why the examiner is optional and does not decide.
