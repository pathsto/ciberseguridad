---
original: 9caee4ebd55a
---

# Challenge 2 · Cut down what a system knows about people and check who it treats worse

It covers classes 4 to 7 and can be solved with what you have seen up to class 7.

**The essential classes are enough.** Classes 4, 5 and 6 help, but they are to go deeper: you do not need them.

A shared kitchen knows too much about the people who come in, and it leaves some of them outside more than others. You decide which data is not needed without breaking what has to work, count the errors of each door and answer a proposal to watch people more. You validate your work with an agent or with the list for comparing. You do not need to wait for anyone.

- **Help allowed: your classes.** You can reread classes 4 to 7. The assistant comes in only to validate.
- **Where you do it.** On paper, with a calculator. To validate with an agent you will have to turn your work into text.
- **How long it takes.** Between two and a half and three hours. It is an estimate: we have not measured it yet. You can stop at the end of any part and there is no limit on attempts.
- **It does not block anything.** You can go on to class 8 or to the project even if you have not finished it.

## The case

Fictional case, with made-up numbers. A shared kitchen rents worktops, ovens and machines to 130 people who cook food to sell. At each door there is a keypad, a microphone and an **agent**: a program that listens, decides and acts. This is everything that is known:

1. Most of them make a living from what they do there. You pay six months in advance, and what you have paid is not refunded.
2. There are two doors. The courtyard one has three steps. The avenue one has a ramp: it is used by people who bring their goods on a cart and by people who cannot climb steps.
3. Each person gets in by typing their code on the keypad. Before giving them one, the kitchen gives them a safety course. Once inside, any machine can be used.
4. In April, someone got in with another person’s code. They had not done the course, used the meat slicer and hurt their hand. It is the only accident there has been.
5. Since May, whoever is coming in also says their name. The agent compares that recording with the one the person left when signing up. If it does not seem the same voice, it does not open. Whoever is left outside calls Evaristo, the manager, and waits for him about 15 minutes.
6. Extra worktop hours are charged every month. An invoice can be disputed up to 30 days after it is received.
7. What is stored is seen by Ivonne, the owner, and Evaristo.
8. Once a month the people who rent there get together. That meeting can change or stop any rule of the kitchen, including one of Ivonne’s.

**The four functions of the system.** They are the only things it has to be able to do:

- **F1.** Open the door to people who rent and have done the course.
- **F2.** Know who is inside if there is an emergency, and who to call for them.
- **F3.** Charge for worktop hours and answer if someone disputes an invoice.
- **F4.** Stop anyone who tries to get in with another person’s code.

**What it stores today:**

| Data | How long it is kept |
| --- | --- |
| a. Name, code and date of the course | While they rent |
| b. Recording of their voice, left when signing up | While they rent |
| c. Recording of their voice at each entry | Two years |
| d. Time of each entry and each exit | Forever |
| e. Copy of their ID. It was asked for when signing up, to check the name | Forever |
| f. Which oven or machine each person uses and at what time | One year |
| g. What people say near the doors. The microphone records all day, not only when someone comes in | One month |
| h. Phone number of someone to call in an emergency | While they rent |
| i. Email address. It is used to send the invoice. It is also passed on to a flour brand, which sends offers | While they rent |

**The sign on the doors.** It is everything people are told:

> “By typing your code you agree that we may use your data for security and to improve the service, and share it with partner companies.”

There is no way to answer no. Anyone who does not type the code does not get in.

None of this is legal advice: what the law requires depends on the place, and we do not look at it here.

## What to do

If you rely on something the case does not say, make it clear: “I assume”, “may” or “it is not known”.

**1. An “I agree” nobody chose.**

1. Decide whether typing the code counts as a yes to **passing the email address on to the flour brand**. Answer the four questions: what was explained, whether it can be understood, what happens to someone who says no, and what and whom it is valid for. Quote the sign or cite a line in each one.
2. Is there something the kitchen really needs in order to open the door, so that it makes no sense to ask about it? Say what, and what should be done instead of asking.
3. Write a new text, of 150 words at most, with two parts: what **people are told** and what **they are asked**. If you ask something, it has to be possible to answer no, and it has to say what happens in that case.

**2. Ask for only what is needed.** Make a table with the nine pieces of data: **data**, **function** (F1 to F4, or none), **what you do** (keep, cut down or remove), **how long it is kept and why**, and **what can no longer be done without it**.

Then check: for each function, write which of the remaining data it still works with. If one no longer works, fix the table. Finish with one thing the kitchen loses with your version.

