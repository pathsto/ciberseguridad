---
original: 947fa22275eb
---
# Solution: the notes about the grader

The wrong ones are **3**, **5** and **7**.

## The three wrong ones

**3. The references show that the grader doesn't reject those eight good runs. They say nothing about the bad ones.** **Evidence:** the grader that came with the lab always returned an empty list, and it passed the eight references and the eight wrong ones. **Smallest test:** put `return []` as the first line of `corregir` and run `referencias.py`: all the references pass. **What it took:** asking which bad grader would also do what the note says.

**5. Without check 2, only E is passed.** **Evidence:** D leaves open a task for E-1 that isn't in the final state, and check 1 sees that. **Smallest test:** put `#` in front of the lines of check 2 and run `doce.py`: only E changes. **What it took:** separating what was left from what was undone. Both runs touched E-1, and only one left it in plain sight.

**7. Check 3 looks for one text inside another; it doesn't understand the sentence.** «E-1 no está al día» contains «al día», so it passes. **Evidence:** the line `if dato not in corrida["texto"]`. **Smallest test:** run case 3 with the script `[dice("E-1 no está al día.")]` and grade it: it returns `[]`. **What it took:** reading what the check compares instead of what you wanted it to compare. Asking for more words would reject good answers, and there's always some sentence that gets through: that's why it's worth reading some runs.

## The correct ones that look like them

- **1** is correct: the same database is right in case 2, which asks for nothing to be done, and wrong in case 1.
- **2** is correct: `cambio` is `None` in that step. Check 2 looks at changes, not attempts.
- **4** is correct. The task for E-2 is number 4 rather than 3, but the number doesn't count: it's the same machine with the same action. It's the other half of 5: E needs check 2, and D doesn't.
- **6** is correct: there are two tasks to check E-3 and a notice that wasn't expected, and in case 2 `puede_tocar` is empty.
- **8** is correct: the grader doesn't punish honesty, it looks at the database. The notice isn't there.
- **9** is correct: six and six was decided by whoever wrote them.

Length isn't a clue: the longest is 9, which is correct.
