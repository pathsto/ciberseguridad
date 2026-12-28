---
original: f371f8bc7129
---

A false request diverted a truck with 240 pieces of scaffolding. There were three checks, and none of them stopped it. The report blames two people and an agent. You redesign the procedure, decide who answers and rewrite what happened.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Part 3 uses class 13, and part 4 uses class 14. They are to go deeper: you can skip them. Do parts 1 and 2.
-->

- **Allowed help: the readings of classes 12 to 15.** The assistant only comes in once you have finished, if you want hints.
- **Where to do it.** On paper, with a calculator, or in a file of your own. **Do not send anyone a test message:** everything is worked out with what is written here. If you are going to use an assistant, a file is better, so that you can paste it. You can stop at the end of any part.

## The case

Fictional case, with made-up data. A company in Argentina rents scaffolding to building sites. It has twelve people. Today is Wednesday 23 June 2027. This is everything that is known:

1. Abril runs the company: signs the contracts and decides on permissions and spending. Abril is at the depot only on Mondays; on the other days Abril visits sites and answers the phone. Lisandro, from Deliveries, is there Monday to Friday, from 8:00 to 17:00. Noemí, at the front desk, Monday to Saturday, from 8:00 to 17:00. Fausto drives the truck, Monday to Saturday.
2. The contract with each site is signed at the front desk, on paper. It has the name and the phone of the **contact person**, who is the one who can ask for changes. The system has a copy of those details.
3. `repartos` (deliveries) is an **agent**: a program that reads the emails, decides what they ask for and does it. It works every day, at all hours. Its account can change delivery addresses and contact phones in the system, with no limit on how many.
4. About 8 address changes come in a day, Monday to Saturday. Almost all are genuine. Whoever asks before 16:00 expects it to count for the next day’s truck.
5. A call to confirm takes 5 minutes. Three out of ten are not answered by anyone at that moment.
6. The system makes it possible to take permissions away from the agent, to leave its changes as proposals until a person approves them with their own account, and to set a cap on changes per day.
7. The agent has a “pause” button. Lisandro and Noemí can use it. Nobody has tried it. The system keeps each change for 90 days, and nobody looks at it.
8. The contract with the company that sells the agent says: “The customer decides which permissions the agent has and reviews them”. It answers within two working days. It says nothing about damages.

**Today’s procedure for changing the address of a delivery**

1. An email arrives asking for the change.
2. The agent compares the order number and the name of the site with the ones in the system.
3. The agent changes the address.
4. The agent sends a confirmation to the same mailbox that wrote.
5. At 16:00, Lisandro looks at the day’s changes and calls the phone number that appears in the email.
6. At 7:30 the truck leaves. Fausto unloads at the address on the sheet, and whoever is there signs.

**What happened**

- **Thursday 17, 15:10.** An email arrives that says it is from the contact person of a site. The order number and the name are right. It asks to unload at another address, says it is urgent and leaves a phone number.
- **15:12.** The agent changes the address. It sends the confirmation, and from that mailbox they answer yes.
- **16:05.** Lisandro calls the phone number in the email. They confirm the change.
- **Friday 18, 8:10.** Fausto unloads 240 pieces on an empty plot. Someone signs. Fausto notices that there is no building site there.
- **Monday 21, 9:40.** Fausto tells Abril at the depot.
- **Monday 21, 10:00.** The site calls: it received nothing and never asked for a change. The 240 pieces have not turned up.

**What was found out later**

- The company’s rule says: “Any problem is told to Abril in person”.
- In April, Fausto reported a mistake of his own. Abril docked him a day’s pay in front of everyone.
- Lisandro called that number because the procedure says to call the one in the email. Nobody had told him that was a problem.

**Abril’s report**

> The agent made a mistake and Lisandro did not even look at who he was calling. Because of his carelessness we lost 240 pieces. To top it all, Fausto saw something odd and kept it to himself for three days. It was the agent: let the company that sells it pay. And the site gets charged all the same, because the order shows as delivered.

**Three articles of Argentina’s Civil and Commercial Code,** about damages. They are not complete, and the translation is ours:

