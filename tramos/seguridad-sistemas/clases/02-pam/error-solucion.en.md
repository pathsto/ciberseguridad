---
original: 0bbae2f2e3d7
---
# Solution: the guide for the furnace service

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. Line 1 looks; the one that takes notes is line 3.** `deny=3` says how many failures lock the account, and without line 3 none are noted. The wrong password is still rejected, by line 4, and that makes everything look fine. **Smallest test:** without that line, three wrong passwords and then `sudo faillock --user ensayo`: the list comes out empty. `bash check.sh` flags the cases with three failures. **What it took:** asking who writes the data that another line reads.

**5. Locking the password doesn’t close the account.** The `!` makes no password match, and the `account` rule looks at the date, which is unchanged. **Smallest test:** `sudo usermod --lock ensayo` and then `sudo pamtester practica-pam ensayo acct_mgmt`, which asks only the second question: it answers `account management done.` Whoever identifies themselves some other way, for example with an SSH key, can get in. The `usermod(8)` page warns about it: closing the account also takes a date. **What it took:** separating the two questions.

**8. A wrong fourth attempt is always rejected.** With or without a lock, the password is wrong. The test doesn’t tell the two cases apart. **Smallest test:** do the same with `servicios/1-basico`, which locks nothing: the fourth is rejected too. To test the lock, the fourth attempt uses the **right** password. **What it took:** choosing a test that comes out differently if the lock isn’t there.

## The correct ones that look like them

- **1** is correct: it’s the expired account case from part 3 of the practice. Line 6 is the one that looks at the date.
- **2** is correct: line 2 fails and is passed over, and line 3 rejects and stops. What breaks with that order is something else: the right password for a locked account. That’s why that error is easy to miss.
- **4** is correct: `requisite` stops at line 1, and it’s line 2 that asks for the password.
- **6** is correct: each hash has its own salt. You saw it when you set the same password twice.
- **7** is correct: line 5 does it, after `auth` went well.
- **9** is correct: knowing the name and failing three times is enough. Statements 8 and 9 are both about failing several times; one is a test that proves nothing and the other, a real cost.

The wrong ones aren’t the longest on the list, or the shortest.
