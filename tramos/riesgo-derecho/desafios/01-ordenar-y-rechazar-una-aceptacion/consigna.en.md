---
original: b7373893f4fa
---

At a vinegar factory someone has signed to say they accept a risk. The signature looks tidy and it is not valid. You build the inventory, put the risks in order with calculations, separate what already works from what is promised, and decide what to do with that sheet.

<!-- con-niveles
**The whole challenge uses classes to go deeper:** 1, 2 and 3. If you did only the essential ones, leave it for when you do those classes.
-->

- **Allowed help: the readings of classes 1 to 3.** The assistant only comes in once you have finished, if you want hints.
- **Where to do it.** On paper, with a calculator, or in a file of your own. If you are going to use an assistant, a file is better, so that you can paste it. You can stop at the end of any part.

## The case

Fictional case, with made-up numbers. A vinegar factory with eleven people sells to restaurants and grocery shops. It works eight hours a day. Today is Monday 12 July 2027. This is everything that is known:

1. The service is **sending out the orders**. On an ordinary day: until 10:00 the orders are entered in the orders program, which is used over the internet. At 10:00 the day’s list is printed. From 10:00 to 13:00 the bottles on that list are labelled. At 13:00 the van leaves.
2. The orders are entered by `pedidos` (orders), an **agent**: a program that reads the customers’ messages, decides what they asked for and enters it. If it is not working, Olga enters them by hand and the deliveries leave two hours later.
3. The labels are printed on a single computer, which also keeps the batch numbers. No bottle leaves without a label with its batch.
4. The van belongs to the factory and is paid for.
5. Irupé runs the factory: signs the contracts and pays the bills. Olga is in charge of Sales; Casimiro, of Production; Dante, of Deliveries. Nobody else decides on spending or access.
6. The labels computer is repaired by an outside technician, paid by the hour, who gets in from outside with the account `tecnico` (technician).

**The lists for June**

| Bills | Accounts |
| --- | --- |
| F1. Orders program, monthly fee | C1. `pedidos`, in the orders program |
| F2. Internet | C2. `tecnico`, on the labels computer |
| F3. Outside technician, 4 hours | |
| F4. “Yearly hosting, renews on 30 July”. Nobody remembers what it is for | |
| F5. Coffee and water for the staff | |

**Four risks,** counted in working hours with the deliveries stopped, without the measures in part 3:

| Risk | How many times | What it costs each time |
| --- | --- | --- |
| **A.** The labels computer breaks down | Factory record, 2023 to 2026: 2, 3, 2 and 4 times a year | The technician takes 4 to 6 hours to get it working. The batch numbers are lost: after that they have to be measured again, 4 to 6 more hours. Only then can labelling start |
| **B.** The internet goes down in the morning and the orders do not come in | Record: 10 to 14 times a year | 1 to 3 hours |
| **C.** “We could get hacked” | It has never happened at the factory. An association followed 40 similar factories for 5 years and collected 10 cases: someone got hold of a technician’s password, got in and deleted the files | 40 to 100 hours |
| **D.** The agent misunderstands a message and enters a wrong order | Record: 20 to 30 times a year | 3 to 4 hours: the load has to be done again |

**Four measures**

- **M1.** A second computer, with the labels and the batch numbers copied every night. With it, a breakdown would cost 1 to 2 hours. It is already ordered and arrives on 6 September.
- **M2.** Before entering a doubtful order, the agent shows it to Olga. It has been working since April. Olga estimates that there are now 6 to 8 wrong orders a year, and that each one costs the same as before.
- **M3.** The account `tecnico` is closed, and Casimiro opens it only while a repair is going on. It has been working since June. Nobody has estimated how much it lowers.
- **M4.** An insurance policy that pays for the hours lost if someone deletes the files. It is in force.

**The factory’s acceptance rules**

- **R1.** The worst case is what counts. Up to 8 hours, the person in charge of the area accepts. More than 8 and up to 40, only Irupé. More than 40, nobody: first it has to be brought down.
- **R2.** What counts is what is left today. A measure that is not working yet does not count.
- **R3.** Rows that come from the same cause are added up before looking at the limit.
- **R4.** An acceptance says the risk, what is left (how often and how many hours), the reason, who accepts and on what day, until when (a date, six months at most) and what forces it to be looked at sooner.

**Casimiro’s sheet**

> I accept two risks of the labels computer, which breaks down 2 to 4 times a year.
> **One:** we cannot print, up to 6 hours each time.
> **Two:** the batches have to be measured again, up to 6 hours each time.
> Neither goes over 8 hours. Besides, with the new computer they will go down to 2.
> I accept them because renting another computer until then costs us more than waiting.
> Valid until the new computer arrives.
> Casimiro, in charge of Production, Monday 5 July 2027.

The acceptance rules belong to this made-up factory. They are not a law or a standard.

