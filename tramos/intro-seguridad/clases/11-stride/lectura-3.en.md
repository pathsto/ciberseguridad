---
original: 7b6f2eaf92ad
---
# A row that can be reviewed

## The La Cuerda school (9 min)

A list of threats is useful if another person can read a row, look for the record and say “yes” or “this is missing”. Each row carries five items:

| Place | Category | What could happen | Is a control on record? | What is left to ask |
|---|---|---|---|---|
| Code from the diagram | Just one | One event, with “could” or in the present tense: who does what | Yes, Partly or Not on record, with its code | One concrete question |

A **control** is something that stops the threat or lets you notice it. The fourth column is about the control, not about whether the threat happened:

- **Yes.** A record says there is a control for that event, in that place. Note whether someone stated it or it was tested: they do not weigh the same.
- **Partly.** The record covers a piece of it. Write which piece is left out.
- **Not on record.** No record talks about it. It does not mean the control is missing: it means you do not know.

Three sentences that spoil a row:

- **“They hacked our list.”** It treats as done something that only could happen, and does not say what.
- **“It never happened.”** Nobody having seen it does not show a control. The row stays.
- **“Use a longer password.”** That is a measure. First you write what could happen.

A row with “Yes” is not deleted either. If the system changes tomorrow, someone has to know what to check again.

**Fictional case.** La Cuerda is a guitar school. This is what is on record:

- **A.** The student requests a lesson through the page, with name and email. They have no account.
- **B.** The program saves the requests in the schedule.
- **C.** Each teacher logs in with their own account and sees only their own students. The secretary tested it yesterday with two accounts.
- **D.** Every night the schedule is copied to a disk. Nobody has tried to recover it from there.

And these are the rows a volunteer wrote:

| No. | Place | Category | What could happen | Is a control on record? |
|---|---|---|---|---|
| 1 | Schedule | Information disclosure | A teacher sees another teacher's students | Not on record |
| 2 | Schedule | Denial of service | The schedule is lost and cannot be used | Yes: there is a copy (D) |
| 3 | Page | Tampering | They hacked the page | Not on record |
| 4 | Student | Spoofing | Someone requests a lesson with another person's name and email | Not on record |

Review them without help. There are rows to correct and also rows to leave. For each one, write your decision and which record you rely on. Keep your sheet: the check comes back to this case.

## To take away

- A threat is something that could happen. Write one event per row and classify that event.
- The category comes from what is lost, not from how serious it sounds.
- The diagram says where to ask; the six categories, what to ask.
- “Not on record” is an open question. It proves neither that it is wrong nor that it is right.

> **Sources:** adapted from [Threat Modeling Process](https://community.owasp.org/Threat_Modeling_Process), sections “Threat Analysis” and “Determine Countermeasures and Mitigation”, by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), on telling the threat apart from the control that stops it. Changes: translation, summary, and the three answers, the row format and the case, which are our own.
