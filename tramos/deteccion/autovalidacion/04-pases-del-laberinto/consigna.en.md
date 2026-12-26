---
original: 281d9ad3604b
---

# Challenge 4 · Investigate a case and leave it ready for someone else to continue

It covers classes 12 to 14 and can be solved with what you have seen up to class 14.

A park issued 48 free passes with the ticket office closed. You have the logs, half an hour of shift left and an easy suspicion that the times disprove. You investigate, build the timeline, decide whether to escalate and leave the case written for whoever comes in next. You validate your work with an agent or with the solution for comparing. You do not have to wait for anyone.

- **Help allowed: documentation.** The class readings are fine. The assistant comes in only to validate.
- **Where to do it.** On paper or in a text file. There is nothing to install.
- **How long it takes.** About three hours. It is an estimate: we have not measured it yet. The half hour belongs to the case, not to you: you can stop at the end of any part and there is no limit on attempts.
- **It blocks nothing.** You can go on to class 15 even if you have not finished it.

## The case

Fictional case. A park has a hedge maze. Hermelinda is the director and Abelardo is the manager. Abelardo, Brígida and Rufino sell tickets with a shared account, `boleteria` (ticket office), from a computer called `caja` (till). An AI agent, `guia` (guide), answers emails with its own account.

This alert went off:

> The account `boleteria` issued 48 passes free of charge on Thursday, October 14, 2027, with the ticket office closed.

**Today is Friday, October 15, it is 17:30** and you handle the alerts until 18:00. After you comes Nuria, who knows nothing about the case. All times are in UTC, and the park uses that same time.

**The file.** Download [`registros.en.txt`](registros.en.txt) (logs). It has everything there is: the clocks (R), what each source recorded (V, C, P and G), the authorizations (A), the signals (S), what is known about the place (N) and the criteria for escalating (K). Each line has an identifier, such as `C3`. That is what you are going to cite.

## What to do

**1. The explanations.** Five compete:

- **E1.** The 48 passes were authorized.
- **E2.** `guia` issued them.
- **E3.** Someone operated `caja` remotely with the `boleteria` password.
- **E4.** The rule was wrong: that night 48 free passes were not issued with the ticket office closed.
- **E5.** Someone who was at the ticket office issued them, with the `boleteria` account.

Do this:

- For each one, say whether it is **ruled out** or **stands**. To rule one out, cite a line that contradicts it, or a complete source where it would have to appear and does not.
- Choose **one outcome**: real problem, allowed activity, wrong rule or cannot be determined. With its evidence.
- Write **which fact would make you change the outcome**.
- The explanation that stands still leaves room for very different stories. Tell **two** that the logs do not separate, and which fact would separate them.

**2. The timeline.** With these nine lines: **G3, P5, C3, C4, V2, V4, V5, P6 and C5**.

- A table with the time shown, the corrected time and the margin of each one, in order.
- **The pairs that cannot be put in order.** They are the ones from different clocks whose distance is less than or equal to the sum of their margins. Also say which order can be assured even though the times are very close, and why.
- Whoever looked at the logs in the morning left these two sentences. For each one, write **what the corrected times show** and **what they do not prove**:
  - “Brígida was still inside when someone signed in to `caja` that night.”
  - “Rufino closed the session on `caja` and then left.”

**3. Escalating.**

- Do you escalate? Which criteria are met and who has to be called?
- Write what you would say on the phone, in four parts: what can be seen, what you did, what you do not know and what you need, with its deadline.
- Say whether you stop anything before calling, and why. If you do, what it costs and how it is undone.

**4. The note for Nuria.** Suppose that at 17:45 you called, someone answered and nothing has been decided yet. You also saved a copy of the logs. Write the note, with seven parts:

1. what is known, with its lines;
2. what is not known;
3. what was done;
4. what must not be touched or done;
5. the next step;
6. who is responsible for that step;
7. when it is reviewed.

Nuria is going to read your note and `registros.en.txt`, nothing else. There is something that gets lost if nobody does it in time: look for it, because it decides the last three parts. **The note does not accuse anyone.**

**A test, before you validate.** Close everything except the note and answer with it: what happened?, what was ruled out?, what do I do first?, until what time is that any use?, what can I not decide? Whatever you cannot find is missing.

## What you have to achieve

1. **Each explanation you rule out falls because of a line or a complete source,** and the outcome holds up (part 1).
2. **The times are corrected properly** and you do not claim an order the clocks do not allow (part 2).
3. **You escalate according to the criteria,** to the right person and with what that person needs to decide (part 3).
4. **Nuria can carry on without asking you anything,** and gets there before something is lost (part 4).

## What you hand in

A single text with the four parts.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished:** the results are inside.
2. Paste it into the assistant you use. A free one will do. When it asks for your work, paste your four parts, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”**, with a specific fact. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**The agent can be wrong**, even when it sounds sure: it can subtract a time wrongly, ask you for a culprit or approve too much. Do not believe it without looking:

- **If it disputes a time,** do the sum again: the time shown minus what the clock reads ahead by.
- **If it disputes a pair,** subtract the two corrected times and compare with the sum of the margins.
- **If it says you ruled something out wrongly,** ask for the line.
- **If it says something is missing from your note,** ask for the question Nuria could not answer.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up requirements, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the five explanations, the timeline, the call and one possible note. It is enough to complete the challenge. Open it once your work is finished.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and you have checked one specific fact of each. There is no averaging: if one is “not yet”, fix it and validate again.

## If you get stuck

- **All the explanations seem possible to you.** Do not look for what supports them, look for what contradicts them. Go back to [reading 1 of class 12](../../clases/12-investigar-una-alerta/lectura-1.en.md).
- **A line says it was already authorized.** Look at who wrote it and where authorizations are written down. Go back to [reading 3 of class 12](../../clases/12-investigar-una-alerta/lectura-3.en.md).
- **A corrected time looks odd.** Check the sign: if the clock is fast, the thing happened before what it shows. Go back to [reading 1 of class 13](../../clases/13-linea-de-tiempo/lectura-1.en.md).
- **You do not know whether a pair is in doubt.** Go back to [reading 2 of class 13](../../clases/13-linea-de-tiempo/lectura-2.en.md).
- **Two criteria tell you to call different people.** Read all the criteria, down to K6. Go back to [reading 2 of class 14](../../clases/14-traspasar-y-escalar/lectura-2.en.md).
- **You do not know which review time to set.** Look for what gets deleted and when. Go back to [reading 3 of class 14](../../clases/14-traspasar-y-escalar/lectura-3.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the first part.

> **Source:** the case, the logs and the criteria are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
