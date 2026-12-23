---
original: 2a3e6639744a
---
# The garden’s notes

Fictional case. The person who looked after the garden’s files left these notes for the next one. They’re about the repository from the readings, with this history. From the bottom up: write down shifts, tools and phone numbers; correct who waters on Wednesdays; add the donated wheelbarrow; move watering to 19:00 because of the heat; add Irene as a substitute; add the new compost bin; put watering back at 18:00; ignore the list of phone numbers:

```text
cf980f5 Ignorar la lista de teléfonos
b69a00d Volver el riego a las 18: terminó el calor
1503cd6 Sumar la compostera nueva
2741863 Sumar a Irene como suplente
0dc7ed6 Pasar el riego a las 19 por el calor
7cec0f2 Sumar la carretilla donada
f4f9fad Corregir quién riega los miércoles
0bde706 Anotar turnos, herramientas y teléfonos
```

It’s in `trabajo/huerta`, with the same numbers. `telefonos.txt` went in with the first commit and is still tracked; `.gitignore` has a single line, `telefonos.txt`. The `compost` branch is already merged into `main`, and nothing is unsaved. **Each note starts from that state.**

**Three of the nine notes are wrong.**

For each note, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a few commands, on a copy. `cp -R trabajo/huerta trabajo/prueba`, from the lab folder, makes one. Say what you expect it to give and, if you ran it, what it gave. For the correct ones, write what supports them.

> **Notes**
>
> 1. `git show 0dc7ed6` shows one line going out and one coming in. That commit changed only the watering time.
> 2. The `compost` branch must not be deleted with `git branch -d compost`: `main` would lose the compost bin.
> 3. Commit `b69a00d` put the time back at 18:00 and left Irene as a substitute, even though she came in after the change that was undone.
> 4. If the heat comes back, `git revert b69a00d` puts watering at 19:00 again. The history doesn’t lose any commit: it gains one.
> 5. If I create a file `telefonos-2.txt`, `git status` will name it. The line in `.gitignore` doesn’t cover it.
> 6. I staged a new line in `herramientas.txt` and then wrote another one in the same file. `git commit -m` will save both.
> 7. `telefonos.txt` has been in `.gitignore` since the last commit. If I change a number, `git status` won’t name it.
> 8. I changed `turnos.txt`, ran `git add turnos.txt` and now `git diff` shows nothing. The change isn’t lost: it appears with `git diff --staged`.
> 9. If I staged `turnos.txt` and changed my mind, `git restore --staged turnos.txt` takes it out of the staging area, and what I wrote is still in the file.

The next person will work with these notes: whatever you don’t correct, they’ll believe.
