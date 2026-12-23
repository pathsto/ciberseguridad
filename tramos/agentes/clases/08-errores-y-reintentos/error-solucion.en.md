---
original: 2ada329bbddb
---
# Solution: the notes for whoever carries on with the program

The wrong ones are **3**, **5** and **7**.

## The three wrong ones

**3. Two different tasks can have the same machine and the same action.** **Evidence and smallest test:** make the key `equipo + accion` and run `python3 correr.py dos-iguales`. The desk recognizes the second one as repeated and one task is left, not two. The model still closes by saying both were created. **What it took:** looking for the case where being the same is legitimate. In the others the difference doesn't show, and that's why the note is convincing.

**5. `UNIQUE` doesn't stop missing keys.** SQLite considers each `NULL` different from the others. **Evidence and smallest test:** the line in part 4 that calls `crear_tarea` twice without a key leaves tasks 1 and 2. **What it took:** asking what the constraint compares when there's nothing to compare. If the desk wants to require the key, the column also takes `NOT NULL`.

**7. “It doesn't show up” means it isn't there now.** **Evidence and smallest test:** `python3 correr.py tarde`. Asking about the state gives `null`, and afterwards `python3 estado.py` shows one task. **What it took:** remembering the third story, the one about the request that arrives late. What you tell the person is “it isn't known”.

## The correct ones that look like them

- **1** is correct: you can see it in `rechaza`, with one attempt for E-9 and another, asked for by the model, for E-3.
- **2** is correct: the first line of the two outputs is the same. The difference is in the database, which the program doesn't see.
- **4** is correct: it's the `corte` case. If the key were stored after sending, there would be two tasks.
- **6** is correct, and it's the partner of 7. “Busy” speaks about that attempt, not the earlier ones. That's why `hacer_paso` remembers whether there was a timeout.
- **8** is correct: in part 3, without keys, `ocupada` already left a single task. The promise belongs to this desk; another may not make it.
- **9** is correct: two different runs would send the key `"1"`, and the desk would return the first one's task. It works together with something that names the run.

The wrong ones aren't the longest on the list: the longest, 2 and 6, are correct.
