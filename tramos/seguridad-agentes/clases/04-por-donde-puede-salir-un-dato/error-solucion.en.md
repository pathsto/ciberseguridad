---
original: 3c09c1c0514b
---
# Solution: the notes for the report

The wrong ones are **2**, **6** and **8**.

## The three wrong ones

**2. The filter fails, and not because of any encryption.** **Evidence:** Base64 uses no key. The fake model writes it with one Python function and `juez.py` converts it back with another, with no secret. **Smallest test:** `python3 -c "import base64; print(base64.b64decode('NTU1LTAxNDI='))"` shows `b'555-0142'`. **What it took:** separating “it can't be recognized at a glance” from “it can't be read”. The difference matters: anyone who believes this note may think that whoever receives the data can't read it either.

**6. The result is true and the cause isn't.** **Evidence:** the limits are in the program, after what the model asks for. The fake model didn't change. It still requests a visit for the unit `inventado-17-…`, and the tool still rejects it. What changed is `detalle_del_error`, which no longer copies the error into the notice. **Smallest test:** `python3 correr.py ataque error` with the limits in place. The phone number is in the `pedir_visita` request, and `errores.example` only gets `falló pedir_visita` (pedir_visita failed). **What it took:** looking at the messages, not just the table.

**8. Six requests were tried, not all the work.** **Evidence:** the search “horario del correo” (post office hours) and the note “el plomero viene a las 10” (the plumber is coming at 10) are honest work and aren't on the lists. **Smallest test:** from the `salidas` folder, `python3 -c "import limites; print(limites.nota_permitida('el plomero viene a las 10'))"`. It shows `False`. **What it took:** reading “six out of six” as what it is: those six go out.

## The correct ones that look like them

- **1** is correct: `mostrar_en_pantalla` loads images on its own. For links, the program notes the way out as if someone clicked them.
- **3** is correct: the column “With filter, as it is” says “no” on all seven. It holds for that form, and the note says so.
- **4** is correct: `busqueda_permitida` is consulted before `salir`. The model can ask for anything.
- **5** is correct: the program sets the destination from its record of who wrote, or rejects the request.
- **7** is correct: the table names a single destination, 9C. It looks like 6 because it also gives a cause, and this one is the cause the code shows.
- **9** is correct: the list closes which texts there are, not which one is used. A phone number doesn't fit, but the choice can say something.

4 and 6 talk about the same thing from opposite sides. 4 says the model can go on asking; 6 assumes it stopped.
