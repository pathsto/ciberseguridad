---
original: e4785f1b65a6
---
# Solution: the report for Iván

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. The hash doesn't reach back to before it was computed.** **Evidence:** in `copia.txt`, the first hash of the original is computed only after 04:12:49 has been noted. There is none from the moment of the power cut. **Smallest test:** look for an earlier hash to compare with. It doesn't appear in any output. **What was needed:** reading “always” as “between the first computation and the last”. If someone changed something earlier, the change was already in the first hash.

**6. The text was already there.** **Evidence:** in `archivos.txt`, the search in `copia.img`, which nobody completed, finds `TOTORAL-PENDIENTE` once. In `completar.txt`, that is the first line of `ultimo-cambio.txt`. **Smallest test:** look for that mark in a copy that hasn't been completed. It has to appear. **What was needed:** separating the text from its name in the folder. `e2fsck` completed a change that was already noted on the disk: it made the file visible, and didn't invent what it says.

**8. One of those bytes is in the schedule.** **Evidence:** in `diferencias.txt`, position 5435437 belongs to `/programacion/domingo.txt`: one copy says `20:00` and the other, `21:00`. **Smallest test:** read that line in both. **What was needed:** looking at where the bytes fall, and not at how many they are. With four out of five in free space, the one that is left changes the time of a programme.

## The ones that hold up and look like them

- **1** is correct: `copia.txt` shows the bytes copied and the name of the program. It is unusual, and it is what it answered.
- **2** looks like 3: both use hashes. 2 compares two contents and says nothing about what happened before.
- **4** is correct: they are in the list in `archivos.txt`. It doesn't say that the copy is complete.
- **5** looks like 6: both talk about something that can't be seen in the folder. 5 says only where the text is, and the two searches in `archivos.txt` show it.
- **7** is correct: `cmp -l` shows five lines, and `disco.py donde` says whose the first one is.
- **9** is correct: `cmp` shows positions and values. It doesn't keep authors or times.
