---
original: 6ff6a71c5d8a
---
# Solution: the notes about the permissions

The wrong ones are **3**, **6** and **7**.

## The three wrong ones

**3. The list says what the model is offered, not what it can write.** A request is text, and it can carry any name. **Evidence and smallest test:** `python3 correr.py insiste`. The first line shows the four tools it receives, without `consultar_base`, and further down it asks for it. What stops it is `decidir`. **What was needed:** separating asking from running. Someone who believes this note could take out check 1 as unnecessary.

**6. The permission compares the department; the text is in `LIBRES` and isn't compared with anything.** **Evidence and smallest test:** the notice says that E-2 has already been updated, and in the new database `doce.py` builds, E-2 says `faltan actualizaciones` (updates missing). You can also change the text for any other and run `doce.py`: it still says `sí`. **What was needed:** asking what the function compares each argument with.

**7. Whatever isn't in the table is rejected, whether or not it's in `FUNCIONES`.** **Evidence and smallest test:** add a `reiniciar_equipo` function to `FUNCIONES`, without touching `PERMISOS`, and a script that asks for it: the result is an error, `reiniciar_equipo no se usa en una tarea de arreglo` (it isn't used in a repair task). **What was needed:** looking at check 1 in `decidir`, which rejects whatever isn't in the table. The note would be true with a function that lists what is forbidden, like the rehearsal room draft.

## The correct ones that look like them

- **1** is correct: the list comes from `PERMISOS`, according to the type of task.
- **2** is correct: check 1 looks at the tool before the machine.
- **4** is correct: `decidir` doesn't even get to look at the SQL text.
- **5** is correct: the program doesn't run the three requests, and it doesn't check the final sentence. There are no new tasks in the database.
- **8** is correct, and it's the reverse of 7. In both, the table is in charge: `ofrecidas` uses it to build the list, and `decidir`, to answer.
- **9** is correct: those two only read and are allowed. That's why `doce.py` shows the decision and the database in separate columns.

Length is no clue: two of the longest, 4 and 8, are correct.
