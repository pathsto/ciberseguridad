---
original: 886081f87930
---

# Cloud and container security assessment

The pieces to check on your own what you learned in the stage's eight essential classes. None requires a paid service, a cloud account or another person. They follow the guide's validation kit: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 10.

| Piece | What it is | Who marks it |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | A bank of 64 true or false statements, with “I don't know” as an option. Each attempt draws 32, 4 from each criterion. It measures whether you recognize an idea, not whether you can use it. | The site, on its own |
| [`casos.md`](casos.md) | Two new cases, each with a variant for another day. An organization's cloud: deciding access requests, finding what changed, reviewing a container, reading the log and separating what is up to the provider. Six questions per case, and the results to check what you predicted. | You, with the checklist |
| [`lista.md`](lista.md) | The rubric as boxes you can observe. Each box is ticked only if you copy next to it the sentence or fact of yours that shows it. | You |
| [`examinador.md`](examinador.md) | **Optional.** A text to paste into the chat of your own AI assistant; it is written so that a free one is enough. It gives you an oral exam with a new case, asks follow-up questions and gives you feedback quoting you. It does not decide whether you passed. | Your assistant, as a suggestion |
| [`validar-proyecto.md`](validar-proyecto.md) | A text for your assistant to look at your project objective by objective, and a short checklist to do it without an assistant. | You, with that help |

**The cases are done on paper**, without opening a terminal. The organizations, the people, the policies and the logs are made up. The part on your computer uses the lab from class 8, which builds a cloud in files and does not connect to any provider.

## What it covers and what you validate separately

It covers classes 1 to 8, which are the essential ones. Classes 9 to 14 are to go deeper and nothing on this page needs them.

**Nobody else has to pass you.** The rule further down says whether you can move on, and you meet it on your own. You also validate the project and the final assessment in [`tramo.json`](../tramo.json) yourself:

- **The project:** a fictional organization's cloud in files, with its policies, its evaluator and its tests. You validate it with [`validar-proyecto.md`](validar-proyecto.md), and you decide whether it is done. It is not part of the rule.
- **The final assessment, without help:** it has two parts. On paper, the cases in this kit; you mark yourself with the [checklist](lista.md). On your computer, a new cloud built by the program from class 8; that program marks you. The steps are in [`casos.md`](casos.md), under “Once, hands on”.
- **The challenges:** none has been published yet. They are not part of the rule and do not hold back anything that comes next.

## The criteria

The true or false test has **eight criteria, one per class**, so the result tells you what to review:

| Criterion | Class |
|---|---|
| What each side takes care of | 1 |
| Read a policy | 2 |
| Trim a permission | 3 |
| Get in without a stored key | 4 |
| Exposed storage | 5 |
| What a container limits | 6 |
| Who changed what | 7 |
| Check again | 8 |

The checklist and the cases use **six criteria**, all of them **essential**. They do not go by class, because in a real cloud nobody tells you which class each thing belongs to:

1. Decide the requests.
2. Go back to what was decided.
3. The container and an agent's code.
4. The log.
5. The provider.
6. Use the earlier stages.

## In what order

1. **Retrieve.** Take the true or false test until you pass it, with at least a day between one attempt and the next. If a criterion is flagged for review, review that class before going on.
2. **New case.** Solve a case from [`casos.md`](casos.md) without notes and keep what you wrote. Over two days, if you prefer. Write down how confident you are in each answer (from 1 to 5) before comparing.
3. **Check against evidence.** Read “To compare” and tick the [checklist](lista.md). A box counts only with your own sentence copied next to it. Then compare what you ticked with the confidence you had written down.
4. **Variant, another day.** At least one day later, solve the variant of the same case and check again with a fresh checklist.
5. **If something stayed at “not yet”.** Review the classes the checklist names and try the other case, the examiner, or a new case you ask your assistant for.

The part on your computer comes once you have done class 8, with its `comprobar.py` complete. The examiner is there to practise more and to get follow-up questions, but it does not replace the checklist or decide anything.

## When the stage counts as passed for you

When both things hold at the same time:

- **All six criteria at “achieved” or “outstanding”**, with evidence copied into the checklist, **in a new case and in its variant**, solved on different days.
- **The true or false test passed** (26 points or more out of 32, and at least 2 in each criterion), separately. The minimum per criterion is not redundant: the cases do not ask about signed links or about the steps to change a key without cutting off the work; the test deals with that.

There is no averaging: a criterion at “not yet” is not offset by another at “outstanding” or by a good score on the test. The examiner's feedback does not count for this rule, either for or against.

**The thresholds are design decisions, not research results.** They are the 26 points out of 32 (81 %, almost the same as in the other stages), the minimum of 2 per criterion, the 4 statements per criterion, the two mistakes accepted when predicting the eight requests and the one-day wait. They will be adjusted when there is data from the people taking the stage.