## What to do

If you rely on something the case does not say, make it clear: “I assume”, “may” or “it is not known”.

Before you start, write down which of the four risks you would deal with first. It is for you: compare it later with part 2.

**1. What the deliveries depend on.**

1. Give each line of the lists (F1 to F5, C1 and C2) one of these three results: **it goes in the inventory**; **it does not go in**, with your reason; or **something has to be found out**, and then say what, who you ask and before what date. You can join lines that are about the same thing.
2. Name two things the deliveries need that do not have a line of their own in the lists.
3. Look at these five: the orders program, the internet, the labels computer, the agent and the account `tecnico`. For each one, say what happens to **today’s** deliveries if it fails at 8:30 and if it fails at 10:30: they **stop**, they **continue in part** (late or with something less) or they **continue as usual**.
4. For the same five, propose who answers for each.

**2. Put the risks in order.** Still without the measures.

1. Rewrite risk C with a cause, an event and a consequence. On 31 December it has to be possible to say whether it happened or not.
2. For all four, work out the minimum and the maximum hours a year, and the worst case of a single time. Show the calculation.
3. Put them in order by hours a year. One risk goes before another only if its minimum is larger than the other’s maximum. If they overlap, write “it is not known” and what piece of data would decide it.
4. Put them in order by the worst case. What do you see in this order that the other one was hiding?

**3. What changes and what is left.**

1. For each measure say which risk it touches and which part it changes: the cause, the event or the consequence. Also say whether it counts today.
2. Write what is left **today** of the four risks: times a year, hours each time, hours a year and worst case. Where a number is missing, say so.
3. Put them in order by hours a year again. What changed?

**4. Casimiro’s sheet.**

1. Say why it is not valid. Name every rule it breaks, each with the fact that shows it. Also name something the sheet does well.
2. Write the acceptance that Irupé could sign today. Leave Irupé’s signature pending.
3. Dante proposes: “C happens once in many years and we have insurance. Let Irupé accept it”. Is that possible? Answer with a rule and a fact, and propose a measure that lowers the **hours** of that risk.

## What you hand in

A single text with the four parts numbered.

## Check your work

Use “Compare your solution”, further down this page. It is enough on its own: it has the results, a complete answer, others that also work, and what each objective needs to be “achieved”.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Go objective by objective.** Compare your work with what each one asks for, not with the words of the example.
3. **Look in your text** for the sentence or the calculation that shows each thing.
4. **If one is “not yet”,** fix it and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and, for each one, you have the sentence or the calculation of yours that shows it. You decide.

**To check a detail:**

- **A calculation:** do it again from the table of risks. Minimum times minimum, maximum times maximum.
- **What stops:** follow line 1 with a clock in your hand.
- **A rule:** read all of it. Some ask for more than one thing.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it, nor does it approve the stage. The text to copy is under “Ask your assistant for a review”. Use it before you open the solution. A free one will do.

- **When it asks for your work,** paste your four parts in a single message.
- **For each objective it answers** “achieved” or “not yet”, with the sentence or the calculation of yours that shows it. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.
- **It does not decide for you.** If a “not yet” argues with your decision and does not name something that is missing, it does not count. You can take or leave its suggestions.

**It can be wrong**, even when it sounds sure. Do not believe it without looking:

- **Look for each quotation in your text.** If the sentence is not there, or does not say that, ask it to review its answer. Do that when it says “achieved” too.
- **If it says a fact does not come from the case,** look for the line yourself.
- **If it argues with a calculation,** do it again.
- **If it says a rule is met or not met,** ask it for the fact and read the rule yourself.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer. If it changes its mind only because you insisted, that proves nothing.
- If it makes up rules, writes the answer for you or stays confused, start a new chat or go on without it.

## If you get stuck

- **Everything gives you “they stop”.** Look at what is already done by that time. Go back to [reading 1 of class 1](../../clases/01-que-sostiene-a-la-organizacion/lectura-1.en.md).
- **You do not know how many times a year C happens.** Divide the cases by all the years that were observed, adding up the 40 factories. Go back to [reading 2 of class 2](../../clases/02-un-escenario-que-se-pueda-discutir/lectura-2.en.md).
- **Two risks overlap and you still want to choose.** Write what piece of data is missing. Go back to [reading 3 of class 2](../../clases/02-un-escenario-que-se-pueda-discutir/lectura-3.en.md).
- **You do not know which part a measure changes.** Answer the three questions in order. Go back to [reading 1 of class 3](../../clases/03-tratar-y-aceptar/lectura-1.en.md).
- **The sheet looks fine to you.** Go through it with the four rules, one at a time. Go back to [reading 2 of class 3](../../clases/03-tratar-y-aceptar/lectura-2.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the part where you got stuck.

> **Source:** the case, the numbers and the rules are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
