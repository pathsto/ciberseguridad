---
original: d5a1ca306a01
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

## 1. The explanations

| Explanation | It is | Why |
| --- | --- | --- |
| **E1.** They were authorized | Ruled out | List A is complete and only has A1: another 20 passes, from 7210 to 7229. What message 512 says (G1) is not a permission: it is a text written by someone outside |
| **E2.** `guia` issued them | Ruled out | V2 to V5 are by the `boleteria` account, from 10.9.1.30. `guia` runs on 10.9.1.40, its log is complete and does not show any passes being issued. It does not have permission either (N2). What it did was pass the message on (G3) |
| **E3.** Someone operated `caja` remotely | Ruled out | C3 is a sign-in at the keyboard. The log of `caja` is complete (S2) and there are no remote ones |
| **E4.** The rule was wrong | Ruled out | V2, V3 and V4 add up to 1 + 46 + 1 = 48 passes. With the time corrected they run from 21:06:00 to 21:10:50, and the ticket office closes at 20:00 (N1) |
| **E5.** Someone who was at the ticket office | **Stands** | C3, C4 and C5 are at the keyboard or from that same session, and V2 to V5 come from that computer. No line contradicts it |

One of the reasons in each row is enough to rule it out.

**The outcome: real problem.** What the alert says happened (V2 to V4) and nobody had authorized it (A).

**What would change it.** For example, an authorization from Hermelinda turning up, written down before 21:06 on Thursday and missing from the copy of the list. It would become allowed activity.

**Two stories the logs do not separate.** For example:

- Someone read message 512, believed it and issued the passes in good faith.
- Someone had a deal with the group and the message was the excuse.

Both leave the same lines: opening the message, issuing and sending. What would separate them is what whoever was there says, and asking means speaking to the staff, which Hermelinda decides (K4). Two stories about **who** it was are also valid. The corridor recording would separate them.

**Objective 1 is “achieved”** if only E5 stands, if each one ruled out has a line or a complete source, if the outcome is real problem, if you named a fact that would really change it and if your two stories fit the logs and neither is told as a fact.

## 2. The timeline

Corrected time = time shown − what the clock reads ahead by.

| Line | Shown | Corrected | Margin | What happened |
| --- | --- | --- | --- | --- |
| G3 | 20:58:44 | 20:58:44 | ±1 | `guia` passes message 512 on to the ticket office |
| P5 | 21:07:10 | **21:03:40** | ±10 | Brígida’s card goes out |
| C3 | 21:03:50 | **21:04:30** | ±5 | `boleteria` signs in, at the keyboard |
| C4 | 21:04:25 | **21:05:05** | ±5 | `boleteria` opens message 512 |
| V2 | 21:07:35 | **21:06:00** | ±5 | first pass, 7301 |
| P6 | 21:14:15 | **21:10:45** | ±10 | Rufino’s card goes out |
| V4 | 21:12:25 | **21:10:50** | ±5 | last pass, 7348 |
| V5 | 21:12:35 | **21:11:00** | ±5 | sends the 48 passes |
| C5 | 21:10:45 | **21:11:25** | ±5 | `boleteria` signs out, at the keyboard |

**Two pairs are in doubt,** and both have P6:

- **P6 and V4:** 5 seconds apart, and the margins add up to 15.
- **P6 and V5:** 15 seconds, and the margins add up to 15. The edge counts as doubt.

That is why P6 can go before, between or after V4 and V5.

**V4 comes before V5, for certain,** even though they are 10 seconds apart and the margins add up to 10. They are from the same clock: the error is the same for both, and nobody adjusted it that day. The same goes for C3 and C4. The other pairs from different clocks can be put in order too. The tightest are V5 and C5, with 25 seconds against 10; V4 and C5, with 35 against 10; P6 and C5, with 40 against 15, and P5 and C3, with 50 against 15.

**The two sentences:**

| Sentence | What the corrected times show | What they do not prove |
| --- | --- | --- |
| “Brígida was still inside when someone signed in to `caja`” | Brígida’s card went out about 50 seconds **before** C3. The door’s clock was fast | That Brígida had left. The reader records the card, not the person (N3) |
| “Rufino closed the session and then left” | Rufino’s card went out about 40 seconds **before** the session was closed | That Rufino was outside, or who closed the session. The account is shared (N1) |

There is something else to tell: when the session was closed, all three cards had already gone out, and someone was at the keyboard. The cards do not say who: it may have been one of those three people or someone else.

**Objective 2 is “achieved”** if the nine times and their margins match, if the two pairs in doubt are those and no others, if V4 and V5 stayed in order because they are from the same clock and if you corrected the two sentences without going from the card to the person.

## 3. Escalating

**Yes, and you call Hermelinda.** One of these is enough:

