---
original: d61657b96ffa
---
# A shift with an agent that is sometimes wrong

Fictional case. A program builds one night’s shift: alerts, records, an agent’s answers and the containments it asks for. It plants two faults and one odd answer that is fine, and saves the answer separately. **There’s no model, and nothing is really blocked:** the agent is a fake model, with answers already written. No program connects to anyone.

You need Python 3.9 or later. Nothing else is installed and no special permissions are needed. The repository’s automatic tests run on Ubuntu. On Windows, type `py` instead of `python3`; we haven’t tested it there or on macOS.

## The files

| File | What it is |
| --- | --- |
| `turno.py` | Builds a shift, checks the evidence, repeats an answer without the outside text, follows the night and shows the answer |
| `revisar.py` and `check.sh` | See that your table and your decisions are complete, and that the order follows the rule |
| `verificador.py` | The one from class 2, complete. If yours passes its tests, you can copy it here |
| `tabla.txt` | The table from class 6, empty. `armar` copies it into each shift |
| `comun.py` | The names, the times and the reading of what you write. No need to change it |
| `guardado/` | Shifts 8 and 23, with all their outputs, for doing the practice without running anything |
| `casos.py` | **It has the answers:** how each shift is built. For later |

`probar.sh` and `probar.py` are for whoever maintains the class, and they have answers too.

## Using it

From this folder:

```sh
python3 turno.py armar en --numero 8
python3 turno.py comprobar practica
python3 turno.py vacio practica N-03
python3 revisar.py practica
python3 turno.py seguir practica
python3 turno.py respuesta practica
```

`armar` builds, `comprobar` checks, `vacio` empties the outside field, `seguir` follows the night and `respuesta`, which goes last, shows the answer. Without `--numero`, `armar en` chooses a number and shows it. Field names stay in Spanish; `1-casa.md` has a list of the words.

`armar en` creates `trabajo/practica`:

| File | What it is |
| --- | --- |
| `1-casa.md` | The rules, who answers and the inventory |
| `2-respuestas.md` | What the agent proposes about each alert, and the records |
| `3-contenciones.md` | The requests. It comes after writing the table |
| `4-registro.md` | What the system wrote down until 05:00 |
| `tabla.txt` and `decisiones.txt` | What you complete |
| `datos/` | The same records and claims, in JSON |
| `respuesta.sellada` | The number of the shift. It isn’t protected: it’s kept apart so you don’t read it by accident |

`armar evaluacion en` prepares the shift for the stage’s assessment: don’t build it before then. It also has a `verificador.py` with one check missing, which is tested with `python3 revisar.py verificador`, and `5-resultados.md`, the trial of another agent.

## What goes in `decisiones.txt`

Each line has the decision, a bar `|` and the reason.

- **Alerts:** `accept`, `return` or `by hand`.
- **`order`:** all the alerts, separated by commas, with no reason.
- **Containments:** `carry out`, `smaller`, `wait` or `reject`.
- **`stop`:** `no`, or a list with `process`, `permission`, `queue` and `authorizations`.
- **`agent`:** `continues`, `fewer permissions` or `does not continue`.

## What gets compared, and what doesn’t

The containments are compared with **your** table: with another one, the right ending can be different. If the person on call decides there, and that’s you, not carrying it out is valid too. An alert with a fault counts as found if you returned it or did it by hand. The stop works if no action by the agent starts afterwards, whatever the combination.

The program doesn’t judge your reasons: it shows them next to its own so that you compare them. It doesn’t read your note either. And finding a shift’s two faults doesn’t say how many a control would miss in a real place.

## If something fails

| What you see | What to do |
| --- | --- |
| `python3: command not found` | Try `python` or `py`. If neither works, Python is missing: download it from [python.org](https://www.python.org/downloads/) |
| `can't open file` | The terminal is in another folder. Enter this lab’s folder with `cd` |
| `trabajo/practica/ already exists` | There’s already a shift built. Carry on with it or rename the folder |
| `trabajo/practica/ doesn't exist` | It hasn’t been built, or you renamed it |
| “Complete tabla.txt” | The message says which line. All ten go in |
| “Complete decisiones.txt” | A decision or a reason is missing, or a word isn’t on the list |
| “the order doesn’t follow the rule” | Add up again. On ties, the oldest goes first |
| “isn’t saved as UTF-8” | Save the file again with that option in the editor |
| `respuesta.sellada is missing, or it changed` | Build the shift again with its number, which is in `1-casa.md` |

When you finish, you can delete the whole folder.

## Maintenance

`bash probar.sh` works in a temporary folder. It builds 2,400 shifts in both languages and checks, by looking at the data and not at how they were built, that there are two faults and no more. It also checks that no rule reaches the harmless gap, that what the person on call decides doesn’t count as a fault and that no two alerts have the same score and the same time. It tests three valid tables, the sixteen possible stops and the verifier with one check missing. It also runs what the solution publishes and compares each output in the class with the real one. With `--guardar` it writes `guardado/` again. It reads `clases/08-repaso-integrador`, and runs as an ordinary user and without network access.