## The true or false test

**What it measures.** Whether you recognize, in a short situation, what a rule lets through, which limit is missing or what a fact falls short of proving. It does not measure whether you can review a cloud you have not seen: that is what the cases and the checklist are for. That is why it is not enough on its own.

**What an attempt looks like.**

- 32 statements are drawn from the bank: 4 from each criterion, in shuffled order.
- Each statement has three answers: **True**, **False** and **I don't know**.
- Score: **+1** for a correct answer, **−1** for a wrong one, **0** for “I don't know”.
- You pass with **26 points or more out of 32** and **at least 2 points in each criterion**. A criterion with fewer than 2 points is flagged for review and the attempt does not pass, even if the total is enough.
- The 26 are points, not correct answers: each wrong answer takes one away. For example, 26 correct and 6 “I don't know” reach the total, and so do 27 correct, 1 wrong and 4 “I don't know”. If you answer all 32, you need 29 correct: with 28 correct and 4 wrong you score 24. In each criterion, the 2 points are met with 3 correct and 1 wrong, or with 2 correct and 2 “I don't know”.
- When the attempt closes, the score per criterion is shown, along with each statement and its answer. The explanation appears for the ones you got wrong or left at “I don't know”, and names the class to review.
- If you do not pass, review and try again with a new draw. **Wait at least a day before another attempt.** Each criterion has 8 statements and 4 are drawn: on the second attempt you have already seen, on average, half of the ones you get, and on the third, three out of four. If you try again straight away, you may pass by remembering what you saw.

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

- 32 true statements and 32 false ones: 4 and 4 in each criterion.
- True and false statements are of similar length, so that they cannot be answered by their form.
- The bank does not use the situations in [`casos.md`](casos.md).
- Several statements take up an idea from the classes with different data: having done the self-assessments helps, and remembering their answers is not enough.
- The situations are fictional. What they state comes from the stage's classes and their sources.

## What was actually run

- **The access requests in questions 1 and 2.** We wrote the policies of the four cases in files and ran the evaluator from the class 8 lab, on Python 3 and Linux: the cloud as it is, fixed, and with the change each case asks about. The tables under “To compare” come from there. It is an evaluator for studying, and not AWS's: we tried nothing in a real account.
- **The part on your computer.** We ran the commands in a copy of the lab, in Spanish and in English.
- **The container configurations** were not launched with Docker. They are decided from what the classes and their sources say.
- **The logs, the contracts and the systemd units** were written for each case, in the form of the ones that appear in the classes. They are not copied outputs.

## Sources

All of them are linked and explained in our own words; no text was copied from any.

**For the cases.** The organizations, the policies and the logs are our own. The classes carry the sources for each topic. These are the most used:

- How the permissions of an identity and of a bucket are put together, and that a `Deny` wins: [Policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html), by Amazon Web Services.
- What is up to the provider and what is up to the customer: [Shared responsibility in the cloud](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility), by Microsoft.
- What the general block covers: [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html), by Amazon Web Services.
- The names of the S3 events, and how a request without an account appears: [Amazon S3 CloudTrail events](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-logging-s3-info.html) and [Identifying Amazon S3 requests using CloudTrail](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-request-identification.html), by Amazon Web Services.
- The socket, the account and the options of a container: [Docker Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html), by OWASP. That the privileged mode turns off the filter: [docker container run](https://docs.docker.com/reference/cli/docker/container/run/), by Docker.
- What `sub` says in a GitHub token: [OpenID Connect reference](https://docs.github.com/en/actions/reference/security/oidc), by GitHub.
- That the addresses in the cases are reserved for examples: [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737).

**For the way of assessing.** For these papers we read the abstract, not the full text:

- Taking points away for wrong answers can make a true or false test more reliable, because it discourages guessing and penalizes what people wrongly believe they know: Burton (2004), [Multiple choice and true/false tests](https://doi.org/10.1080/02602930410001689153). There is no agreement: Frary (1988), [Formula Scoring of Multiple-Choice Tests](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), considers it inappropriate for most classroom testing. Here it is used so that “I don't know” is a useful answer.
- Marking yourself with a checklist: Double, McGrane and Hopfenbeck (2020), [The Impact of Peer Assessment on Academic Performance](https://doi.org/10.1007/s10648-019-09510-3). Peer assessment improved performance compared with no assessment, and no significant difference was found compared with self-assessment. That does not prove they are equivalent.
- Moving on by mastery and trying again: Kulik, Kulik and Bangert-Drowns (1990), [Effectiveness of Mastery Learning Programs](https://doi.org/10.3102/00346543060002265). They found better exam results, and also that self-paced programs often reduce how many people finish. It does not prove the threshold on this page.
- A general assistant can improve practice and worsen what is done later without help: Bastani and colleagues (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). That is why the examiner is optional and does not decide.
