---
original: 81298db16a18
---
# Solution: the notes for whoever takes over the agent

The wrong ones are **2**, **6** and **7**.

## The three wrong ones

**2. The program doesn't look at the table `tareas` to resume: it looks at `pasos`.** The second half is true, the task is in the database. But nobody looks for it there. **Evidence:** `mensajes_de` only reads `encargos` and `pasos`. **Smallest test:** in `agente.py`, move `anotar_paso(...)` below the stop, and run `empezar 2`, `seguir` and `estado.py`: two tasks are left. **What it took to notice:** asking where the program gets what it already did, not whether the fact exists somewhere.

**6. Note 4 is Bruno's.** Being on the same topic and still valid isn't enough: the first thing the rule looks at is who it belongs to. **Evidence:** the column `pertenece` in row 4. **Smallest test:** set note 4 to `"usar"` and run `avisar.py`: Bruno's time appears in the notice for one of Nadia's jobs. **What it took to notice:** not moving on to comparing 4 with 1. Both are discarded earlier, each because of its own field.

**7. It's left with origin `modelo`.** `guardar_nota` takes only the topic and the content from the proposal. The program passes it the origin. **Evidence:** the call in `proponer.py` says `origen="modelo"`. **Smallest test:** run `proponer.py` and look at row 7 with `estado.py`. **What it took to notice:** separating what the model wrote from what the program accepted.

## The correct ones that look like them

- **1** is correct, and it's the partner of 2. The stop in `empezar 2` falls after recording. You can see it in that `seguir` starts with five messages.
- **3** is correct: with `mensajes_de` half done, the same fake model started over.
- **4** is correct: 2 came from the database and 3, from a person. That settles it before getting to the date.
- **5** is correct: what has expired goes out at point 2 of the rule, and 3 is left without a rival. It's what happens on July 10.
- **8** is correct: the note is a copy from June 8. To know how things are today, you read it again with `buscar_equipo`.
- **9** is correct: `anotar_paso` stores the result without looking at what it says. You can test it by changing `E-2` to `E-20` in the first request in `correr.py`: the row is left with `no existe el equipo E-20`, “machine E-20 does not exist”.

The wrong ones aren't the longest in the list: the longest, 3, is correct.