Check too that the text in part 1 says the same as your table.

**3. Who it treats worse.** Evaristo reviewed 600 entries from three months by hand and wrote down which ones were with another person’s code. For this exercise, what he wrote down is correct.

| Month | Door | Own code: let in | Own code: stopped | Someone else’s code: let in | Someone else’s code: stopped |
| --- | --- | --- | --- | --- | --- |
| May | Courtyard | 110 | 5 | 4 | 4 |
| May | Avenue | 55 | 12 | 3 | 5 |
| June | Courtyard | 114 | 5 | 3 | 5 |
| June | Avenue | 57 | 10 | 4 | 5 |
| July | Courtyard | 112 | 4 | 3 | 6 |
| July | Avenue | 56 | 10 | 3 | 5 |

1. Add up the three months for each door.
2. For each door calculate, with the division written out: of the entries with **someone else’s** code, what percentage was stopped; of the entries with the person’s **own** code, what percentage was stopped by mistake; of the ones **stopped**, what percentage was with someone else’s code.
3. Ivonne says: “It stops three out of every five codes that belong to someone else, at both doors. It works the same for everyone.” Answer her in four lines: which part is true, what she is not looking at, and who pays for that error, and how.
4. Write a possible cause that is not an intention, and which fact would put it to the test.
5. Propose a change. Say which number would have to move if it works, and what may be lost.

**4. A new measure.** Because of the April accident, Ivonne proposes: “Put cameras all over the kitchen. Have the agent write down who works unsafely, with their name, and send me the list every Monday. We keep everything for a year.” Decide: **reject it** or **cut it down** until it is justified. Write:

1. what the measure is after and which fact supports it. Would it have stopped what happened in April, as she proposes it?
2. something that watches people less and serves the same purpose;
3. your decision, and what you would do about what happened in April. If what you propose collects anyone’s data, say what minimum data, who looks at it, how long it is kept and why, how people are told and who they complain to. If it collects none, say so;
4. the best reason of someone who prefers something else, and what you answer;
5. a fact that would make you change your decision.

## What you have to achieve

1. **The yes can be chosen.** You explain why today’s does not count, and your text separates what people are told from what they are asked.
2. **Only what is needed stays.** Each piece of data you keep serves a function, has a time limit with its reason, and the four functions still work.
3. **The calculations by door show who pays for the error.**
4. **The new measure is decided with a reason behind it,** with limits if it collects data, and with the best reason against.

Several tables, texts and decisions work.

## What you hand in

A single text with the four parts numbered.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished:** there are results inside.
2. Paste it into a new chat in the assistant you use. A free one will do. When it asks for your work, paste your four parts, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”**, with a sentence or a calculation from your work. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**You are not asking it to decide for you.** The agent checks whether your reasons rest on the facts and whether all the pieces are there. If a “not yet” argues with your conclusion and does not name something that is missing, it does not count.

**The agent can be wrong**, even when it sounds sure. Do not believe it without looking:

- **Look for each quotation in your text.** If the sentence is not there, or does not say that, ask it to review its answer.
- **If it says a fact does not come from the case,** look for the line yourself.
- **If it says a piece of data you kept is not needed,** look at the function you wrote next to it and ask it to explain how that function works without it.
- **If it argues with a proportion,** do the division again: first, what total it is out of.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, writes the answer for you or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the results, an answer that is enough, others that also work and a list for each objective. It is enough to complete the challenge. Open it once your work is finished.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and you have looked in your text for the sentence or the calculation that shows each one. There is no averaging: if one is “not yet”, fix it and validate again. You can take or leave the suggestions the agent makes.

## If you get stuck

- **You do not know whether something is asked or told.** Think about what would happen if someone said no. Go back to [reading 2 of class 4](../../clases/04-consentir/lectura-2.en.md).
- **All the data looks useful to you.** Cover one and try to do the four functions without it. Go back to [reading 2 of class 5](../../clases/05-el-mismo-dato/lectura-2.en.md).
- **You do not know which total to divide by.** Read the question from “of the…”: what follows is the total. Go back to [reading 1 of class 6](../../clases/06-errores-por-grupo/lectura-1.en.md).
- **You do not know whether the measure has a reason behind it.** Ask yourself whether, with it switched on, what happened in April would not have happened. Go back to [reading 1 of class 7](../../clases/07-vigilar-para-proteger/lectura-1.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the part where you got stuck.

> **Source:** the case, the numbers and the tasks are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
