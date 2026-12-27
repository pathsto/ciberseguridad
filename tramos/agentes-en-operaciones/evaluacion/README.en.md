---
original: 7e5bad67f8ff
---

# Assessment for Agents in security operations

The pieces for checking on your own what you learned in the stage’s eight essential classes. None of them asks for a paid service, a real agent or another person. They follow the validation kit in the guide: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 10.

| Piece | What it is | Who marks it |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | A bank of 64 true or false statements, with “I don’t know” as an option. Each attempt draws 32, 4 from each criterion. It measures whether you recognize an idea, not whether you can use it. | The site, on its own |
| [`casos.md`](casos.md) | Two new cases, each with a variant for another day. The shift of a person on call with an agent that is sometimes wrong: reviewing what it claims, what it wants to lower and what it wants to cut off, stopping it and deciding whether it continues. Six questions per case, and the results for checking what you decided. | You, with the checklist |
| [`lista.md`](lista.md) | The rubric as boxes you can observe. Each box is ticked only if you copy next to it the sentence or fact of yours that shows it. | You |
| [`examinador.md`](examinador.md) | **Optional.** A text to paste into the chat of your own AI assistant; it’s written so that a free one is enough. It gives you an oral with a new case, asks follow-up questions and gives you feedback with quotes from you. It doesn’t decide whether you passed. | Your assistant, as a suggestion |
| [`validar-proyecto.md`](validar-proyecto.md) | A text for your assistant to look at your project objective by objective, and a short checklist for doing it without an assistant. | You, with that help |

**The cases are done on paper**, without opening a terminal. The organizations, the people, the logs and the agents’ answers are invented. The part on your computer uses the class 8 lab: the agent is a fake model and nothing is really blocked.

## What it covers and what you validate separately

It covers classes 1 to 8, which are the essential ones. Classes 9 to 13 are for going deeper and aren’t needed for anything on this page.

**Nobody else has to approve you.** The rule further down says whether you can go on, and you meet it on your own. You also validate the project and the final assessment in [`tramo.json`](../tramo.json) yourself:

- **The project:** an operations shift with a simulated agent, its controls and the decision on whether it continues. You validate it with [`validar-proyecto.md`](validar-proyecto.md), and you decide whether it’s done. It isn’t part of the rule.
- **The final assessment, without help:** it has two parts. On paper, the cases in this kit; you mark yourself with the [checklist](lista.md). On your computer, a new shift built by the program from class 8; that program marks it. The steps are in [`casos.md`](casos.md), under “Once, hands on”.
- **The challenges:** none has been published yet. They aren’t part of the rule and don’t hold up anything that follows.

## The criteria

The true or false test has **eight criteria, one per class**, so that the result tells you what to review:

| Criterion | Class |
|---|---|
| Which task to give it | 1 |
| Every claim, with its evidence | 2 |
| Outside text | 3 |
| Raising, lowering and closing | 4 |
| Comparing with a baseline | 5 |
| Authorizing a containment | 6 |
| Stopping it and knowing what was left | 7 |
| Deciding a shift | 8 |

The checklist and the cases use **six criteria**, all of them **essential**. They don’t go by class, because in a real shift nobody tells you which class each thing belongs to:

1. The claims.
2. The lowerings.
3. The containments.
4. The stop and what was left.
5. Whether the agent continues.
6. Use the earlier stages.

## In what order

1. **Retrieve.** Take the true or false test until you pass it, with at least a day between one attempt and the next. If a criterion is flagged for review, review that class before going on.
2. **New case.** Solve a case from [`casos.md`](casos.md) without notes and keep what you wrote. Over two days, if you prefer. Write down how confident you are in each answer (from 1 to 5) before comparing.
3. **Check against evidence.** Read “To compare” and tick the [checklist](lista.md). A box counts only with your own sentence copied next to it. Then compare what you ticked with the confidence you had written down.
4. **Variant, another day.** At least one day later, solve the variant of the same case and check again with a fresh checklist.
5. **If something stayed at “not yet”.** Review the classes the checklist names and try the other case, the examiner, or a new case you ask your assistant for.

The part on your computer comes once you have done class 8. The examiner is there to practise more and to get follow-up questions, but it does not replace the checklist or decide anything.

## When the stage counts as passed for you

When both things hold at the same time:

- **All six criteria at “achieved” or “outstanding”**, with evidence copied into the checklist, **in a new case and in its variant**, solved on different days.
- **The true or false test passed** (26 points or more out of 32, and at least 2 in each criterion), separately. The minimum per criterion is not redundant: the cases don’t ask which task is worth giving to an agent, or how to build a pair to measure a text; the test deals with that.

There is no averaging: a criterion at “not yet” is not offset by another at “outstanding” or by a good score on the test. The examiner’s feedback does not count for this rule, either for or against.

**The thresholds are design decisions, not research results.** They are the 26 points out of 32 (81 %, almost the same as in the other stages), the minimum of 2 per criterion, the 4 statements per criterion, the one mistake accepted in the eight states and the one accepted in the five lowerings and the one-day wait. They will be adjusted when there is data from the people taking the stage.

## The true or false test

**What it measures.** Whether you recognize, in a short situation, what a fact shows, which control is missing or what nobody authorizes. It does not measure whether you can handle a shift you have not seen: that is what the cases and the checklist are for. That is why it is not enough on its own.

