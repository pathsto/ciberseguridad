---
original: 4195cfe9ba24
---
# Solution: how we store passwords

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. A slow function doesn’t save one of the most used passwords.** Whoever tries starts with those. **Evidence:** the last row of your table in part 3. At 60 calculations per second, the first hundred candidates take less than two seconds. **Smallest test:** divide the position in the list by the calculations per second; expect seconds, not hours. **What it took to notice:** telling “each try costs more” from “many tries are needed”. The second depends on the password.

**6. Without the password, you can’t make a record like the one from a sign-up.** The night program has the function, the cost, the salt and the old result, and none of them lets it go back to the password. **Evidence:** `alta` asks for the password, and the table doesn’t have it. **Smallest test:** try to write the call to `alta` for `tobias` using only what’s in `tabla`; an argument is missing. **What it took to notice:** asking where each piece of data in the calculation comes from. At night you can **wrap** the old result, but that record carries two steps and has to say so: it doesn’t end up the same as one from today.

**8. The measurement belongs to that computer, not to anyone’s.** The division is right: 10,000,000 ÷ 60 is about 46 hours. What can’t be written is “anyone” or “at least”. **Evidence:** your measurement comes from one program doing one calculation at a time, and nothing forces someone else to use a single machine or a single program. In the practice solution, even the same computer gave 46.6 and 58.2 per second in two runs. **Smallest test:** run `medir.py` in two terminals at once and add them up; if the machine has more than one free core, expect a higher total than with one alone. **What it took to notice:** asking who measured, with what and doing how many calculations at once.

## The correct ones that look like them

- **1** and **4** are two correct uses of the salt: it’s public, and with different salts the results differ even if the password is the same.
- **2** also does a sum with the list, like 8. The difference is that it counts **calculations**, which don’t depend on the machine. It’s what trying the whole list against everyone costs.
- **5** is correct: the lock lives on the page, and whoever has the copy doesn’t go through it.
- **7** and **9** are about old records, like 6. 7 is the right order: check first, change afterwards. 9 holds because each record stores its cost.
