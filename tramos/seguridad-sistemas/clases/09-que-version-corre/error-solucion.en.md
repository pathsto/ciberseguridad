---
original: 0646d922f417
---
# Solution: the guide for the next update

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. The original project’s number doesn’t decide.** Debian usually puts the fix into the version it already had. **Evidence and smallest test:** the page for CVE-2025-32463 in the tracker. The description says “before 1.9.17p1”, and the table of fixes says `1.9.16p2-3`: a 1.9.16 that already has it. The same may be true of the guide’s 1.9, or the fix may really be missing: you don’t know until you look at the right row. **What was needed:** comparing the source package’s version, in full, with that row.

**6. `apt` changes the files, and a process that was already running can carry on with the old ones.** Some packages restart their service when they’re updated. The guide takes it for granted for all of them. **Evidence and smallest test:** outputs E in the practice, where `apt` ends fine and `/proc/PID/exe` is left with `(deleted)`. On the server: `sudo ls -l /proc/PID/exe` and `sudo grep '(deleted)' /proc/PID/maps` for each service. **What was needed:** separating “it’s installed” from “it’s running”.

**8. `(deleted)` is about replaced files, not about fixes.** A server that hasn’t been updated for a year shows none. **Evidence and smallest test:** in part 5, when you start the first `balanza`, `exe` doesn’t say `(deleted)`, and it’s the old version: the new one didn’t exist yet. **What was needed:** answering the second question separately, with the tracker.

## The correct ones that look like them

- **1** is correct: you showed it with `alterado`. What protects you is the signature, not the mirror.
- **2** is correct: the signature says who published the list. A flaw that was already there travels with it.
- **4** is correct: `dpkg --compare-versions` compares 9 and 10 as numbers. It looks like 3 because it’s about comparing; the difference is that here two Debian numbers are compared.
- **5** is correct: the tracker doesn’t know your server.
- **7** is correct and is the other side of 6: one started before the update and the other, after it. Each kept the file it opened.
- **9** is correct: when it starts, the process opens today’s files. The kernel is another matter: for that one you do reboot the machine.

Shortcuts don’t work here: the wrong ones aren’t the longest, and there are categorical sentences on both sides.
