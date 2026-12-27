---
original: 4590c03801d4
---
# The report on the floppy disk

Fictional case. Iván asks an assistant for a report on the studio's floppy disk. The report was written for this class. It is tidy and sounds confident. **Three of the nine statements are wrong:** the image contradicts them, or isn't enough to make them.

Use what you took out: the entries, the output of `istat`, the three recovered files and `hashes-antes.csv`. If you don't have it at hand, everything is in `ejemplo/salidas.txt`, in the lab.

For each statement you mark, write **the evidence that refutes it**, with the place where it can be seen, and **the smallest test** that shows it: what you would look at and what you expect to see. For the others, write what supports them.

> **Report on the studio's floppy disk**
>
> 1. Of the first five entries in the directory, three are deleted: they start with the byte `e5`.
> 2. Entry 5 was called `PISTA.TXT` (track): its content is a list of tracks.
> 3. What was recovered from entry 5 is the same as the original file: it matches the hash saved before it was deleted.
> 4. What was recovered from entry 4 is complete: it is 2,916 bytes, as its entry says.
> 5. There are lines about tracks that appear in both recovered files, the one from entry 4 and the one from entry 5.
> 6. The 512 bytes that `icat` returned for entry 6 belong to `GRILLA.TXT`, a file that is still visible.
> 7. If entry 4 was in clusters in a row, it was deleted before `GRILLA.TXT` took 9 and 10.
> 8. Entry 6 was deleted on 23 August at 16:36: it is the last date and time it has.
> 9. With this image it isn't possible to say which person deleted the three files.

With this report, Marta is going to decide whether the members have to be asked for their details again.
