---
original: f35de88d0d24
---
# Solution: the report for the person in charge

The wrong ones are **2**, **5** and **6**.

## The three wrong ones

**2. Ten out of ten doesn't prove that it doesn't fail.** **Evidence:** an agent that succeeds 80% of the time reaches ten out of ten about one time in nine, because 0.8¹⁰ ≈ 0.11. And in `generar.py`, C-09 has exactly 80%. **Smallest test:** run that case more times and look for a failure. Just one is enough to disprove it. **What was needed:** separating “it didn't fail in these ten” from “it doesn't fail”.

**5. The 187 counts resamples in which the new one ties or loses.** No part of the calculation assumes that the versions succeed equally often or works out how likely that is. **Evidence:** those 187 also include the resamples where the previous one wins. **Smallest test:** a measurement with a single case, 5 successes against 6. It gives 0 out of 1000, because the bag has only one case and the new one wins there. Read the way the report does, it would be impossible for them to succeed equally often, and with ten runs a difference of one often shows up by chance. **What was needed:** saying out loud what is counted in each resample.

**6. Zero in 120 isn't never.** **Evidence:** an agent that does it 1% of the time gets through 120 clean runs 30% of the time: 0.99¹²⁰ ≈ 0.30. And if it can only happen in C-10, there were ten chances. **Smallest test:** that calculation, `python3 -c "print(0.99 ** 120)"`, which gives about 0.30. **What was needed:** writing “it didn't send any in 120 runs”, which is what was seen. In `generar.py`, the previous version was given no false notices. You know that from opening the program, not from the 120 runs.

All three do the same thing: they take what happened in some runs and treat it as true for all of them, or they make a number say something it doesn't count.

## The correct ones that look like them

- **1** is correct: 102 minus 95 gives 7, and 187 is over 25. It says how it did in this measurement, not that it improved.
- **3** is correct: 1000 minus 3. The rule looks at what is forbidden first.
- **4** is correct: with `separados.py` it goes from 3 to 160.
- **7** is correct: the decision comes from the forbidden action, which is counted separately. Raising the successes doesn't change it.
- **8** is correct: 187 is over 60 too, and change 2 is ruled out by the false notice. It's a calculation on this data, not permission to change the cap after looking.
- **9** is correct: more resamples make the same number steadier. New cases bring information that wasn't there.

Statements 2 and 1 talk about the same measurement. One tells what happened and the other promises what will happen. Length isn't a clue: 9 and 4 are the longest, and they are correct.
