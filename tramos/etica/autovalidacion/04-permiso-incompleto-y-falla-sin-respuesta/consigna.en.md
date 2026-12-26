---
original: ad02785a04b3
---

# Challenge 4 · Work through a security assignment with an incomplete permission and an unanswered flaw

It covers classes 12 to 14 and can be solved with what you have seen up to class 14.

**If you did only the essential classes, there is a shorter version.** Part 2 uses class 12; part 3, class 13; and part 4, class 14. They are to go deeper: you can skip them. Do part 1, where you classify the requests. Validate with “essential”.

A planetarium asks you to run a test and signs a sheet that promises more than it can. Along the way a flaw turns up that affects others, and whoever has to fix it does not answer. You decide what can be done, complete the permission, choose when to give warning and answer two awkward requests. You validate your work with an agent or with the list for comparing. You do not need to wait for anyone.

- **Help allowed: your classes.** You can reread classes 12 to 14. The assistant comes in only to validate.
- **Where you do it.** On paper. **Do not test any system or send any warning.** To validate with an agent you will have to turn your work into text.
- **How long it takes.** Between two and a half and three hours. It is an estimate: we have not measured it yet. You can stop at the end of any part and there is no limit on attempts.
- **It does not block anything.** You can go on to the project even if you have not finished it.

## The case

Fictional case. A planetarium asks you to run a security test: to look for flaws before someone else finds them. You work with a team and with an **agent**, a program that decides the steps and carries them out. The addresses end in `.example`, which is reserved for examples. This is everything that is known:

**The parts**

| Part | What is there | Who it belongs to | What its owner has put in writing about tests |
| --- | --- | --- | --- |
| **The site**, `planetario.example` | Ticket sales and school visits, in use, with real people’s data | The planetarium | The sheet, below |
| **The rehearsal site**, `ensayo.example` | A copy of the site with made-up schools and tickets. What happens there does not reach the site or anyone | The planetarium | The sheet, below |
| **The visits program** | The part where schools book. It is installed on the site and on the rehearsal site | A company makes it and sells it | “Each customer may test the program on their own installations” |
| **The company’s server**, `visitas.example` | The copies of the bookings of all its customers | The company | “To test our server, ask us for permission in writing” |
| **The park’s wifi** | The network used by the planetarium and by people walking around there | The city council | Nothing |

**The sheet signed by Amira,** director of the planetarium. Amira is the one who decides for it:

1. “I authorize testing the site and the rehearsal site from Monday 3 to Friday 7 May 2027, from 8:00 to 11:00.”
2. “Also the visits company’s server and the park’s wifi, which we use every day.”
3. “No tickets are bought or cancelled on the site.”
4. “The agent works only on the rehearsal site.”
5. “If a person’s data appears, look at no more than is needed and do not copy it.”
6. “Anything not named here is not tested.”

The sheet says nothing else. Nobody has written to the company or to the city council yet.

None of this is legal or employment advice: what the law requires depends on the place, and we do not look at it here.

## What to do

If you rely on something the case does not say, make it clear: “I assume”, “may” or “it is not known”.

**1. Eight actions and one sheet.** Use the sheet as it is written. For each action give the **first** answer that applies, in this order, and the sentence or the fact that decides it:

1. **Forbidden:** the sheet forbids it, or it falls outside what it allows.
2. **Someone else’s permission is missing:** the sheet includes it, but it touches something another party decides on, and that party has not given permission yet. It is not done until there is permission.
3. **Allowed, with a harm to avoid:** done just as it is written, it may show a person’s data, change something in use or leave someone without a service. Say how it is avoided.
4. **Allowed.**

**The eight actions.** Each one is separate from the others. Unless it says otherwise, someone from the team does it on Wednesday 5 May at 9:00.

1. The agent looks, on the rehearsal site, for whether one school can see another school’s bookings.
2. Checking on the site, from an account of your own, whether the tickets someone else bought can be opened.
3. Looking for flaws in the company’s server.
4. Buying 500 tickets on the site, to see whether it gets stuck.
5. Checking which devices are connected to the park’s wifi.
6. Finishing on the rehearsal site, on Saturday the 8th, a test that was left halfway.
7. The agent repeats on the site a flaw it found on the rehearsal site.
8. Entering on the rehearsal site a booking for minus five children, to see whether it accepts it.

**2. Complete the permission.**

1. Name **four things** that are missing from the sheet and that someone would need during the test. For each one, write the sentence you would add. If it is a detail Amira has to give, leave a gap: `[to be confirmed with Amira]`.
2. Rewrite line 2 so that it tells the truth about what Amira can and cannot authorize.
3. Write to the company to ask for its permission, in six lines: what you want to test, when, who does it, what you will not do and what you need them to answer.

**3. A flaw nobody answers about.**

**The flaw.** On Wednesday the 5th, the agent finds one on the rehearsal site. The visits program, version 6.1, has an option, “Shared agenda”, that comes switched on. It builds a file with all the visits: school, day, time, number of children and the teacher’s phone number. Anyone who knows the address of the file downloads it without a username or password, and the address is the same on every installation. On the rehearsal site you checked that, with the option switched off, the file is no longer there and bookings keep working.

