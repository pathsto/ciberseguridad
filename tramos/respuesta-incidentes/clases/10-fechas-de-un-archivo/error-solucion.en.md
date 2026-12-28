---
original: d6d8be307ff2
---
# Solution: the report on four files

The wrong ones are **4**, **6** and **7**.

## The three wrong ones

**4. What changed at that time is the metadata.** **Evidence:** the content date of `sorteo.txt` is 12 August 2026. The one at 23:15:02 is the metadata date. **Smallest test:** on a file of your own, change the permissions and look at it with `stat`: `Change` moves and `Modify` doesn't. **What was needed:** not reading `Change` as “the text changed”. It is possible that someone changed the text and then set the date again with `touch -m`. But these dates don't show it, and the report takes it for granted.

**6. There may have been unrecorded reads.** **Evidence:** the access of `notas.txt`, 21:05, was already later than its last change, 21:00, and the disk was looked at less than a day later. In those fifteen hours, `relatime` doesn't record a new read. **Smallest test:** read a file of your own twice, a few seconds apart, and see that the second one doesn't move the date. **What was needed:** separating “it wasn't recorded” from “it didn't happen”.

**7. Matching isn't confirming.** **Evidence:** all four were set by the same clock, which nobody checked. And even if it is right, an older file copied with `cp` leaves the same four dates. **Smallest test:** copy an old file with `cp` and look at the copy: all four are from that moment, and the text is from before. **What was needed:** looking for another story that would leave the same, and a source from another machine.

## The ones that hold and look like them

- **1** is right: it says “according to the disk” and “that is there today”. It doesn't say the clock is right.
- **2** is right: the `.tar` keeps the content date, and the other three are from the moment it was taken out. It says it is enough, not that it happened.
- **3** is right: `cp` with no options sets a new content date.
- **5** looks like 4: it talks about the same time. But it names two actions that move the metadata and leave the other three alone.
- **8** is right, and it is the one that refutes 7.
- **9** is right: none of the four dates keeps who it was.
