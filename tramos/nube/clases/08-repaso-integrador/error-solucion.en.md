---
original: 5a4ce73f9bb7
---
# Solution: the shelter's report

The wrong ones are **2**, **5** and **7**.

## The three wrong ones

**2. The request expired.** S-13 is approved and says exactly that, but it runs until 31 May. The check is from 3 June: today it authorises nothing. **Written properly:** “S-13 expired on 31 May: the permission goes back and what is expected isn't touched”. **What was needed:** the second question, whether it is still valid. **Minimal proof:** the S-13 line.

**5. The log wasn't looked at.** It is true that there is no difference about the log. There is none because the file was missing. **Written properly:** “It couldn't be checked whether the log is on: `registro.json` is missing. It has to be obtained and the check run again”. **What was needed:** reading the third outcome, and not only the different ones. **Minimal proof:** the “I COULD NOT CHECK THIS” line.

**7. Nobody looked at which account it runs with.** The container has two rows, `Memory` and `Binds`. If it ran as root, the command would give the same. **Written properly:** “The check doesn't look at which account the container runs with. A row for `User` is missing”. It may not run as root: this isn't enough to know. **What was needed:** asking which row looks after it. **Minimal proof:** the “Container” line in the list of rows.

## The ones that hold up

- **1:** the line about the minutes and S-12. It is approved, has no end date, says the same as what was observed and there is no other decision about that length.
- **3:** S-14 says “Under review”. Its already being in place doesn't approve it.
- **4:** the output shows how things are today. Who changed it is looked up in the log, and that file is missing.
- **6:** that file has a row in Storage and appears neither among the different ones nor among those that couldn't be checked: it came out the same. It is about the time of the check, and not before.
- **8:** the shorter credential and the memory cap don't let anyone read anything. The adoptions row does.

The difference between 6 and 7 is the one that matters most. Both say something is fine because the command didn't flag it. 6 has a row that looks at it; 7 doesn't.