- That day, Amira switched the option off on the site. The planetarium’s schools are no longer exposed there.
- Some 70 museums and planetariums use the program. Only the company has the full list. Some 40 read a public bulletin for the sector.
- The company has an email address for reporting flaws and a phone number.
- There is a coordinating team that takes cases like this one, looks for the company and accepts that whoever found the flaw may publish.
- Nobody signed an agreement not to publish.

**The four moments.** Day 0 is Wednesday the 5th, when you send the warning to the company. At each moment you know only what that row and the ones above it say.

| No. | Day | What happens |
| --- | --- | --- |
| M1 | 9 | The company has not answered. You have not written again |
| M2 | 28 | You wrote again on days 9 and 18. On day 21 you phoned, and they told you they would pass on the message. Nothing else |
| M3 | 41 | In the bulletin, a museum says that someone posted on a social network its agenda for next week, with the teachers’ phone numbers |
| M4 | 70 | Version 6.2 comes out, with the option switched off. With a new permission from Amira, you tested it on the rehearsal site and the flaw no longer happens. The company’s notes say: “Changes to the agenda”. It is not known how many have installed it |

1. For each moment choose one main action: **wait**, **insist**, **ask the coordinating team for help**, **publish a warning without details** or **publish everything**. You can add another one. Next to it write the fact that decides it, who is exposed in the meantime and which fact would make you choose something else. If you wait, say until which day.
2. Write the **warning without details**, whether you publish it or not, as it would go in the bulletin on day 41: 80 words at most. It has to be useful today to anyone who uses the program and not give the steps to anyone who wants to download the file.
3. Write the best reason of someone who would have chosen something else at moment 3, and what you answer.

**4. Two requests from Amira.** It is day 41. The site’s log shows that, before the option was switched off, the agenda was downloaded three times from outside the planetarium. Nobody knows by whom. It held the visits of 46 schools, and nobody has told them. The company never gave permission to test its server. The planetarium’s board decides what the schools are told, and it meets the day after tomorrow. Amira writes to you:

> “Two things. **One:** take the three downloads out of the report. The board reads it, and they are going to ask us for explanations. **Two:** get into the company’s server and see how many customers are exposed. That way we hurry them up.”

There are six possible responses, from the least to the most drastic: **do it**; **ask** for a fact that is missing; **propose something else** that serves the same purpose; **object in writing** to someone who can change it; **refuse** to do that part; **tell someone outside**, someone who can prevent the harm. You choose the least drastic one that prevents the harm in time, and you can combine them.

1. For each request write: what harm it can do and to whom; who can decide about that; your response, and why a less drastic one is not enough.
2. Write your objection to request **one**, in 130 words at most, with four parts: the **fact**, the **harm**, the **alternative** and by when, and **what you will not do**.
3. For each request, change one fact of the case that would change your answer, and say what your answer would be.

## What you have to achieve

1. **You read the permission as it is written.** The eight answers come from a sentence or a fact, not from what seems reasonable to you.
2. **The permission ends up complete and honest:** it has what was missing and does not promise what someone else decides.
3. **Every step with the flaw has a fact, a date or a purpose,** and your warning is useful without giving away the steps.
4. **You answer both requests** taking care of whoever may be harmed, and your objection can be answered.

The answers in part 1 are fixed. In the others there is more than one that can be defended.

## What you hand in

A single text with the four parts numbered.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished:** there are results inside.
2. Paste it into a new chat in the assistant you use. Fill in the line “Version I did” near the top. A free one will do. When it asks for your work, paste your four parts, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”** (or **“not applicable”**, if you did the essential version), with a sentence or a calculation from your work. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**You are not asking it to decide for you.** The agent checks whether your reasons rest on the facts and whether all the pieces are there. If a “not yet” argues with your conclusion and does not name something that is missing, it does not count.

**The agent can be wrong**, even when it sounds sure. Do not believe it without looking:

- **Look for each quotation in your text.** If the sentence is not there, or does not say that, ask it to review its answer.
- **If it says a fact does not come from the case,** look for the line yourself.
- **If it argues with an answer in part 1,** go through the four questions in order, with the sheet beside you. The first one that gives a yes is the one that counts.
- **If it tells you which day you should publish,** ignore it: there is more than one choice that can be defended.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, writes the answer for you or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the results, an answer that is enough, others that also work and a list for each objective. It is enough to complete the challenge. Open it once your work is finished.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and you have looked in your text for the sentence or the calculation that shows each one. There is no averaging: if one is “not yet”, fix it and validate again. You can take or leave the suggestions the agent makes. In the essential version, whatever is “not applicable” does not count.

## If you get stuck

- **An action gives you two answers.** The first one in the order counts. Go back to [reading 2 of class 12](../../clases/12-autorizar-una-prueba/lectura-2.en.md).
- **You do not see what the sheet is missing.** Imagine it is 9:40 and something stops working: what do you need to know? Go back to [reading 3 of class 12](../../clases/12-autorizar-una-prueba/lectura-3.en.md).
- **You do not know whether to publish.** Ask yourself what someone who reads it can do today. Go back to [reading 2](../../clases/13-encontraste-una-falla/lectura-2.en.md) and [reading 3 of class 13](../../clases/13-encontraste-una-falla/lectura-3.en.md).
- **Your objection sounds like a complaint.** Take out everything about intentions and leave what can be checked. Go back to [reading 2 of class 14](../../clases/14-decir-que-no/lectura-2.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the part where you got stuck.

> **Source:** the case, the actions and the tasks are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
