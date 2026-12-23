---
original: 8a512226e746
---
# Solution: the stained glass instructions

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. `OK` says they match, not that nobody changed anything.** The list is in the same folder and the same account writes it. **Evidence:** in part 4, with the piece added and the list rebuilt, all three lines said `OK`. **Smallest test:** in `trabajo/publicado`, add a line to `roseton.csv`, run `sha256sum borde.csv escalera.csv roseton.csv > HUELLAS.txt` and then `sha256sum -c HUELLAS.txt`. It gives three `OK` lines with a changed template. **What was needed:** asking who could have written the list.

**6. Six digits can be matched by trying.** There are 16,777,216 possibilities. **Evidence:** your count from part 3, or the table of 40 rounds: the longest took 91 million attempts, which is seconds or minutes depending on the machine. **Smallest test:** `python3 intentos.py dado 1 resuelto` and then `python3 huella.py trabajo/dado.txt trabajo/otro.txt`. The first 6 digits are the same and the files aren’t. **What was needed:** counting instead of trusting that an odd-looking code is hard.

**8. Another page with the same account is still within reach.** Whoever gets the account edits both. **Evidence:** in part 5, the situations where whoever changes the template also writes on the other page are `reach`. In round 3 they’re B and C. **Smallest test:** repeat the test for 3 with the list in another folder of yours: `mkdir ../otra`, and both times `../otra/HUELLAS.txt` instead of `HUELLAS.txt`. Your user writes in both places, and it says `OK` again. **What was needed:** looking at who has permission, not at how many places there are.

## The correct ones that look like them

- **1** is correct and looks like 3: both use the list in the same folder. A dropped connection damages the file and doesn’t rebuild the list. A person can do both things.
- **2** is correct: the hash comes from the content, whatever it is.
- **4** is correct and looks like 6: both talk about different files with the same hash. With MD5 the problem isn’t the length, but that a much shorter way than trying is known.
- **5** is correct and looks like 8: both take the list out of the folder. The paper was written before and nobody edits it with the account. If a template really changes, the new hash will have to be written down.
- **7** is correct: SHA-256 has no key. For that very reason, knowing the hash doesn’t prove who made the file.
- **9** is correct: it’s the situation where someone touches the list and leaves the templates as they were.
