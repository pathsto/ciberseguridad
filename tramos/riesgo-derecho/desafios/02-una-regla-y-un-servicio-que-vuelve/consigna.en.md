---
original: dd2b2e8ad065
---

A furniture storage business has a rule so that nobody takes what belongs to someone else, and ten sheets that seem to show it is followed. It also has a plan for when the computer breaks down. You check both, and fix them where they fail.

<!-- con-niveles
**The whole challenge uses classes to go deeper:** 4, 5 and 6. If you did only the essential ones, leave it for when you do those classes.
-->

- **Allowed help: the readings of classes 4 to 6.** The assistant only comes in once you have finished, if you want hints.
- **Where to do it.** On paper, with a calculator, or in a file of your own. If you are going to use an assistant, a file is better, so that you can paste it. You can stop at the end of any part.

## The case

Fictional case, with made-up data. At a furniture storage business, people rent numbered units to leave their things in. Today is Monday 14 June 2027. This is everything that is known:

1. The service that matters most is **taking things out**: someone comes, the gate of their unit is opened and they take something away. It is open Monday to Saturday, from 9:00 to 18:00.
2. Ercilia runs the business and is there Monday to Saturday. The front desk is staffed by Berta, Monday to Friday, and Mirna, on Saturdays. Saúl goes with every load, Monday to Saturday.
3. The **records program** is on the front desk computer. For each unit it keeps the name, the ID number and the phone of whoever rents it, the appointments given and the exits.
4. The appointments are given by `turnos` (appointments), an **agent**: a program that reads the messages, decides a time and writes it down in the records program. Without that program it cannot read or write anything.
5. Before each exit an **exit sheet** is filled in by hand: the unit, the time when the ID was compared with the record, whether it matches and the initials of whoever compared it.
6. The gate records each exit by itself, with day, time and unit. Nobody can change that list, and it is complete. Its clock shows the same time as the one on the front desk.
7. Since May, by Ercilia’s decision, Saúl takes a photo of every load that leaves. The insurance company asks for it.

**Today’s rules**

- **A.** Before each exit, Berta compares the ID of the person taking things out with the record.
- **B.** No photos are taken in the storage area.
- **C.** The data in the records is not printed.
- **D.** On Fridays, whoever is on the front desk prints the list of units, with name, ID number and phone, and keeps it in the safe.
- **E.** The records are treated with due discretion.

**Four moments in a week**

- **a.** Tuesday, 11:00. Saúl takes a photo of a load that is leaving.
- **b.** Thursday, 15:00. A man asks Berta who unit 12 belongs to.
- **c.** Friday, 17:30. Berta has to print the list.
- **d.** Saturday, 10:00. Mirna sees someone who has come to take out an armchair.

**The exits from 7 to 12 June.** There are ten on each side:

| Gate | Unit | Opened | | Sheet | Unit | Compared | Initials |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P1 | 14 | Monday 7, 10:15 | | H1 | 14 | Monday 7, 10:05 | B |
| P2 | 31 | Monday 7, 16:40 | | H2 | 31 | Monday 7, 16:30 | B |
| P3 | 8 | Tuesday 8, 11:05 | | H3 | 8 | Tuesday 8, 10:55 | B |
| P4 | 22 | Wednesday 9, 9:30 | | H4 | 22 | Wednesday 9, 9:20 | B |
| P5 | 14 | Wednesday 9, 15:10 | | H5 | 14 | Wednesday 9, 15:00 | B |
| P6 | 40 | Thursday 10, 12:20 | | H6 | 40 | Thursday 10, 12:10 | B |
| P7 | 5 | Thursday 10, 17:45 | | H7 | 5 | Thursday 10, 17:55 | B |
| P8 | 27 | Friday 11, 10:50 | | H8 | 27 | Friday 11, 10:40 | B |
| P9 | 33 | Friday 11, 16:05 | | H9 | 33 | Friday 11, 15:55 | B |
| P10 | 19 | Saturday 12, 11:30 | | H10 | 12 | Friday 11, 16:20 | B |

All ten sheets say “matches: yes”.

**Four other pieces of evidence**

- **E1.** The sheet with rules A to E.
- **E2.** A photo taken today of the pad of exit sheets, on the front desk.
- **E3.** Mirna says: “On Saturday I compared the ID. I forgot the sheet”.
- **E4.** Today Ercilia went to the front desk with an ID that did not match, as a test. Berta compared it and did not open the gate.

**If the front desk computer breaks down.** Ercilia set both limits:

- **Time:** 6 hours. Anyone who has hired a van loses it if they wait longer.
- **Data:** 4 hours. The last 4 hours can be put together again with the exit sheets and the messages.

The program is copied every night at 21:00, to a server elsewhere. It is repaired by an outside technician, who does one thing at a time, in this order:

| Step | How long it takes | What it needs first |
| --- | --- | --- |
| 1. Get another computer | 3 h | Nothing |
| 2. Install the records program | 1 h | Step 1 |
| 3. Bring back the latest copy | 2 h | Step 2 |
| 4. Connect the agent again | 1 h | Step 3 |
| 5. Enter what was written on paper | 30 min | Step 3 |

Things can be taken out normally again when the program is working **and** what was written on paper has been entered.

**The plan, printed and stuck next to the front desk**

