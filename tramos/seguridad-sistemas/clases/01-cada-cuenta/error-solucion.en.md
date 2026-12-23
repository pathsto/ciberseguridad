---
original: c06781f68614
---
# Solution: the guide for removing people

The wrong ones are **3**, **4** and **7**.

## The three wrong ones

**3. Expiry is looked at on the way in.** Whoever is already in stays in. **Evidence and smallest test:** open a session, expire the account from another terminal and type `id -un` in the first one: it answers. That's what happened in part 3 of the practice. **What was needed:** besides expiring, ending the processes with `sudo pkill -KILL -u name`.

**4. That date is the first closed day, not the last open one.** With Friday the 12th, the person can't get in on Friday. **Evidence:** `chage(1)` defines it as the date on which the account can no longer be used. **Smallest test:** give the test account today's date and try to get in: it doesn't let you. With tomorrow's, it does. Do it before 9 p.m. if you're in Argentina: the date is counted in UTC. **What was needed:** putting Saturday the 13th.

**7. The number can be used again.** Files store the UID. If the new account gets the one that was freed, it's the owner. **Evidence and smallest test:** part 4 of the practice: after deleting `prueba` and creating `teo`, `ls -l` shows `teo` as the owner of `notas.txt`. **What was needed:** deciding what happens to each file before deleting.

## The correct ones that look like them

- **1 and 2** are correct and say the same thing from both sides: the letter is about the password, not the account. The nursery has one case of each.
- **5** is correct: the shell is what opens after getting in. In this class's test, the SSH connection was accepted all the same with `nologin`.
- **6** is correct. It looks like 7, but it's about the name and not the number: the name disappears, the number stays in the file.
- **8** is correct: `turnos` and `etiquetas` have a UID below 1000.
- **9** is correct: `passwd -u` fixes the password, and with the account expired that isn't enough. It's the fourth row of the table in part 3.

Shortcuts don't work here: the pair of 1 and 2 is correct in full, and the wrong ones are neither the longest nor the ones that name the most commands.
