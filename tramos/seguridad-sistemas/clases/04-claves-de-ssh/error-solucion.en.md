---
original: c905ffe2abb3
---
# Solution: the guide for the sign on the other bank

The wrong ones are **2**, **5** and **7**.

## The three wrong ones

**2. A single command doesn't need a terminal.** The first half is true: `restrict` denies the terminal. The second doesn't follow from the first. **Evidence and smallest test:** in part 3, with row C, `ssh … esclusa 'echo hola'` answers `hola`. **What was needed:** `command`, which is the option that decides what gets run.

**5. Expiry is checked on getting in.** The `sshd(8)` page says that after that date the key isn't accepted. It says nothing about open sessions. **Evidence and smallest test:** get in with a key without `command` that expires within a few seconds, for example with an `expiry-time` down to the second, and wait. The session keeps answering, and a new entry is rejected. We tested it in the lab. It's the same as what happened in part 5 when you deleted the tablet's line. **What was needed:** finding the session and closing it.

**7. `sshd -T` reads the files.** It shows what would apply if the server read them now. The running one uses what it read when it started or at the last reload. **Evidence and smallest test:** change `PasswordAuthentication` in the file that wins and run `sshd -T` without reloading: it already shows the new value, and a client still gets the previous treatment. **What was needed:** reloading and testing with a client. `sshd -T` is for finding out which file wins.

## The correct ones that look like them

- **1** is correct: the comment is for people. In part 5, two different keys had the same one.
- **3** is correct: it's row B. Forwarding runs no command, and `command` doesn't stop it.
- **4** is correct: a date without a time means 00:00 on that day. By noon it has passed.
- **6** is correct: `authorized_keys` is read at every entry. What you reload for are changes to `sshd_config`.
- **8** is correct: with the same comment, only the fingerprint tells them apart.
- **9** is correct: it can ask for it through `KbdInteractiveAuthentication`. The test in reading 3 shows it.

Shortcuts don't work here: the wrong ones aren't the longest, and 1 and 8, both about how to recognise a key, are correct.
