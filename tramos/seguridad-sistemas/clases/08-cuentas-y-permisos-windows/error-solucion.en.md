---
original: 90ebf0ee92be
---
# Solution: the workshop’s sheet

The wrong ones are **2**, **6** and **9**.

## The three wrong ones

**2. A denial closes what it names, not the file.** **What refutes it:** request 1 of the practice. `encargos.txt` denies `WD` and `AD` to `Aprendices`, and Ramiro reads it. **Smallest test:** token with `Aprendices` and `Taller`; list: 1) denies `WD,AD` to `Aprendices`, 2) allows `M` to `Taller`; request `RD`. It gives allowed by entry 2. **What it took:** comparing the denied permissions with the requested ones.

**6. In the standard token the group is still there, only for denying.** **What refutes it:** `agenda.txt`, in part 3. Without elevating, Nélida can’t change it, and Ramiro, who isn’t in `Administrators`, can. **Smallest test:** the table from `bash check.sh tabla`: with `nelida-comun`, changing `agenda.txt` gives denied by entry 1; with `nelida-sin-grupo`, allowed by entry 2. **What it took:** reading `Group used for deny only` in full.

**9. Empty and missing are opposites.** With an empty list the walk ends at once, everything is missing and it’s denied. **What refutes it:** the third ending of the walk, the same one that supports 3. **Smallest test:** `decidir(token, [], {"RD"})` gives denied by none; `decidir(token, None, {"RD"})`, allowed. **What it took:** asking what grants the access, not what forbids it.

## The correct ones that look like them

- **1** is correct: permissions are gathered across entries. Both conditions it sets matter: if one of the groups served only for denying, or if an entry denied something still missing, it wouldn’t be enough.
- **3** is correct and contradicts 9: it’s the implicit denial.
- **4** is correct. What cuts the access is deleting the account and creating another, even with the same name.
- **5** is correct and looks like 2: there’s also a denial for one of your groups. Request 5 showed it.
- **7** is correct and looks like 6: with the elevated token the group counts for both things, so the denial is valid too. In `agenda.txt`, elevating doesn’t change the result.
- **8** is correct: with no list there’s no rule to look at.
