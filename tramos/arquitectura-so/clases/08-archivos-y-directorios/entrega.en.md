---
original: e1985ffe7237
---
# Your revised decision

## Back to the copy that took no space (10 min)

Copy your answer to the opening question without changing it. Then answer:

- My first answer was… Now I would answer…
- The evidence that changed my answer, or the one that held it up, was… (for example, the same inode number in `stock.txt` and `respaldo.txt`, the link count that went from 2 to 1 or the `unlinkat` in the `rm` trace).
- I would revise it if…

Write, in your own words and without copying the reading, what happens from the moment a program asks to open `pedidos/../stock.txt` until it gets a descriptor: where the lookup starts, what is looked up in each directory and in which cases it fails with `ENOENT` or with `ENOTDIR`.

## Present your log (12 min)

Write up cleanly, for the server log:

- your virtual machine’s file system, according to `df -T /`;
- the `ls -ai` and `stat` outputs for your tree, with your prediction next to each number and the arrows between the numbers that repeat;
- your path resolved by hand, step by step, and the traces of the three errors;
- the outputs of `ln`, `rm` and `mv` on `stock.txt`, and those of the dangling link;
- the link count of `pedidos` and of `ferreteria` with the formula and what `stat` gave;
- the three `df` measurements for the removed-but-open file, with the `/proc/<PID>/fd` line and the `stat -L` one.

Close with something your outputs don’t prove.

## Verification report (8 min)

- I did on my own… I consulted…
- For each result I expected… I checked it with… I observed… I corrected… Still not proven…
- In part 4, the statement by Tomás that was hardest to decide was… and what decided it was…
- If I got help, I asked for… I discarded this suggestion because… I checked what I accepted this way… Don’t include full conversations or personal data.
