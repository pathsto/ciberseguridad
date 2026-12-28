---
original: 623366f7cb0b
---
# Consistent isn't the same as true (8 min)

A story fits the four dates. One question is missing: can the dates be believed?

## Three ways for them to lie

**1. The clock was wrong.** The dates come from the machine's clock. If it was two hours ahead, everything written that day is two hours ahead, and **it all matches**. Looking at that disk alone, you can't tell.

**2. Someone set them.** The `touch` command changes the content date, the access date or both. You don't need to be root: being the owner of the file is enough. Doing it leaves a trace, because the metadata changes at that moment.

**3. Someone wrote straight onto the disk.** Whoever controls the whole machine can also change the metadata and birth dates, without going through the system. It is more work and needs more permissions, and it exists: there are repair tools that do it.

The NIST guide names the clock and altered dates among the reasons for distrust. It is from 2006, and on that it still holds.

## So what are they good for?

For ruling out, for knowing where to go on and for comparing them with something from outside. A date gains strength when it matches a source **that didn't come from the same machine**: another computer's log, an email that had already been sent, a copy kept somewhere else.

Two dates of the same file matching isn't that. The same clock set them.

## How it is written

You note what the disk **shows** and, separately, what you think of it.

| Says too much | Can be defended |
| --- | --- |
| It was created on the 14th at 16:05 | The disk shows the 14th at 16:05:30Z as its birth |
| It was brought from another disk | It may have been brought with `mv` from another disk. It also fits that someone set the dates |
| Nobody has read it since August 2025 | The last recorded read is from August 2025 |
| The dates are right | The four fit that story. I didn't compare the clock |

If you had already written the left-hand column in the **log**, the list of what was known and done in an incident, don't delete it. You add a new entry that corrects the earlier one.

## To decide

**Fictional case.** A neighbourhood orchestra finds `repertorio.txt` (repertoire), with all four dates on 3 April at 20:15:00Z. Olga says: “all four match, so it was written that day”. Think of two different stories that leave that, and what you would look at outside that machine. There is no written answer: the check has something similar.

## Takeaways

- First ask whether it is the same file or a new one.
- You rule out with a date that doesn't fit. What is left is possible, not proven.
- An access date that doesn't move doesn't mean that nobody read the file.
- Consistent dates can be false. Data from another machine is worth more than another date of the same file.

> **Source:** that the clock may be wrong and that someone may have altered the dates, from §4.2.3 of NIST's [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), public domain in the United States. Changes: paraphrase and our own examples. **Link only:** which dates `touch` changes, from [touch(1)](https://manpages.debian.org/trixie/coreutils/touch.1.en.html); that a piece of a file's data can be changed straight on the disk, from `set_inode_field` in [debugfs(8)](https://manpages.debian.org/trixie/e2fsprogs/debugfs.8.en.html).
