---
original: 36aa5ebd1ab8
---
# Solution: the notes for whoever maintains the agent

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. The `id` links a request to its result; the task number is set by the database.** **Evidence and smallest test:** in `tres-vueltas`, the request for `crear_tarea` has `id` `"2"` and its result is `{"tarea": 1}`. `estado.py` shows task 1. **What it took to notice:** looking at both numbers in the same message, number 5.

**5. The program ends when a final answer arrives, whatever it says.** The second half sounds right because, if there was a request, the program runs it before going on. But there may not have been any. **Evidence and smallest test:** `python3 correr.py dice-que-si` ends well and says “Ya creé la tarea para actualizar E-2.” (I have created the task to update E-2); `python3 estado.py` shows `tareas: 0`. **What it took to notice:** reading step 2, which only looks at `tipo` and never at the text.

**8. The model kept nothing from the previous turn.** It has what it receives in that call, and that's why the whole list is sent. **Evidence and smallest test:** change `mensajes` to `mensajes[-1:]` in the call and run `tres-vueltas`: the model repeats the first request, the program stops after ten turns and the task isn't created. **What it took to notice:** following what goes into `modelo(mensajes, herramientas)`.

## The correct ones that look like them

- **1** is correct: two requests, two results, the person's message and the final answer.
- **2** is correct: reading is also running a function. You can see it in `FUNCIONES`, where `buscar_equipo` is listed with the other two.
- **4** is correct: `buscar_equipo` returns `{"error": "no existe el equipo E-20"}` (machine E-20 does not exist), which is a value. You can test it with a script that asks for E-20 and then closes.
- **6** is correct, and it pairs with 5. With the program done up to step 2, the list had the request and the database was empty.
- **7** is correct: step 3 already does it when the name isn't in `funciones`.
- **9** is correct: the fake model only counts its earlier answers. A real model could well answer something else.

The wrong ones aren't the longest in the list: the longest, 4, is correct.