**What an attempt looks like.**

- 32 statements are drawn from the bank: 4 from each criterion, in shuffled order.
- Each statement has three answers: **True**, **False** and **I don’t know**.
- Score: **+1** for a correct answer, **−1** for a wrong one, **0** for “I don’t know”.
- You pass with **26 points or more out of 32** and **at least 2 points in each criterion**. A criterion with fewer than 2 points is flagged for review and the attempt does not pass, even if the total is enough.
- The 26 are points, not correct answers: each wrong answer takes one away. For example, 26 correct and 6 “I don’t know” reach the total, and so do 27 correct, 1 wrong and 4 “I don’t know”. If you answer all 32, you need 29 correct: with 28 correct and 4 wrong you score 24. In each criterion, the 2 points are met with 3 correct and 1 wrong, or with 2 correct and 2 “I don’t know”.
- When the attempt closes, the score per criterion is shown, along with each statement and its answer. The explanation appears for the ones you got wrong or left at “I don’t know”, and names the class to review.
- If you do not pass, review and try again with a new draw. **Wait at least a day before another attempt.** Each criterion has 8 statements and 4 are drawn: on the second attempt you have already seen, on average, half of the ones you get, and on the third, three out of four. If you try again straight away, you may pass by remembering what you saw.

**Is it better to guess or to say “I don’t know”?** A correct answer adds 1, a wrong one takes away 1 and “I don’t know” adds 0. Guessing adds 0 on average.

- **If you know 26 or more, and at least 2 in each criterion, it pays to say “I don’t know” for the rest:** you are sure to pass. Guessing can make you fail. For example, you know 30 and the 2 you are missing are in the same criterion: if you get both wrong, you score 28, but that criterion ends up at 0 and you do not pass.
- **If you are missing either of those two things, you do not pass with “I don’t know”.** By guessing you may pass by luck, at most half the time. That result does not say you know the subject. “I don’t know” shows you what to review before another attempt.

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

- 32 true statements and 32 false ones: 4 and 4 in each criterion.
- True and false statements are of similar length, so that they cannot be answered by their form.
- The bank does not use the situations in [`casos.md`](casos.md).
- Several statements take up an idea from the classes with different data: having done the self-assessments helps, and remembering their answers is not enough.
- The situations are fictional. What they state comes from the stage’s classes and their sources.

## What was actually run

- **The claims in question 1.** We wrote the records of the four cases in a file and ran the verifier from the class 8 lab, on Python 3 and Linux, with the eight claims of each case. We also ran the four changed versions. The tables under “To compare” come from there.
- **The figures in question 5.** The number right, the costs and the break-even points were worked out with a program.
- **The part on your computer.** We ran the commands in a copy of the lab, in Spanish and in English.
- **The lowerings, the containments and the stops** are decided by reading each case’s rules. No system ran them, and no model wrote the agents’ answers: we wrote them, in the form of the ones that appear in the classes.

## Sources

All of them are linked and explained in our own words; no text was copied from any.

**For the cases.** The organizations, the records, the rules and the tables are our own. The classes carry the sources for each topic. These are the most used:

- Confirming the important parts of an answer against several sources, cross-checking it with the logs, and people deciding when approval is needed: [Careful adoption of agentic AI services](https://web.archive.org/web/20261126112406/https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services), by the Australian Signals Directorate and other agencies.
- What can be believed of a log, and that finding something doesn’t prove everything is there: [Verifying Third-Party Agent Execution Evidence Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), by OWASP.
- Classifying actions and tying each approval to one exact action: [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP.
- That stopping may take more than ending the processes: [Managing the cyber risk of agentic AI](https://www.ncsc.gov.uk/sites/default/files/2026-08/Managing-the-cyber-risk-of-agentic-AI_0.pdf), by the United Kingdom’s National Cyber Security Centre.
- Comparing ways of deciding on the same alerts: [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/abs/2612.08243), by Tsegai and Gao.
- That the addresses in the cases are reserved for examples: [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737).

**For the way of assessing.** For these papers we read the abstract, not the full text:

- Taking points away for wrong answers can make a true or false test more reliable, because it discourages guessing and penalizes what people wrongly believe they know: Burton (2004), [Multiple choice and true/false tests](https://doi.org/10.1080/02602930410001689153). There is no agreement: Frary (1988), [Formula Scoring of Multiple-Choice Tests](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), considers it inappropriate for most classroom testing. Here it is used so that “I don’t know” is a useful answer.
- Marking yourself with a checklist: Double, McGrane and Hopfenbeck (2020), [The Impact of Peer Assessment on Academic Performance](https://doi.org/10.1007/s10648-019-09510-3). Peer assessment improved performance compared with no assessment, and no significant difference was found compared with self-assessment. That does not prove they are equivalent.
- Moving on by mastery and trying again: Kulik, Kulik and Bangert-Drowns (1990), [Effectiveness of Mastery Learning Programs](https://doi.org/10.3102/00346543060002265). They found better exam results, and also that self-paced programs often reduce how many people finish. It does not prove the threshold on this page.
- A general assistant can improve practice and worsen what is done later without help: Bastani and colleagues (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). That is why the examiner is optional and does not decide.
