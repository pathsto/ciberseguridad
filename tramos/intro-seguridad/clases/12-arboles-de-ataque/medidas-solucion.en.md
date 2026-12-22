---
original: c5d6b14b938b
---
# Reference: what to cut first

**Fictional case: La Hornalla.**

## Each proposal in the tree

| Measure | Leaf it touches | Leaf afterwards | Branch afterwards |
|---|---|---|---|
| M1 | 1.1.2 | Cut: the password alone is no longer enough | 1 cut, with the leaves in this tree. See recovery, at the end |
| M2 | 1.1.1.1 | Cut: the leaked password no longer works | 1 not on record: 1.1.1.2, deception, remains |
| M3 | 2.2 | Cut, if it is checked that they are deleted | 2 cut |
| M4 | None of the ones that are complete | — | No changes on record. The programs still show the list to whoever logs in with an account. |
| M5 | 5.1 | Still not on record: the new password could be obtained too | 5 was already cut by 5.2 |
| M6 | 3.1, 3.2 and 6 | Depends on the answer | 3 and 6 may stop being an unknown, if the answer is checked |

M1 cuts one leaf of an AND. M2 cuts one leaf of an OR, and the other one is still there. That is why M1 leaves the branch in a better state.

## The two plans

| | Branch 1 | Branch 2 | Branches 3 and 6 | Root |
|---|---|---|---|---|
| Today | Possible, remote | Possible, nearby | Not on record | Possible, remote |
| **Plan A:** M1 (2 h) | Cut, with the leaves in this tree | Possible, nearby | Not on record | **Possible, nearby** |
| **Plan B:** M2 and M3 (45 min) | Not on record | Cut | Not on record | **Not on record** |

The strongest measure uses up all the time and leaves the cell phone path complete. With plan B, none of the paths on record is left complete, and 75 minutes are left over. The first rule in the third reading puts complete paths first: **this week it is plan B**.

## The plan for this week

**M2, M3 and M6: 75 minutes.** M2 first, because the password has already leaked and that path can be tried from anywhere. Then M3. M6 asks about what is not on record today. M1 waits until next week: it is the one that also cuts deception (phishing).

**How it is checked.** M2: the old password no longer opens management, and the manager confirms that she does not use the new one anywhere else. It is also worth closing the open sessions: changing the password does not always close them. M3: at closing time, you look at the cell phone together with the courier, on several days. It is the most fragile measure, because it depends on someone remembering every day.

**What state the root is in.** Not on record. That is not “safe”: the programmer's answer is missing and deception is still not cut.

**What would change the plan.** If M6 showed a copy that anyone can read, that would become the first thing.

## Other answers

- **Choosing only M1 this week** does not follow the rule. It has something in its favor: it cuts both the leaked password and the deception, and what is left complete can no longer be tried remotely. But it leaves the cell phone path complete, when 45 minutes were enough to cut both of the ones on record. The owner may accept that risk for a week. That is her decision, and your note has to tell her that the path is still complete.
- **M1 with M3** does follow the rule, but it adds up to 2 h 30 min and does not fit. If the owner adds half an hour, it is a good option: it cuts the cell phone path and the deception too.
- **Cutting leaf 2.1 instead of 2.2** also works for branch 2: the courier carries the cell phone with them, locked. It has to be checked just like M3.
- **Putting M6 first** also works, if M2 and M3 still get done this week. Asking does not cut the two paths already on record.
- **M4 does not fit this week**, and no record shows that it cuts a path. It may help if someone takes the disk or if the copies are there. That has to be asked before spending eight hours.
- **M5 does not change the root.** It may be a good habit, for another reason.

**M1 also leaves something open.** If the manager loses the key, how does she recover the account? When it is put in place, the tree gains another way in: recovery. Until it is known how that works, branch 1 is “not on record”. If you already put that, it is right. The root in plan A does not change: it is still possible, because of the cell phone.

> **Source:** link only: NIST, [SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), §3.2.5, on why a key that checks the site resists deception. The measures, the times and the case are our own.
