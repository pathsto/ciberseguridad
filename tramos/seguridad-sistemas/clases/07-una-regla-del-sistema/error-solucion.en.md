---
original: 921a0bb49a12
---
# Solution: the handover note

The wrong ones are **2**, **5** and **7**.

## The three wrong ones

**2. The owner’s permission does not replace the profile’s.** Both are needed, and `chmod` changes only one. **What refutes it:** item 5 of part 4. With `ubicaciones.csv` open to every account, `resumen.py` still did not read it. **Smallest test:** a profile in enforce without that file, `chmod 644` and run the program: `Permission denied`, with its `DENIED` line. Besides, the `chmod` opens it to every account and every program without a profile. **What it took:** asking which of the two said no.

**5. No new lines does not mean complete.** The log shows what ran that time, and the kernel discards messages when there are many. A `deny` rule leaves no line either. **What refutes it:** the first round of the practice did not show the `rename_src` that appeared in the second. **Smallest test:** add the rules from one run in complain, and then make the program use something it did not use that time: a line appears. **What it took:** separating “I didn’t see it” from “it doesn’t exist”.

**7. The link leads to the same path.** The kernel reaches the original file, and that is the path it compares. **What refutes it:** `atajo.py`, in part 5, could not read the nests. **Smallest test:** `ln -s` to the program and run the link: the profile stops it. With `cp` instead of `ln -s`, it does not. **What it took:** telling another name that points to the file from another file.

## The correct ones that look like them

- **1** is correct: what is not named is denied, for root too.
- **3** is correct and is the other side of 2: the profile does not replace the owner either. It is what happened with `prestado.tif`.
- **4** is correct: `deny` stops in both modes. Everything else, during that time, goes through.
- **6** is correct and looks like 7: the way of starting it changes there too. But what is executed is `python3`, which has another path.
- **8** is correct: the profile applies at execution. If the program had already been born confined, a change would reach it without a restart.
- **9** is correct: that is why the profile does not replace being careful about who is root.
