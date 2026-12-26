---
original: 92b3042fa2eb
---
# Solution: the report on the kiln

The wrong ones are **3**, **5** and **7**. The proposal goes back.

## The three wrong ones

**3. It receives `persona` and doesn’t use it.** **Evidence:** the line that comes in says `WHERE id = ?`, with `(numero,)`. The name stayed in the function’s first line and nowhere else. **Smallest test:** with Ema’s booking 1, call `cancelar(base, 1, "Iris")` and look at `turnos(base)`: it’s left empty. **What was needed:** following the piece of data to where it’s used. A function asking for something doesn’t mean it looks at it.

**5. It doesn’t test the same thing.** In both there’s a `cancelar` that must delete nothing, and that’s why they look alike. **Evidence:** in the new one, both calls are Ema’s; in the one that left, Iris calls. The second time there’s no booking to delete, whoever it belongs to. **Smallest test:** run `test_cancelar_dos_veces` with the proposal: it passes, even though Iris can delete Ema’s booking. **What was needed:** asking which failure each test would let through, not how many there are.

**7. There was no error: nothing happened.** A `DELETE` that finds no rows ends well and deletes zero. **Evidence:** `test_cancelar_ajeno`, which was there before, calls `cancelar` as Iris without expecting an error, and then checks that the booking is still there. **Smallest test:** with the earlier code, call `cancelar(base, 1, "Iris")`: it ends without an error and `turnos(base)` returns `[(1, "Ema")]`. **What was needed:** reading the lines that go out as a description of what was there.

## The correct ones that look like them

- **4** is the other side of 3: `rowcount` gives 1, because the booking exists, and it returns `True`.
- **6** is different from 5: the test that left does look at who calls. With the proposal, `turnos` gives `[]` and the comparison fails.
- **2** is correct. That test changed for a good reason, in the same patch in which another left for a bad one.
- **1** is true and isn’t enough to accept.
- **8** is correct: with that condition, someone else’s booking gives zero rows and `False`. The test also has to be put back.
- **9** is correct because of the primary key. It deletes one at most; the problem is whose.

Shortcuts don’t work: 3 and 4 form a pair with one error, but 7 has no partner, and the wrong ones are neither the longest nor the shortest.

> **Source:** the case and the code are our own; they were run in the lab’s test.