1. Ercilia decides to start. If Ercilia is not there, whoever is on the front desk.
2. Call the technician. The phone number is in the records program.
3. The password for the copy is in a sealed envelope, in the safe. Ercilia or whoever is on the front desk can open it.
4. Meanwhile, things are taken out all the same, without comparing, and it is written down on paper.
5. The agent tells the people who have an appointment.
6. It is over when the program opens.

On Thursday 20 May they all read it aloud together. It took 25 minutes and nobody saw anything wrong with it.

The rules belong to this made-up business. None of this is legal advice.

## What to do

If you rely on something the case does not say, make it clear: “I assume”, “may” or “it is not known”.

Before you start, write down whether you think rule A was followed in all ten exits. It is for you: compare it later with part 2.

**1. A rule that can be followed.**

1. For each moment, from *a* to *d*, say which rule or rules it touches and how they clash: **they contradict each other**, **someone is missing**, **it forbids what has already been decided** or **nobody can tell** whether it was followed.
2. Rewrite rule A with its five parts: who, what they do, when, what piece of data shows it and what is done if it cannot be done. It has to work on Saturdays too. Add what that data does **not** show.
3. The owner of unit 31 is in hospital and wants her daughter to take out a bed on Thursday 17. The ID is not going to match. Write the exception: which rule is not followed and why, who asks for it and who grants it, how long it lasts and what is done instead.

**2. Was it followed?**

1. For E1 to E4 say what each one shows: that the rule is **written**, that it **exists**, that it **worked**, or **none of the three** on its own. Add something it does not show.
2. Match the exits recorded by the gate with the sheets, one by one. In how many was the ID compared before opening? What about the others? Which sheet has no exit?
3. Ercilia says: “Ten exits and ten sheets: it was always followed”. Write the conclusion that can be signed, with five parts: control, period, cases looked at, what was found and what is not known.
4. Suppose that instead of looking at all of them you had drawn two of the ten exits by lot. In how many of the possible pairs would you have seen no failure at all? And if Berta chooses the two?

**3. Does it come back in time?** Suppose the computer breaks down on Tuesday 15 June at 9:30. Monday night’s copy opens without trouble.

1. At what time can things be taken out normally again with today’s order? And with the best order? Does either meet the limit?
2. How many hours of data are lost that day? And in the worst case?
3. There are five improvements. For each one say what it changes and whether it is enough:
   - **v.** Copying every 4 hours.
   - **w.** Having a spare computer: step 1 goes down to 30 minutes.
   - **x.** Adding another person to connect the agent while the technician carries on.
   - **y.** Copying twice a day, at 9:00 and at 21:00.
   - **z.** A faster disk: step 3 goes down to 1 hour and 45 minutes.
4. Choose the smallest number of improvements that meets both limits, and show the calculation.

**4. A plan that can be followed.**

1. Four of the six lines of the plan fail. Say which ones and why.
2. Rewrite them. With the program down, nobody takes anything away without something being compared that they did not bring themselves.
3. What does the reading on 20 May show and what does it not? Write a test that shows whether the whole plan makes it in time: what is done, where, what is measured, what can be seen at the end, who does it and on what day.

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

- **An exit:** put your finger on the gate’s line and look for its sheet by unit and day. Then look at the times.
- **A return time:** add up from 9:30, step by step.
- **A line of the plan:** ask yourself whether what it uses works with the computer broken.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it, nor does it approve the stage. The text to copy is under “Ask your assistant for a review”. Use it before you open the solution. A free one will do.

- **When it asks for your work,** paste your four parts in a single message.
- **For each objective it answers** “achieved” or “not yet”, with the sentence or the calculation of yours that shows it. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.
- **It does not decide for you.** If a “not yet” argues with your decision and does not name something that is missing, it does not count. You can take or leave its suggestions.

**It can be wrong**, even when it sounds sure. Do not believe it without looking:

- **Look for each quotation in your text.** If the sentence is not there, or does not say that, ask it to review its answer. Do that when it says “achieved” too.
- **If it says a fact does not come from the case,** look for the line yourself.
- **If it argues with a calculation or a match,** do it again.
- **If it tells you your rule cannot be followed,** ask it for the day and time when it fails.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer. If it changes its mind only because you insisted, that proves nothing.
- If it makes up rules, writes the answer for you or stays confused, start a new chat or go on without it.

## If you get stuck

- **You do not know how a rule clashes.** Follow the person at that time and read all five rules, not the first one. Go back to [reading 2 of class 4](../../clases/04-una-politica-que-alguien-pueda-cumplir/lectura-2.en.md).
- **Your exception is missing something.** Answer the four questions in [reading 3 of class 4](../../clases/04-una-politica-que-alguien-pueda-cumplir/lectura-3.en.md).
- **The totals look right to you.** Match case by case. Go back to [reading 2 of class 5](../../clases/05-que-evidencia-alcanza/lectura-2.en.md).
- **You do not know how to count the pairs.** Go back to [reading 3 of class 5](../../clases/05-que-evidencia-alcanza/lectura-3.en.md).
- **The return time does not add up.** Look at which steps taking things out needs and which it does not. Go back to [reading 2 of class 6](../../clases/06-seguir-trabajando/lectura-2.en.md).
- **The plan looks fine to you.** Go through it with the computer broken. Go back to [reading 3 of class 6](../../clases/06-seguir-trabajando/lectura-3.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the part where you got stuck.

> **Source:** the case, the data and the tasks are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
