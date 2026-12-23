---
original: e44a0599e868
---
# Solution: the notes for reading the log

The wrong ones are **2**, **6** and **8**.

## The three wrong ones

**2. A decision without a result says that it isn't known, not that it wasn't done.** The decision is written before running and the result, afterwards. Anything may have happened in between. **Evidence and smallest test:** `python3 correr.py se-corta` leaves the decision of `crear_tarea` without a result, and `python3 estado.py` shows task 1. **What was needed:** thinking about what can happen between the two entries, and looking at the database.

**6. Those two controls look inside the file, and whoever edits it can leave them in order.** **Evidence and smallest test:** `python3 tocar.py` builds `copia-c.jsonl`, which is missing a rejected request. The steps go from 1 to 8, the last is a closing line, and `python3 revisar.py copia-c.jsonl` finds nothing. **What was needed:** separating “no gap can be seen” from “nothing is missing”.

**8. The log covers what goes through the agent's program.** Any other program can change the database. **Evidence and smallest test:** after `python3 correr.py completa`, create a task without the agent and look at both sides:

```sh
python3 -c "import mesa; print(mesa.crear_tarea('E-1', 'revisar'))"
```

`estado.py` shows task 2, and in `registro.jsonl` there is no line about it. **What was needed:** asking who else can write to the database.

## The correct ones that look like them

- **1** is correct: the entry for the result is inside the `if`, and a rejection never goes in there. You can see it in step 6 of R-21.
- **3** is correct: it's step 5 of R-22 and row 9 of `despues.txt`.
- **4** is correct: `tapar` copies only what is in `SE_ANOTAN`, and `clave` isn't. You can test it with `registro.tapar({'clave': 'x'})`.
- **5** is correct, and it's the partner of 6. `se-corta` and `copia-b.jsonl` end without a closing line for different reasons, and the file doesn't say which.
- **7** is correct: `tapar` makes a copy, and the tool receives the original arguments. After `completa`, the log says `[tapado]` and the database has the text.
- **9** is correct: the fingerprint is worked out from the instructions, and the same text always gives the same one.

The wrong ones aren't the longest on the list: the longest, 4, is correct.
