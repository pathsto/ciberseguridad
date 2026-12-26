---
original: 80d246c219f6
---
# Solution: someone else’s submission for this same phase

The wrong ones are **2**, **4** and **9**.

## The three wrong ones

**2. Nobody looked at the treasurer.** **Evidence:** none of the nine tasks uses that account (fact 3), and nobody signed in with it after denying what isn’t listed (fact 4). That change is exactly the one that may have shut the treasurer out. **Smallest test:** on the copy, sign in with the treasurer’s account and ask for the balance. **Correction:** “All of normal use passed after the changes; it remains to be seen whether the treasurer can open the balance”. **What it took to notice:** asking which accounts normal use uses, and not only whether it passed.

**4. There are five.** **Evidence:** row B failed with 409 because request 7 was already approved (fact 2). Nobody saw that a member could approve, so it didn’t fail for the expected reason, which is what fact 1 asks for. That it passes now doesn’t fix that. A, C, D, E and F are left: five defences, from four groups. **Smallest test:** on the initial version, create a new request and try to approve it with a member’s account. **Correction:** “There are five checked defences, from four groups; B still has to be seen failing because of the permission”. **What it took:** reading the failure message and not only the “Passes” column.

**9. One backup doesn’t speak for the ones to come.** **Evidence:** only one was restored, the 12 June one (fact 6). Row E shows that the backup program no longer loses the latest data, and that’s a good reason to expect the next ones to come out right. It isn’t having seen them: the disk may fill up, or nobody may run the program. **Smallest test:** restore and compare a July backup when it exists, and repeat it from time to time. **Correction:** “The 12 June backup came out complete; one needs restoring every month”. **What it took:** separating what was checked from what is expected.

## The right ones that look like them

- **1** comes from row A: the website answered 200 where it had to answer 403.
- **3** comes from row F and fact 5. Both things are true at once: it can be read and it doesn’t work.
- **5** comes from fact 5. It looks like 3, and it’s about the other key.
- **6** comes from fact 6. It’s about one backup and one moment, and promises nothing: that’s what 9 lacks.
- **7** comes from fact 3. It says the same as the reason 2 gives, without adding an account nobody used.
- **8** comes from row D: the tag arrived as a tag, which is the problem the defence closes. That’s what didn’t happen in B.
