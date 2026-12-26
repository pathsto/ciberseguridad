---
original: 9cbc3da1ade4
---
# The first explanation always finds evidence (9 min)

**Fictional case.** A small-town museum has this alert: “the account `taller` downloaded 90 photos from the archive on Sunday at 23:10, outside working hours”. The first thing anyone thinks is that the password was stolen.

So you look for evidence, and it turns up: the password used was the right one, the 90 downloads took four minutes, and it was Sunday night. Three pieces of evidence. Is it solved?

No. All three would look the same if someone from the museum had been preparing an exhibition. They don’t support one explanation more than another: **they fit several**.

## Making explanations compete

Richards Heuer worked at the CIA and wrote a method for this, the **analysis of competing hypotheses**. Today you’ll read its first seven steps. The central idea is short:

1. You write down **all** the reasonable explanations before searching.
2. You build a table: the evidence in the rows and the explanations in the columns.
3. You look for what **contradicts** each one, not for what supports it.
4. The one with the fewest things against it is left.

## The case, solved

Four explanations for the museum:

- **A.** Someone was preparing an exhibition, and it was planned work.
- **B.** Another person used `taller`’s password.
- **C.** It was the backup program, which uses that account.
- **D.** The rule got the time wrong: it read a time from another zone as if it were local.

Each cell gets a letter:

- **C**, compatible: it fits that explanation;
- **I**, incompatible: the two things can’t both be true;
- **N**: that explanation says nothing about this.

| Evidence | A | B | C | D |
| --- | --- | --- | --- | --- |
| 1. The password was the right one | C | C | C | C |
| 2. It was 90 photos in four minutes | C | C | C | C |
| 3. The log keeps local time and says so: `23:10-03:00` | C | C | C | **I** |
| 4. The list of planned work, which is complete, has none for that Sunday | **I** | C | C | C |
| 5. The backup program’s log, with no gaps, shows no run that day | C | C | **I** | C |

**First you read it by rows.** Rows 1 and 2 have the same thing in every column. They are true and they don’t help you choose. Heuer compares it to a fever: it says someone is ill and doesn’t say with what. A piece of evidence is worth what it **separates**.

**Then, by columns.** A, C and D have something against them. B doesn’t: it is **left standing**.

Notice what did the work. It wasn’t the three pieces of evidence from the start, but three that were about the other explanations.

## “Standing” is not “proven”

That B is left standing means someone tried to rule it out along with the others and couldn’t. It doesn’t say who did it, and there may be an explanation nobody wrote down. That’s why it pays to think of several at the start: one that isn’t in the table can’t win.

There is another difference that Heuer points out and that you’ll use all the time:

- **No evidence for it:** you haven’t found anything that supports it yet. **It stays in the table.**
- **Ruled out:** you found something that contradicts it. **It falls.**

“I didn’t see any planned work” can be either of the two. If you asked one person and they didn’t remember, there is still somewhere to look. If you searched a complete list, where it ought to be, it falls. That is why row 4 counts: it says where the search was made and that the list is complete.

Before the check, cover the table and say from memory which row ruled out each explanation and why the first two were no use.

> **Reference only:** the method, the comparison with a fever and the difference between unproven and disproved are from chapter 8 of [Psychology of Intelligence Analysis](https://www.cia.gov/resources/csi/static/Psychology-of-Intelligence-Analysis.pdf), by Richards J. Heuer, Jr. Paraphrase: the book warns that it may be subject to copyright. The museum, its table and the “complete list” rule are this class’s own.
