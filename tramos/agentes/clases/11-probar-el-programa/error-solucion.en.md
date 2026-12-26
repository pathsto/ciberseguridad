---
original: c665460d2f37
---
# Solution: the notes about the tests

The wrong ones are **2**, **5** and **7**.

## The three wrong ones

**2. With E-1 and `formatear` there are two things wrong, and the contract stops the request even if the permission is missing.** **Evidence:** `formatear` isn't in the list of actions in `CONTRATOS`. **Smallest test:** change the action in the script and remove the two lines of the permission. There are 0 tasks, the same as the test expects, and it still passes. **What was needed:** asking who else would stop that request. Whoever follows this note is left without a permission test, and doesn't find out.

**5. None of the six has a yes for a different notice.** In the confirmation one there's no yes at all. In the allowed one, the yes is for that same notice. **Evidence:** the scripts in the table. **Smallest test:** make the program compare only the tool's name, as in part 5: all six still pass. **What was needed:** separating what the program does from what the tests show. The cooperative's program compares the whole action, and that's right; if someone changes that tomorrow, these tests don't warn you.

**7. In these tests there is no model that could change.** **Evidence:** the requests come from the script, which is written in `test_agente.py`. **Smallest test:** read `fake.py`, which returns the lines of the script and calls nobody, and run them without internet: they give the same result. **What was needed:** remembering who makes the requests. It's worth looking at what does take part: the Python version, the folder they're run from, whether someone is using `mesa.db`.

## The correct ones that look like them

- **1** is correct: the request meets the contract, doesn't need a yes and is made only once. Nobody else stops it.
- **3** is correct, and it's the companion of 2. In both, another protection steps in. In 3 the result changes all the same, from 2 to 6, and the test fails. In 2 the result is 0 in both cases.
- **4** is correct: there are 7 tasks and the test expects 6. It warns you that the number changed; if 7 is right, you change the test on purpose.
- **6** is correct: all three expect 0. The other three expect something done, and would fail.
- **8** is correct: the third identical request cuts off the run long before the sixth turn. The test, which expects 6, would always fail.
- **9** is correct: it's what they did with one model, Llama3-8b. It doesn't say that any model repeats itself anywhere.

Length isn't a clue: the longest is 3, which is correct.