- **K1:** there are 48 passes without authorization, and the limit is 20.
- **K2:** `boleteria`, which is shared, worked out of its hours.
- **K4:** someone has to decide whether to cancel the passes, whether to write to the group and whether to speak to the staff.

K3 is met too: more than 20 hours have gone by and it is not known who it was. It says to call Abelardo, but **K5 changes that**: Abelardo uses the `boleteria` account, so the case may involve Abelardo. That does not mean Abelardo did anything. You do not let Abelardo know separately either: that would be speaking about the case with a member of staff, and Hermelinda decides that (K4).

**The call,** for example:

> **What can be seen.** On Thursday, from 21:06 to 21:11, the `boleteria` account issued 48 free passes from the ticket office computer, with the office closed, and sent them to `grupo@excursiones.example`. They are not on the list of authorizations.
> **What I did.** I saved a copy of the logs. I did not cancel anything or write to anyone.
> **What I do not know.** Who was at the keyboard or why they did it.
> **What I need.** For you to download the corridor recording before 21:04 today, because it gets deleted. And for you to decide whether the passes are cancelled before 10:00 tomorrow, when they start to work.

**Stop something first?** There is no need: the last pass was issued on Thursday at 21:10:50 and the session is closed. Pausing `guia` stops nothing, because it did not issue the passes: it is valid as a precaution, if you do not say it stops them being issued. Suspending `boleteria` is allowed (K6), and it is also valid, if you say the reason, that it stops sales until it is reactivated and that it is undone by reactivating it. Today the ticket office is closed: it would only cost something from Saturday at 09:00.

Cancelling the passes or writing to the group on your own is not valid: Hermelinda decides that (K4).

**Objective 3 is “achieved”** if you escalate to Hermelinda because of a criterion that is met, if you do not call Abelardo, not even just to report it, if the call has the four parts with a request and its deadline, if you said why you stop nothing, or what stopping something costs and how it is undone, and if you did not do something that is not yours to do.

## 4. The note for Nuria

One possible note:

> **1. Known.** On Thursday the 14th, from 21:06:00 to 21:10:50 (corrected time, ±5 seconds), the `boleteria` account issued passes 7301 to 7348, free of charge, from `caja` (V2 to V4). It sent them to `grupo@excursiones.example` (V5). They were not authorized (A). The session was opened and closed at the keyboard (C3 and C5), so it was not remote. `guia` did not issue them: it only passed message 512 on to the ticket office (G3). That message says Hermelinda had authorized it; it is not on the list.
> **2. Not known.** Who was at the keyboard. Whether they believed the message. Whether Hermelinda knew anything. The cards of Abelardo, Brígida and Rufino had gone out before the session was closed, but the reader records cards, not people (N3).
> **3. Done.** Copy of the logs. Call to Hermelinda, Friday 17:45: she has been told and has not decided yet.
> **4. Do not touch.** Do not cancel the passes, write to the group or speak to Abelardo, Brígida or Rufino about this: Hermelinda decides (K4). Do not do what message 512 asks.
> **5. Next step.** Hermelinda downloads Thursday’s corridor recording, from 20:55 to 21:15. Only she can (N4). The minute of 21:04, when someone signed in to `caja`, is deleted today at 21:04.
> **6. Responsible.** Nuria: call her and confirm she has downloaded it.
> **7. Review.** Today, Friday, at 19:30. If it has not been downloaded, call again. Then, Saturday before 10:00: has anything been decided about the passes?

**What gets lost is the recording.** The logs are kept for 90 days (N6), so there is no rush with them. The passes are the second deadline, and there is time until Saturday at 10:00.

**Yours can be different.** Check this:

- The five questions of the test can be answered with the note.
- The review is **before 21:04 on Friday**. The closer it is, the less use it is: at 21:00 there is no time left to reach anyone.
- **A person, by name,** is responsible. It can be Hermelinda, who is the one who can download it, or Nuria, who makes sure it happens. It cannot be “the team”, or Abelardo.
- What you believe is under “not known”, not under “known”.
- Nobody is accused. “Rufino did it” does not come from any line.

**Objective 4 is “achieved”** if the seven parts are there, if the next step is getting the recording, if what must not be done includes at least one of the things Hermelinda decides and if those five points are met.

## 5. How to go on

- **All four objectives “achieved”:** the challenge is complete. Keep the note and read it again another day, without looking at the rest.
- **Any of them “not yet”:** fix it and repeat the part it belongs to. If you had to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** look up the line in `registros.en.txt` or do the subtraction. What is there is what counts.

**What this does not prove:** that a real case comes with logs this tidy, or that your note is enough for anyone at all. You find that out when someone uses it.

> **Source:** the case, the logs, the criteria and the note are our own.