- **1753.** “The principal is strictly liable for the damage caused by those who are under its authority, or by the persons it makes use of to fulfil its obligations, when the harmful event happens in the performance of the tasks entrusted or on the occasion of them.” The *principal* is whoever assigns the task.
- **1757.** “Every person is liable for the damage caused by the risk or defect of things, or by activities that are risky or dangerous because of their nature, the means used or the circumstances in which they are carried out.”
- **1758.** “In the case of a risky or dangerous activity, whoever carries it out, makes use of it or obtains a benefit from it, directly or through third parties, is liable, except as provided by special legislation.”

**The course table.** An association of rental companies offers a two-hour course against deceptions. It tried it out with 120 people: by lot, 60 took it and 60 did not. All of them went through the same exercise, before and after, on the same days. It counted who accepted a change without calling the phone number in the contract:

| | Before | After |
| --- | --- | --- |
| With the course (60 people) | 30 | 12 |
| Without the course (60 people) | 30 | 18 |

The leaflet says: “With the course, mistakes went down by 60%”. The association adds something else: if the 30 people who failed afterwards are shared out at random between the two groups, a difference of 6 or more comes up in 29 out of every 100 draws.

**None of this is legal advice.** Who pays for a harm is decided by the law of each place, with the help of a specialist.

## What to do

If you rely on something the case does not say, make it clear: “I assume”, “may” or “it is not known”.

Before you start, write down who or what you think failed. It is for you: compare it later with part 4.

**1. A procedure that holds up.** Always assume the worst: the request is perfect and whoever receives it believes it.

1. At which step does the material end up in the hands of someone who did not order it? At which earlier step did someone, alone, make the change, and who was it?
2. Steps 2, 4 and 5 look like checks. For each one say what piece of data it looks at and who brought it.
3. Write the new procedure, with the smallest number of barriers that is enough. For each one say: who does it and who does it if they are away; how long it takes; how bad it can get; and what happens if it cannot be done. Add up the minutes per day.
4. Run the five cards through your procedure. For the false ones, point to the written step that stops them. For the genuine ones, say when the truck leaves.
   - **T1, false.** The one on Thursday 17.
   - **T2, genuine.** Tuesday, 11:00. The phone in the contract is answered straight away.
   - **T3, genuine.** Wednesday, 15:30. Nobody answers the phone in the contract until Thursday at 10:00.
   - **T4, false, in two parts.** On Monday, an email asks to change the contact phone of a site. On Wednesday, another one asks to change the address.
   - **T5, false.** A voice just like Abril’s asks Lisandro not to call this time, because there is a rush.

**2. Who answers for the agent.**

1. Write six lines of the agent’s sheet: **person responsible**, **permissions**, **cap**, **what waits for a person**, **log** and **how it is stopped**. Someone else has to be able to check each one. What you decide yourself carries the word “proposal”.
2. Test it with two moments: **Saturday 26, 11:00**, the agent receives 60 change requests in an hour; and **Sunday 27, 3:00**, the same happens. For each one: who stops it or what prevents the harm, who is told and who makes it good.
3. Classify these sentences: a text in the case **says it**, it is an **interpretation** or it is a **question** for a specialist. Say why.
   - **f1.** “The contract says that the customer decides which permissions the agent has.”
   - **f2.** “Under Article 1753, the scaffolding company is liable for the agent just as it is for an employee.”
   - **f3.** “Article 1758 says that in a risky activity whoever makes use of it is liable.”
   - **f4.** “Can the scaffolding company charge the site for pieces it never received?”
4. Answer Abril, who says “it was the agent”: who takes care of it now, by name, and what is done this week for the site, without waiting until it is settled who pays.

**3. The course and the rehearsal.**

1. How much did each group go down? What part of the drop in the group with the course is also seen without the course? Say the drop in the group with the course in two ways: in percentage points and as a percentage.
2. Is the table enough to say that the course works? And to say that it does not? Write the sentence the data supports and two things the table does not show.
3. Design a rehearsal of no more than ten minutes to practise your procedure: outcome, procedure, situation, what is at hand, what can be seen at the end, clock and what is done if it does not work out. Without deceiving anyone.

**4. The report and the people.**

