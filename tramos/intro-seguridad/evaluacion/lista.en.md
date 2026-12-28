---
original: 9c11e7624fd5
---

# Checklist for Introduction to Security

This is the stage's rubric, written as boxes you can observe. Use it after answering a [case](casos.md), a practice run with a new case, or the [examiner](examinador.md):

- **With a case:** from what you wrote or recorded.
- **With the examiner:** from your own sentences, copied from the chat. You tick the boxes yourself.

**How to tick.**

1. Before comparing, write down your confidence from 1 (very little) to 5 (a lot) for each criterion.
2. Tick a box only if you can copy, next to it on your sheet, **the sentence of yours that proves it**. A box without a sentence does not count. Neither does something said in general, without using the case. For the diagram boxes, copy the names and labels exactly as they are in your drawing.
3. If the sentence contradicts a fact the case gave you when you answered, or takes as certain something the case does not say, the box does not count. A prediction that did not come true does count: what went wrong is said in the next box. Being different from “To compare” is not enough to rule it out: it stands if it rests on a fact from the case.
4. After ticking, compare with your confidence: where did you think you knew more than you showed?

Style, length and fluency earn nothing.

**Levels.** A criterion is **achieved** when all its “Achieved” boxes are ticked, and **outstanding** when the “Outstanding” box is ticked as well, done without being asked. If any “Achieved” box is missing, it stays at **not yet**.

**All eight criteria are essential.** For the stage to count as passed for you, all eight have to be achieved or outstanding in a new case **and** in its variant, on another day. The full rule, with the true or false test, is in the [assessment rule](README.md). Criteria 6, 7 and 8 are those of the stage's final assessment. The layers and the two tests in 8 are added by this kit. There is no grade and no average: a criterion at “not yet” is not offset by another one at outstanding.

## 1. What is protected · essential

Achieved:

- [ ] I named the specific asset (the information, the account, the service), separate from the device or screen that shows it. <!-- c01 -->
- [ ] I said which property is affected (confidentiality, integrity or availability) and justified it with a fact from the case. <!-- c02 -->
- [ ] I separated what is on record (exposed, changed, interrupted) from what is not (that someone read it or used it). <!-- c03 -->

Outstanding:

- [ ] I said which other property is affected, or which one does not apply in the case, and why. <!-- c04 -->

## 2. Who could and what is on record · essential

Achieved:

- [ ] I separated the possible motive from the opportunity: what access each person or account had, to what and for what. <!-- c05 -->
- [ ] I did not attribute the event to anyone without evidence linking them to the change, and I said what record would be missing. <!-- c06 -->
- [ ] I left at least one other explanation open (a mistake, another person, another cause). <!-- c07 -->

Outstanding:

- [ ] I said what the system would have to log for my conclusion to change. <!-- c08 -->

## 3. Risk and what to do · essential

Achieved:

- [ ] I estimated likelihood and impact separately, with criteria from the case and without inventing percentages. <!-- c09 -->
- [ ] I chose a risk response (reduce, avoid, accept, share or transfer) and justified it by the damage it reduces. <!-- c10 -->
- [ ] I wrote down the residual risk: what could go wrong even if the measure works. <!-- c11 -->

Outstanding:

- [ ] I compared it with another possible response and said what price it would have. <!-- c12 -->

## 4. Within the permission · essential

Achieved:

- [ ] I compared what is proposed with what the job covers (object, action, time frame), even when the goal is the same. <!-- c13 -->
- [ ] For what the job does not cover, I proposed stopping and leaving a written query for whoever is responsible, without widening it. If it covers everything, I said so and named one change that would fall outside it and need a query. <!-- c14 -->
- [ ] I told apart what Article 153 bis says (without authorization or exceeding the authorization held) from the path's rule (written authorization), without declaring that someone committed a crime. <!-- c15 -->

Outstanding:

- [ ] I wrote the scope that would be needed: who commissions it, what is done, until when and what is left out. <!-- c16 -->

## 5. The control that applies · essential

Achieved:

- [ ] I chose the control that deals with the problem in the case (the credential and its factors, the channel with TLS, the permission, the query or the output in the web application, what an agent can do, or how the person asking is checked) and said why. <!-- c17 -->
- [ ] I said why at least one other proposed measure does not deal with this problem. <!-- c18 -->
- [ ] Before reading “To compare”, I wrote down what I expected the record in the case to show. <!-- c19 -->
- [ ] With the new fact, I said whether I was right and what that fact does not show. <!-- c20 -->

Outstanding:

- [ ] I marked where the chosen control stops: which leg, which action or which use is left out. <!-- c21 -->

## 6. The system in a diagram · essential

Achieved:

- [ ] In the drawing I separated the outside people and companies, the programs, and the places where something is stored. <!-- c22 -->
- [ ] Each arrow says which data it carries and has a program at one end at least. <!-- c23 -->
- [ ] I marked at least one trust boundary and said what changes there: who is in control or who has permission. <!-- c24 -->
- [ ] I noted next to the drawing, as a question, something the case does not say and that matters for protecting it. <!-- c25 -->

Outstanding:

- [ ] I followed a piece of data to every place where it ends up and named one that did not show at first glance. <!-- c26 -->

## 7. Three threats · essential

Achieved:

- [ ] I wrote down three different events, each in a place in my drawing. <!-- c27 -->
- [ ] I said what is lost in each one and gave it the STRIDE category that matches that loss. <!-- c28 -->
- [ ] For each one I said whether a control is on record, with the fact from the case, or wrote “not on record”. <!-- c29 -->

Outstanding:

- [ ] I named another threat that already has a control or does not apply to this system, and the fact that shows it. <!-- c30 -->

## 8. Which one first, and with which layers · essential

Achieved:

- [ ] I chose one threat and compared it with another by the harm, by who can try it and by what is on record today. <!-- c31 -->
- [ ] I said which fact would change my mind and what is left unresolved. <!-- c32 -->
- [ ] For the one I chose, I separated what prevents it today, what detects it and what they respond with, and marked what is empty or does not count yet. <!-- c33 -->
- [ ] I proposed a measure with its two tests: an attempt that has to fail, or an alert that has to arrive, and something that has to keep working. <!-- c34 -->
- [ ] With the second fact, I said what changes and what stays the same. <!-- c35 -->

Outstanding:

- [ ] I named two defences that fall for the same cause, and what that cause is. <!-- c36 -->

## What to review if a criterion stayed at “not yet”

| Criterion | Classes of the stage |
|---|---|
| 1. What is protected | 1 · What is protected: confidentiality, integrity, availability and assets |
| 2. Who could and what is on record | 2 · Adversarial thinking: who attacks and why |
| 3. Risk and what to do | 3 · Risk: likelihood, impact and what to do with each risk; 1, “Permissions and risks” and “Recovery” |
| 4. Within the permission | 4 · Law and ethics from day one: Article 153 bis and written authorization |
| 5. The control that applies | 5 · Passwords, authentication and credential theft; 6 · Networks in one class: what travels and what TLS is for; 7 · Common web attacks, at an intuitive level; 8 · Social engineering and phishing; 13 · Agents as a new attack surface: indirect prompt injection and the lethal trifecta |
| 6. The system in a diagram | 10 · Threat modeling I: data flow diagram and trust boundaries |
| 7. Three threats | 11 · Threat modeling II: STRIDE; 8 · Social engineering and phishing; 9 · Malware and ransomware: how they get in and what they do; 13 · Agents as a new attack surface: indirect prompt injection and the lethal trifecta |
| 8. Which one first, and with which layers | 12 · Attack trees and how to prioritize; 14 · Defense in depth: prevent, detect, respond and least privilege; 9, to tell recovering data apart from being back at work |

Classes 15 and 16 are for going deeper and have no criterion of their own in this checklist. You practise them above all in the project, which you validate yourself with [this prompt or its short checklist](validar-proyecto.en.md). In the true or false test they belong to the “Roles, reviewing and finishing a model” criterion, which asks about them only if this stage asks you to do them.

## Where it comes from

- The first five criteria come from the contents of [the stage plan](../tramo.json) (confidentiality, integrity and availability; assets, threats and vulnerabilities; adversarial thinking; risk; common attacks; social engineering; the law and authorization) and from its first goal: telling facts from hypotheses, assessing the risk and choosing a measure within the permission. The last three come from its assessment without help: drawing the diagram of a new system, finding three threats and defending which one you would deal with first. The fifth brings classes 5 to 8 and class 13 together because the cases ask you to choose between their controls. For that to keep holding, each pair of cases asks for two different controls: A, the permission on the web; A2, the credential; B, the channel; B2, the output on the web; C, an agent's permission; C2, how the person asking is checked. Pair A does not ask for the channel, pair B does not ask for the credential, and pair C asks for neither the channel nor the output: what secures each class one by one is the true or false test's minimum per criterion. A future edit of the cases has to keep both things.
- The three levels and the rule of grading only what is shown are those of the challenge rubrics ([Paths To's challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 5).
- Asking for the sentence that proves each box and writing down your confidence before comparing addresses a risk: a self-checklist without evidence can give false confidence. It is the rule of the validation kit in [Paths To's challenge guide](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), section 10.
- Feedback by criterion, saying what was missing and what to review instead of giving just a grade, follows Hattie and Timperley (2007), [The Power of Feedback](https://doi.org/10.3102/003465430298487).
