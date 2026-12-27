---
original: 081e1ce74280
---
# Which task to give an agent, and which not

Fictional case. Termas del Tatú Azul, a hot springs resort, wants to give an agent security work, and twelve tasks have to be decided. The task cards are in the class’s practice. Here are the table to fill in and a program that compares it with the class’s order. **No program uses a model or connects to anyone:** here the work is decided, not done.

You need Python 3.9 or later, on Linux, macOS or Windows. Nothing else is installed. On Windows, type `py` instead of `python3`; we haven’t tried it there.

## The files

| File | What it is |
| --- | --- |
| `tabla.txt` | Your threshold and your twelve tasks. You fill it in |
| `decidir.py` | The class’s order in twenty lines. Worth reading |
| `revisar.py` and `check.sh` | With `datos`, they compare what you copied with the cards. With nothing, they compare your decisions too. With `subir T-01`, they show what happens if checking that task takes more minutes |
| `comun.py` | Reads the table. No need to change it |
| `huellas.json` | The facts from the cards, stored as hashes so that they aren’t read by accident. It isn’t a protection |

`probar.sh` has the answers: leave it for the end.

## What the table accepts

- Answers can go in Spanish or in English: `sí` or `yes`, `fijo` or `fixed`, `propone` or `proposes`. The names on the left aren’t changed.
- `umbral` is a whole number from 20 to 100.
- `vuelta` takes a single fact from the card and its new value, for example `hacer = 90`.
- If you’d rather leave the model less than the order gives, add to that task a line `me aparto:` with the reason. Leaving it more isn’t accepted.
- Some facts aren’t reviewed because they change no decision in the case, such as `recorrido` where a rule is enough. There, any answer in the required form is accepted.

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **`can't open file`**: the terminal is in another folder. Go into this lab’s folder with `cd`.
- **«Primero fijá el umbral»**: the number is missing on the `umbral:` line, or you didn’t save the file.
- **«no lo entiendo»**: that line of `tabla.txt` doesn’t have the form `name: value`, or the name was changed. What you write goes on a single line.
- **«no es lo que dice la ficha»**: go back to the card and find the sentence about that fact.
- **«decidiste otra cosa que el orden»**: your decision isn’t the one the order gives; look at the last column and compare it with your facts. **«es más prudente que el orden»**: that’s allowed; add `me aparto:` with the reason. **«el orden decide lo mismo»**: that `vuelta` doesn’t change the decision.
- **You want to start again**: unzip the .zip again in another folder.

When you finish, you can delete the whole folder.

## Maintenance

`bash probar.sh` does the practice in a temporary folder, which it deletes on exit, and tests the checker with valid and invalid tables. It runs as a regular user and with no network.