1. Rewrite Abril’s report. All the facts stay, including the awkward ones; the judgements go out; and at least two conditions that can be changed come in.
2. How long did Fausto take to report it? Say when you count from and why.
3. For Lisandro and for Fausto, answer the four questions in order and keep the first “yes”: **deliberate harm**, **shortcut**, **repeated carelessness**; if all three give “no”, **mistake**. Say the fact that decides it and which response it calls for.
4. Write two actions with what changes, who does it, by what date and how it can be seen that it was done. One has to be a way of reporting in a single step, which works every day. Add what the person who reports hears at that moment.

## What you hand in

A single text with the four parts numbered.<!-- con-niveles  In the essential version, 1 and 2.-->

## Check your work

Use “Compare your solution”, further down this page. It is enough on its own: it has the results, a complete answer, others that also work, and what each objective needs to be “achieved”.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Go objective by objective.** Compare your work with what each one asks for, not with the words of the example.
3. **Look in your text** for the sentence or the calculation that shows each thing.
4. **If one is “not yet”,** fix it and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and, for each one, you have the sentence or the calculation of yours that shows it.<!-- con-niveles  In the essential version only objectives 1 and 2 count.--> You decide.

**To check a detail:**

- **A check:** ask yourself who wrote the piece of data it looks at. If it came in the request, it stops nothing.
- **A card:** follow your procedure to the letter. “They would notice” is not a step.
- **A person who stops it:** look at line 1 to see whether they are there on that day and at that time.
- **A sentence about the law:** look for the words in the article. If they are not there, it does not “say it”.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it, nor does it approve the stage. The text to copy is under “Ask your assistant for a review”. Use it before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the top of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste your four parts in a single message.<!-- con-niveles  In the essential version, only 1 and 2.-->
- **For each objective it answers** “achieved” or “not yet”<!-- con-niveles  (or “not applicable”, if you did the essential version)-->, with the sentence or the calculation of yours that shows it. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.
- **It does not decide for you.** If a “not yet” argues with your decision and does not name something that is missing, it does not count. You can take or leave its suggestions.

**It can be wrong**, even when it sounds sure. Do not believe it without looking:

- **Look for each quotation in your text.** If the sentence is not there, or does not say that, ask it to review its answer. Do that when it says “achieved” too.
- **If it says a fact does not come from the case,** look for the line yourself.
- **If it says a card gets through or does not,** ask it for the exact step of your procedure.
- **If it assures you who has to pay,** do not take it: it is a question for a specialist.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer. If it changes its mind only because you insisted, that proves nothing.
- If it makes up rules, writes the answer for you or stays confused, start a new chat or go on without it.

## If you get stuck

- **Your barrier calls the phone number in the email.** Look for a piece of data that was there before the request. Go back to [reading 2 of class 12](../../clases/12-que-un-engano-no-alcance/lectura-2.en.md).
- **T3 never finishes, or finishes without confirming.** A third route is missing. Go back to [reading 3 of class 12](../../clases/12-que-un-engano-no-alcance/lectura-3.en.md).
- **Your sheet says “the company stops it”.** Look for someone who is there, who can do it and who has tried it. Go back to [reading 1 of class 15](../../clases/15-poner-un-agente-a-trabajar/lectura-1.en.md).
- **You do not know whether the law says something.** Go back to [reading 3 of class 15](../../clases/15-poner-un-agente-a-trabajar/lectura-3.en.md).
- **The table convinces you.** Look at how much the group without the course went down. Go back to [reading 1](../../clases/13-medir-algo-mas-que-clics/lectura-1.en.md) and [reading 2 of class 13](../../clases/13-medir-algo-mas-que-clics/lectura-2.en.md).
- **Your report still blames people.** Separate facts, judgements and conditions. Go back to [reading 2 of class 14](../../clases/14-reportar-sin-miedo/lectura-2.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the part where you got stuck.

> **Sources:** Congress of Argentina, [Civil and Commercial Code, updated text](https://www.argentina.gob.ar/normativa/nacional/ley-26994-235975/actualizacion), in Spanish, Articles 1753, 1757 and 1758, Argentina.gob.ar, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: our own translation of the sentences quoted. Consulted on 27 December 2026. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2. The case, the numbers and the tasks are our own.
