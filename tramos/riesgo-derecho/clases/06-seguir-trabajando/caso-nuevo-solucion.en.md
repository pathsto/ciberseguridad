---
original: 600511e05cf2
---
# Solution: the calm bookshop

**What the owner is right about.** The time fits: network, shop system, labels and entering are 1 + 2 + 1 + 1 = **5 hours**, if the accounts are left for last. The times are measured and the plan can be read.

**What not.** The hourly backup was on the disk that broke (lines 5 and 8). The last backup **that works** is the one from Sunday at 22:00. Until Wednesday at 10:00, 24 + 24 + 12 = **60 hours** went by, and the limit is 2. Those orders are not anywhere else (line 6).

**What to change first.** Keep a backup somewhere else at least every 2 hours. The second person does not bring any order back, and the time limit is already met.

**How to check it.** Restore the new backup in a separate place, look at the time of the last order that appears and compare it with the time of the test. Seeing that the file exists is not enough.

A possible answer:

> “You are right about the time: it is 5 hours and we can stand 6. But the hourly backup was on the same disk that broke. The one that works is from Sunday at 22:00, so we lost 60 hours of orders, and the limit was 2. Hiring someone does not change that. I would start by sending a backup every 2 hours to the other building, or to another company, and by restoring it once to see what time it reaches. Today we also have to post on the page that anyone who has ordered since Sunday night should write to us.”

**If your answer started with the second person**, you followed the owner’s question. The plan had everything you can see right: paper, clock and frequent backups. What decided it was **where** the backup was. If you proposed a new disk in the same machine, go back to line 8: some failures take both.
