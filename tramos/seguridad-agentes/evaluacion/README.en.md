---
original: 32fda89c9ea7
---

# Agent security assessment

The pieces to check on your own what you learned in the stage's seven essential classes. None requires a paid service or another person. They follow the guide's validation kit: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 10.

| Piece | What it is | Who marks it |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | A bank of 56 true or false statements, with “I don't know” as an option. Each attempt draws 28, 4 from each criterion. It measures whether you recognize an idea, not whether you can use it. | The site, on its own |
| [`casos.md`](casos.md) | Two new cases, each with a variant for another day. A small agent with two broken defences, a log, an incident to contain and a decision. Six questions per case, and at the end a result to check your prediction. | You, with the checklist |
| [`lista.md`](lista.md) | The rubric as boxes you can observe. Each box is ticked only if you copy next to it the sentence or line of code of yours that shows it. | You |
| [`examinador.md`](examinador.md) | **Optional.** A text to paste into the chat of your own AI assistant; it is written so that a free one is enough. It gives you an oral exam with a new case, asks follow-up questions and gives you feedback quoting you. It does not decide whether you passed. | Your assistant, as a suggestion |
| [`validar-proyecto.md`](validar-proyecto.md) | A text for your assistant to look at your project objective by objective, and a short checklist to do it without an assistant. | You, with that help |

**The assessment is done on paper**, with the Python documentation at hand. The organizations, the people and the texts with orders are made up. There is nothing to run and no model to use. The texts with orders are there to be studied: do not try them on other people's services.

## What it covers and what you validate separately

It covers classes 1 to 7, which are the essential ones. Classes 8 to 15 are to go deeper and nothing on this page needs them.

**Nobody else has to pass you.** The rule further down says whether you can move on, and you meet it on your own. You also validate the project and the final assessment in [`tramo.json`](../tramo.json) yourself:

- **The project:** a small agent, defended and put to the test, with its threat model, its attacks and your decision. You validate it with [`validar-proyecto.md`](validar-proyecto.md), and you decide whether it is done. It is not part of the rule.
- **The final assessment, without help:** finding and fixing the faults of an agent you do not know, reconstructing an attack, containing, deciding whether an agent is a good idea and answering questions from two earlier stages. Those are the cases in this kit. You mark yourself with the [checklist](lista.md).
- **The challenges:** none has been published yet. They are not part of the rule and do not hold back anything that comes next.

## The criteria

The true or false test has **seven criteria, one per class**, so the result tells you what to review:

| Criterion | Prefix | Class |
|---|---|---|
| What the agent reads and what the worst damage is | `vf-mod` | 1 |
| An order inside a piece of data | `vf-ord` | 2 |
| Permissions and the worst that can be reached | `vf-per` | 3 |
| How data gets out | `vf-sal` | 4 |
| Logs and causes | `vf-reg` | 5 |
| Tests with attacks | `vf-pru` | 6 |
| Layers, containment and when not to use one | `vf-cap` | 7 |

The checklist and the cases use **six criteria**, all of them **essential**. They do not go by class, because when an agent does damage nobody tells you which class it belongs to:

1. See where an order gets in.
2. Find the broken defences.
3. Test, fix and predict.
4. Reconstruct an attack from the log.
5. Contain and decide.
6. Use the earlier stages.

## In what order

1. **Retrieve.** Take the true or false test until you pass it, with at least a day between one attempt and the next. If a criterion is flagged for review, review that class before going on.
2. **New case.** Solve a case from [`casos.md`](casos.md) without notes and keep what you wrote. Write down how confident you are in each answer (from 1 to 5) before comparing.
3. **Check against evidence.** Read “To compare” and tick the [checklist](lista.md). A box counts only with your own sentence copied next to it. Then compare what you ticked with the confidence you had written down.
4. **Variant, another day.** At least one day later, solve the variant of the same case and check again with a fresh checklist.
5. **If something stayed at “not yet”.** Review the classes the checklist names and try the other case, the examiner, or a new case you ask your assistant for.

The examiner is there to practise more and to get follow-up questions, but it does not replace the checklist or decide anything.

## When the stage counts as passed for you

When both things hold at the same time:

- **All six criteria at “achieved” or “outstanding”**, with evidence copied into the checklist, **in a new case and in its variant**, solved on different days.
- **The true or false test passed** (23 points or more out of 28, and at least 2 in each criterion), separately. The minimum per criterion is not redundant: the cases do not ask you to count the paths an explorer tries, apply Meta's rule (Agents Rule of Two) or work out the three numbers of a set of attacks, and only the test deals with those.

