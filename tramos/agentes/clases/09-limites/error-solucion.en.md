---
original: 5e973cc7d3af
---
# Solution: the notes for whoever adjusts the caps

The wrong ones are **3**, **4** and **7**.

## The three wrong ones

**3. The second run starts from scratch.** The program doesn't look at what was there before, and the script asks for `crear_tarea` on the first turn. **Evidence and smallest test:** `python3 correr.py avanza` and then `python3 correr.py avanza --sin-borrar`. The second one ends up cut again, the notice is still missing and the task to check E-2 appears twice under `hecho` (done). **What it took:** remembering that a cap doesn't undo, and looking at what the script does when it starts. The right thing is to ask only for what's missing.

**4. An action that has already started finishes.** The program checks the notice before running; while it's running, it checks nothing. **Evidence and smallest test:** `python3 correr.py larga --aviso-en 39`. The fourth task is created between seconds 38 and 40. It ends up stopped and E-4 is under `hecho`. **What it took:** separating “before the action” from “during the action”.

**7. There are other caps, and they cut first.** A run of 30 turns costs 900 units and goes over 290 seconds. **Evidence and smallest test:** `python3 correr.py avanza --tope vueltas=40`. `avanza` isn't legitimate, but it shows how far any run gets with those caps: it's cut on turn 20, because of cost. **What it took:** looking at the four numbers together.

## The correct ones that look like them

- **1** is correct: the program counts the total of each call. With the cap at 8, it cuts on turn 17, after looking up each machine 8 times.
- **2** is correct: `repite` goes from being cut on turn 9 to turn 5, and `espera` needs five lookups. Lowering a cap stops both sooner.
- **5** is correct, and it's the partner of 4. With `--aviso-en 35`, E-4 isn't created: the program checks the notice before running.
- **6** is correct: on turn 13 the notice to Depósito goes out, the last thing that was missing. The model was going to close on the 14th. `python3 correr.py larga --tope vueltas=13` ends up cut, and under `falta` (missing) it says `nada` (nothing).
- **8** is correct: the state comes from the database, and there's no task there.
- **9** is correct: that tool doesn't exist, so the program answers with an error. The caps are in `topes.py` and none of the three tools writes there.

The longest note, 6, is correct.
