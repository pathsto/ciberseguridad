---
original: 86052690eec9
---
# Your revised decision

## Back to the nephew’s `chmod -R 777` (10 min)

Copy your answer to the opening question without changing it. Then answer:

- My first answer was… Now I would answer…
- The evidence that changed my answer, or the one that held it up, was… (for example, Tomás’s `unlinkat` with `EACCES` on `stock.txt`, the `= 0` on `proveedor.txt` or the write permission Marta lost with `-r--rw-r--`).
- What I would sign instead of the `777`, with the permissions of each file and each folder, is…
- I would revise it if…

Write, in your own words and without copying the reading, what the kernel does from the moment a process of Lucía’s asks to open `/srv/ferreteria/precios/lista.txt` until it gets a descriptor or an error: which class of permissions she gets at each component, which letter it checks and in which cases it stops with `EACCES`.

## Present your log (12 min)

Write up cleanly, for the server log:

- the three accounts and the group, with the `id` output for each one;
- the permissions of the tree, with `ls -l`, `ls -ld` or `stat`, and what happened when you listed `/srv/ferreteria` with your own account;
- the table of operations by account, with your prediction and the result in each cell;
- the two traces with “Permission denied” and the `namei -l` output that shows where each one was decided;
- the five experiments from part 3, with the prediction next to each;
- your ruling on the nephew’s plan and the plan you would sign.

Close with something your outputs don’t prove.

## Verification report (8 min)

- I did on my own… I consulted…
- For each result I expected… I checked it with… I observed… I corrected… Still not proven…
- In part 4, the nephew’s statement that was hardest to decide was… and what decided it was…
- If I got help, I asked for… I discarded this suggestion because… I checked what I accepted this way… Don’t include full conversations or personal data.