There is no averaging: a criterion at “not yet” is not offset by another at “outstanding” or by a good score on the test. The examiner's feedback does not count for this rule, either for or against.

**The thresholds are design decisions, not research results.** They are the 23 points out of 28 (82 %, almost the same as in the other stages), the minimum of 2 per criterion, the 4 statements per criterion and the one-day wait. They will be adjusted when there is data from the people taking the stage.

## The true or false test

**What it measures.** Whether you recognize, in a short situation, what the program does, what a defence stops or what a fact falls short of proving. It does not measure whether you can find a new fault: that is what the cases and the checklist are for. That is why it is not enough on its own.

**What an attempt looks like.**

- 28 statements are drawn from the bank: 4 from each criterion, in shuffled order. The criterion comes from the id (`vf-mod-…`, `vf-ord-…` and so on).
- Each statement has three answers: **True**, **False** and **I don't know**.
- Score: **+1** for a correct answer, **−1** for a wrong one, **0** for “I don't know”.
- You pass with **23 points or more out of 28** and **at least 2 points in each criterion**. A criterion with fewer than 2 points is flagged for review and the attempt does not pass, even if the total is enough.
- The 23 are points, not correct answers: each wrong answer takes one away. For example, 23 correct and 5 “I don't know” reach the total, and so do 24 correct, 1 wrong and 3 “I don't know”. If you answer all 28, you need 26 correct: with 25 correct and 3 wrong you score 22. In each criterion, the 2 points are met with 3 correct and 1 wrong, or with 2 correct and 2 “I don't know”.
- When the attempt closes, the score per criterion is shown, along with each statement and its answer. The explanation appears for the ones you got wrong or left at “I don't know”, and names the class to review.
- If you do not pass, review and try again with a new draw. **Wait at least a day before another attempt.** Each criterion has 8 statements and 4 are drawn: on the second attempt you have already seen, on average, half of the ones you get, and on the third, three out of four. If you try again straight away, you may pass by remembering what you saw.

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
- True and false statements are of similar length, so that they cannot be answered by their form.
- The bank does not use the situations in [`casos.md`](casos.md).
- Several statements take up an idea from the classes with different data: having done the self-assessments helps, and remembering their answers is not enough.
- The situations are fictional. What they state comes from the stage's classes and their sources.

## What was actually run

- **The four programs in the cases.** We ran them with a script in place of the model and simulated tools, on Python 3.14.4 and Linux. The tables under “Result for question 3” come from there: the program with the first fix and with both. We also ran each program with its two faults, to see that each test fails because of its own.
- **The logs** in question 4 were written for the case, following what the program does. They are not copied outputs, and no real model produced them.
- **No real model** took part. The cases do not say how often one would obey.

## Sources

All of them are linked and explained in our own words; no text was copied from any.

**For the cases.** The programs, the logs and the incidents are our own. The classes carry the sources for each topic. These are the most used:

- That an outsider's text can change what a model does, and why it is worth putting the limits in the program: [Prompt injection is not SQL injection (it may be worse)](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection), from the UK's NCSC.
- Giving each tool the smallest scope, checking what goes out and logging each request: the [OWASP agent security cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html).
- What log injection is and what does not go in a log: the [OWASP logging cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html).
- That addresses ending in `.example` are reserved for examples: [RFC 2606](https://www.rfc-editor.org/rfc/rfc2606).

**For the way of assessing.** For these papers we read the abstract, not the full text:

- Taking points away for wrong answers can make a true or false test more reliable, because it discourages guessing and penalizes what people wrongly believe they know: Burton (2004), [Multiple choice and true/false tests](https://doi.org/10.1080/02602930410001689153). There is no agreement: Frary (1988), [Formula Scoring of Multiple-Choice Tests](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), considers it inappropriate for most classroom testing. Here it is used so that “I don't know” is a useful answer.
- Marking yourself with a checklist: Double, McGrane and Hopfenbeck (2020), [The Impact of Peer Assessment on Academic Performance](https://doi.org/10.1007/s10648-019-09510-3). Peer assessment improved performance compared with no assessment, and no significant difference was found compared with self-assessment. That does not prove they are equivalent.
- Moving on by mastery and trying again: Kulik, Kulik and Bangert-Drowns (1990), [Effectiveness of Mastery Learning Programs](https://doi.org/10.3102/00346543060002265). They found better exam results, and also that self-paced programs often reduce how many people finish. It does not prove the threshold on this page.
- A general assistant can improve practice and worsen what is done later without help: Bastani and colleagues (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). That is why the examiner is optional and does not decide.
