---
original: 07549acfdd6a
---
# Solution: the desk notes

The wrong ones are **4**, **6** and **9**. The tests were run with the lab; the transcripts are in `guardado/`.

## The three wrong ones

**4. `BEGIN` doesn't freeze what you read.** In the default mode, each `SELECT` takes its own photo. **Evidence:** in `lectura-1.txt`, B reads 3 in step 6 and 2 in step 8, without closing its transaction. **Minimal test:** in B, `BEGIN;` and read the drill; in A, take it off, without `BEGIN`, so it commits on its own; in B, read again. It gives 1 and then 0. **What it took:** separating “my changes are all saved or none is” from “nobody changes what I read”.

**6. Whoever waited gets the updated number.** **Evidence:** in `5-bloqueo.txt`, B asks when the committed number is 1 and, once the wait is over, gets 0. **Minimal test:** those same first seven steps. **What it took:** noticing that the answer comes out when the wait ends, with the row already updated. Reading again breaks nothing, but adds nothing: the row is reserved and nobody else can change it.

**9. Waiting isn't deciding again.** B's `UPDATE` does wait. When its turn comes, it subtracts without asking whether any are left, because B had already decided with its plain `SELECT`. **Evidence:** in `6-uno-reserva-y-el-otro-no.txt`, B waits in step 7, gets `UPDATE 1` in step 8, and it all ends with two loans and `disponibles` at -1. **Minimal test:** that sequence, with B's plain `SELECT` and its `UPDATE` before A commits. **What it took:** asking in which step B decides, not in which step it waits.

## The correct ones that look like them

- **1** is correct, and it's what 4 denies.
- **2** is correct: a plain `SELECT` shows what's committed and doesn't say there's a change in progress.
- **3** is correct. `UPDATE 0` isn't an error, and the database doesn't know the loan depended on that subtraction. The program has to cancel.
- **5** is correct: the reservation is on the drill's row. The helmet is in another one.
- **7** is correct, and what sets it apart from 9 is who decides: here the condition is checked again, on the updated row, after the wait. A `SELECT` beforehand can be useful to show the number on screen, but it isn't what protects.
- **8** is correct: `4-condicion-y-la-primera-cancela.txt` shows `UPDATE 1` for B.
