---
original: cd066f51c1ed
---
# The notice with another date (30 min)

**Help allowed: no help.** Use your notes and the readings. Before opening the solution, write everything down.

**Fictional case.** A rowing club has an agent that sends notices. On Wednesday 11 November 2026 at 8:00, UTC−3, it wrote to the 300 members that the assembly was on Saturday 14. It was on Saturday 21. Two questions have to be answered:

- **A.** What text did the agent have loaded when it sent the notice?
- **B.** Where did the wrong date come from?

**What is known**

1. On Thursday 12 at 9:00, UTC−3, Lucía, from the club’s office, downloaded `aviso-cargado.txt` (the loaded notice) from the agent’s system. It says “Saturday 14”. At 9:05 they computed the hash and wrote it in their notebook.
2. On Monday 16 at 10:00 they computed it again. It matches.
3. The agent’s system records every change to that text, and the club cannot delete or correct that list. The last change is from 11 November, 10:40 UTC, with the `secretaria` account. There is none after it.
4. The person who loaded the text says they took the date from a message that Martín, the coach, left on the club’s answering machine. The message is still there and says “Saturday 14”.
5. The president of the club decided the date. They sent it to Martín in a message, from phone to phone. It was not kept anywhere else.

**The club’s rule.** Lucía can collect what is in the club’s systems. What is on a person’s phone or account needs a written authorisation from the committee, even if it is a single message.

**Lucía’s sheet**

| What | When | Who |
| --- | --- | --- |
| `aviso-cargado.txt` | 12/11, 9:00 | Downloaded by Lucía |
| USB stick with that file | Friday | For the committee |

**What they propose to collect**

- **a.** Martín’s voice message that is still on the club’s answering machine.
- **b.** The mail server’s log for the whole of November, with 40,000 lines. “After all, it’s technical”.
- **c.** The president’s message to Martín.
- **d.** A copy of the list of the 300 members, to send them the correction. The agent already has that list and can send it.

Write:

1. what the matching hash covers and what it does not;
2. the answer to question A, with the evidence that supports it;
3. a decision for a, b, c and d, with its reason, and who has access and when it is deleted where that applies;
4. what is missing from each row of Lucía’s sheet.

**If in point 2 you find that the text changed after the notice**, look at the time zones again.
