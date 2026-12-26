---
original: 84064609c2c1
---
# Solution: notes for the next update

The wrong ones are **2**, **4** and **7**.

## The three wrong ones

**2. `Got` is the hash of what arrived, not of what was wanted.** Copying it makes the message disappear and approves the file, whatever it is. **Evidence:** in part 3, the `Got` for `taller-textos` is the same hash that `pip hash` gave for the changed file on the mirror. **Minimal test:** put that value in `requirements.txt` and install from `espejo` in a new environment: it installs, and the quote carries the extra line. **What it took to notice:** asking which file each hash comes from. The right thing is to find out why they differ and, if the value has to change, take it from a reviewed file.

**4. The installed version is not in the range.** Advisory C goes from 3.2.0 to 3.9.4, and the workshop has 3.10.1. It is true that it is the only critical one and that the application calls that function. Neither matters if the version is not affected. **Evidence:** `pip list` in `entorno-hash`. **Minimal test:** compare part by part: 3 with 3, and 10 with 9. As text, `3.10` seems to come before `3.9`. **What it took:** asking the version question first.

**7. The hash looks after the file, it does not fix it.** With the hash in place, the same 2.3.0 always gets installed, with the same flaw. **Evidence:** in part 4, `entorno-hash` had all four hashes checked and the quote for repair 7 showed what the workshop pays. **Minimal test:** run the new test in `entorno-hash`: it fails. **What it took:** separating two questions, whether it is the same file and whether that file is all right.

## The correct ones that look like them

- **1** is correct. Comparing `RECORD` with the code is comparing the zip with itself. The hash in `requirements.txt` compares it with something outside.
- **3** is correct, and shows another limit of the same control: it is done when installing.
- **5** is correct. It resembles 4 because it talks about who calls the function. In B the version is affected, which is why there is something to watch.
- **6** is correct: in a new environment, when a dependency is missing from a file with hashes, pip stops. It is the all-or-nothing rule.
- **8** is correct. The message says they are different, not why. Note 2 starts from the same message and proposes covering it up.
- **9** is correct. Those tests look at the total, the name, the note and the date. None looks for extra lines, and even if they did they would not be looking at the origin.
