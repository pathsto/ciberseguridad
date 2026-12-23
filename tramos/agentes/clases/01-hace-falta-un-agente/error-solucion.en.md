---
original: 6d7bd2a5487b
---
# Solution: the proposal for next month

The wrong ones are **4**, **6** and **8**.

## The three wrong ones

**4. E-21’s record doesn’t get you to the task.** **Evidence and minimum test:** `python3 buscar.py E-21` says the scale works and sends its data through the storeroom’s network box. It doesn’t say that box was removed or that a socket still has to be connected in E-40. For that you have to look up E-33 and then E-40. **What it took:** comparing what the first record brings with what the expected result asks for. Adding a record is a good idea when a single lookup, known in advance, brings everything.

**6. No tool can find out something nobody has decided.** **Evidence:** the last policy in the case says there is none about taking equipment home and that nobody has decided it yet. **Minimum test:** `python3 buscar.py E-15` says «Sin novedades», nothing to report, and the other two tools don’t look anything up: one creates tasks and the other sends notices. **What it took:** separating a fact that is somewhere from one that doesn’t exist.

**8. That count doesn’t measure any model.** **Evidence and minimum test:** `modelo.py` looks up the answer in `respuestas.json`, which starts by saying the answers were invented for the class; `una_llamada.py` says so too. If someone rewrites that file, the number changes without any model having done anything. **What it took:** asking who wrote what is being counted.

## The correct ones that look like them

- **1** is correct: `correr.py` marked it «mal» with the four rules, and C-31 is in the catalogue.
- **2** is correct: `python3 formas.py P-12` shows both words repeated in all four, and they don’t appear in other requests.
- **3** is correct: `python3 formas.py P-09` says «ninguna», none, and all four talk about faint printing, which is in the catalogue.
- **5** is correct, and it looks like 4: both talk about the first record. The record says **where to go next**, not which task it is.
- **7** is correct: «avisen» and «todos» are easy to recognize. What decides is the policy on notices. It looks like 6, because both end with a person, for different reasons.
- **9** is correct, and it looks like 8: both talk about what a count proves. Getting right what you already had written down says nothing about what comes next.

The wrong ones aren’t the longest on the list: the longest ones are correct.
