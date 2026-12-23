---
original: 27a29f19a3c8
---
# Solution: the guide for adding comments

The wrong ones are **3**, **5** and **6**.

## The three wrong ones

**3. A total tells something too.** If it adds up everyone’s, it changes when someone comments on a repair that isn’t yours. **Evidence and smallest test:** `python recorrer.py sin_arreglo` shows, under “contar”, `"cantidad":3` for Alma, who has two finished. The third is Bruno’s. **What it took:** asking where the number comes from, not what shape it has. The shop can decide that this total is public; what it can’t do is say it reveals nothing.

**5. Whoever asked may not be who has the right.** The summary reaches precisely Alma, and that’s the problem. **Evidence and smallest test:** in `python recorrer.py sin_arreglo`, the “agente” path answers Alma with Bruno’s details. There, the agent gets in with a permission of its own. **What it took:** looking at which permission was used to search, as well as who gets the answer.

**6. Having the link shows that you have it.** The first half is true: in practice it can’t be guessed. The second doesn’t follow from it, because a link gets forwarded. **Evidence and smallest test:** `python enlaces.py enlace` answers 200 to Alma with the address of number 4. **What it took:** separating “hard to find” from “it’s yours”.

## The correct ones that look like them

- **1** is correct: it’s the same check as in “editar”, editing. The empty list stops it before a single comment is read.
- **2** is correct: it’s the case of the photo, which is requested by its name. Its own number doesn’t say whose the repair is.
- **4** is correct, and it looks like 3: both are about what a response lets people know. Here the two responses are the same. With 403 for one and 404 for the other, they wouldn’t be.
- **7** is correct: that’s why each path is also tested from Bruno’s account.
- **8** is correct: without the parentheses, `check.py` marks “buscar por detalle, desde otra cuenta” (searching by details, from another account).
- **9** is correct: your tests go through the paths you wrote. A new route needs its own.
