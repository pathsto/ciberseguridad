---
original: fb83bde5a5bb
---
# Solution: Omar's closing report

The wrong ones are **2**, **5** and **7**.

## The three wrong ones

**2. It isn't known how they got in.** **Evidence:** `auth.log` was created on the 11th at 09:25:02Z, and the first trace is from 02:16:04Z. That night's record isn't there. **Minimal test:** look in `auth.log` for a login before 02:16:04Z; there is none, because the file starts later. Three possible routes remain: that key, the password of `mostrador` and the one of `soporte`. All three lead to root. **What was needed:** telling a candidate from a fact. All three are closed, and you write that it isn't known.

**5. All that is known is between which backups it changed.** **Evidence:** `copia-10` has 6000 and `copia-11` has 600. They are from 06:00Z on the 10th and on the 11th: the change is within those 24 hours. 02:30:37Z is the time of a process, and nothing links it to the database. **Minimal test:** look in the log of operations for one that changes that fee; there is none. **What was needed:** not joining two pieces of information because they fall on the same night.

**7. At 13:06 it wasn't known yet.** **Evidence:** entry 9 says it was confirmed on the 12th at 12:20Z, with step 11 of the log. The email went out on the 10th, and **the radio found out two days later**. **Minimal test:** compare the time of step 11 with `hora_anotado` in entry 9. **What was needed:** judging the decision with what there was at that time. Medium was right, and 9 corrects it without erasing it.

## The ones that hold and look like them

- **1** is correct: it uses the metadata date, which `touch` doesn't set back. It says when it last changed, and not who did it.
- **3** is correct: it quotes the log on one side and the message on the other. That they contradict each other is a fact.
- **4** is correct: `ok` isn't what chooses it, because both give it. The data chooses it.
- **6** is correct. It looks like 5, but it stays with what was seen.
- **8** is correct, and it says where it comes from. It speaks of those nine credentials, not of the whole machine.
- **9** is correct: the file starts later. It is the same gap as in 2, read properly.
