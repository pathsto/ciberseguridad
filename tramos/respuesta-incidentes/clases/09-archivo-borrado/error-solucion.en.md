---
original: c8cd749acc72
---
# Solution: the report on the floppy disk

The wrong ones are **2**, **4** and **8**.

## The three wrong ones

**2. The content doesn't tell you the name.** **Evidence:** the first byte of entry 5 is `e5`, and that is where the missing letter was. `LISTA` (list) fits a list of tracks just as well. `armar.py` shows that it was `LISTA.TXT`. **Smallest test:** look at byte 9792 of the image, where that entry starts: there is an `e5`, not a letter. **What was needed:** separating what is read in the entry from what you fill in yourself. You write `_ISTA.TXT`.

**4. Having the exact size isn't being complete.** **Evidence:** the hash isn't the one from before deleting. On line 57, member 056 is cut off and what follows is “Sabado 21 de agosto de 2027” (Saturday 21 August 2027), which belongs to another file. **Smallest test:** compare `sha256sum trabajo/recuperado-4.txt` with `hashes-antes.csv`. They have to be different. **What was needed:** knowing that `icat` goes on reading free clusters until it reaches the size in the entry. That is why the size comes out right even with a part missing.

**8. That date is about something else.** **Evidence:** in `istat`, 16:36 on 23 August is next to `Written`, the last time the content was written. The entry has no deletion date. **Smallest test:** ask `istat` for entry 6 and read the name of each date. None is about deleting. **What was needed:** reading what each date records before using it. The last one there is isn't the date of the last thing that happened. What can be said is that at that time it still existed, if the clock was right.

## The ones that hold up and look similar

- **1** is correct: entries 4, 5 and 6 start with `e5`. There is an `e5` in entry 3 too, and it isn't in the first byte.
- **3** looks like 4: both say that a file came back whole. 3 rests on the hash, and 4 on the size.
- **5** is correct. It looks like a copying mistake, and it is what `icat` does: to complete entry 4 it took clusters 11 and 12, which belonged to entry 5.
- **6** is correct: cluster 15 belongs to `GRILLA.TXT` today, and the same text can be seen by taking out entry 7.
- **7** looks like 8: both talk about when something was deleted. 7 doesn't give a date: it says what happened first, and states what it assumes. Two files don't use the same cluster at the same time.
- **9** is correct: the entry has a name, a size, dates and a cluster. There are no accounts or people.

**For Marta:** with 4 wrong, nobody would ask for details that are missing. The list goes up to member 055.
