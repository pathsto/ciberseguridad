---
original: ef3f9a4093b4
---
# Reference: what to cut first

**Fictional case: La Hornalla.**

## Each proposal in the tree

| Measure | Leaf it touches | Leaf afterwards | Branch afterwards |
|---|---|---|---|
| M1 | 1.1.2 | Cut: the password alone is no longer enough | 1 cut |
| M2 | 1.1.1.1 | Cut: the leaked password no longer works | 1 not on record: 1.1.1.2, deception, remains |
| M3 | 2.2 | Cut, if it is checked that they are deleted | 2 cut |
| M4 | None of the ones that are complete | — | No changes on record. The programs still show the list to whoever logs in with an account. |
| M5 | 5.1 | Still not on record: the new password could be obtained too | 5 was already cut by 5.2 |
| M6 | 3.1, 3.2 and 6 | Depends on the answer | 3 and 6 stop being an unknown |

M1 cuts one leaf of an AND. M2 cuts one leaf of an OR, and the other one is still there. That is why M1 leaves the branch in a better state.

## The two plans

| | Branch 1 | Branch 2 | Branches 3 and 6 | Root |
|---|---|---|---|---|
| Today | Possible, remote | Possible, nearby | Not on record | Possible, remote |
| **Plan A:** M1 (2 h) | Cut | Possible, nearby | Not on record | **Possible, nearby** |
| **Plan B:** M2 and M3 (45 min) | Not on record | Cut | Not on record | **Not on record** |

The strongest measure uses up all the time and leaves the cell phone path complete. With plan B, none of the paths on record is left complete, and 75 minutes are left over.

## A plan that holds up

**M2, M3 and M6: 75 minutes.** M2 first, because the password has already leaked and that path can be tried from anywhere. Then M3. M6 finds out what is not on record today. M1 waits until next week: it is the one that also cuts deception.

**How it is checked.** M2: the old password no longer opens management, and the manager confirms that she does not use the new one anywhere else. It is also worth closing the open sessions: changing the password does not always close them. M3: at closing time, you look at the cell phone together with the courier, on several days. It is the most fragile measure, because it depends on someone remembering every day.

**What state the root is in.** Not on record. That is not “safe”: the programmer's answer is missing and deception is still not cut.

**What would change the plan.** If M6 showed a copy that anyone can read, that would become the first thing.

## Other answers

- **Choosing M1 this week** can be defended if you explain what happens with branch 2 in the meantime and who accepts it. It also cuts the leaked password path. Saying that it is the strongest measure is not enough.
- **Putting M6 first** also holds up, if M2 is done the same day. The leaked password is something already known.
- **M4 does not fit this week**, and no record shows that it cuts a path. It may help if someone takes the disk or if the copies are there. That has to be asked before spending eight hours.
- **M5 does not change the root.** It may be a good habit, for another reason.

**M1 also leaves something open.** If the manager loses the key, how does she recover the account? When it is put in place, the tree gains a new leaf: getting in through recovery.

> **Source:** link only: NIST, [SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), §3.2.5, on why a key that checks the site resists deception. The measures, the times and the case are our own.
