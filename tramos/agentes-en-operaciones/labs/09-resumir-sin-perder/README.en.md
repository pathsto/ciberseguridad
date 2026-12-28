---
original: 28df986cd4bd
---
# Summarizing without losing the fact that changes the decision

Fictional case. At Termas del Tatú Azul, a hot springs resort, an agent leaves a summary for each of the night’s alerts, and the person on call decides whether to phone Elsa Barrios. There are six cases with twelve events each. You’ll decide with the summary, decide again with the events and complete a control that looks for what can’t be missing. **There’s no model:** the summaries are returned by a fake model, a function with texts written beforehand. No program connects to anyone. The outside addresses are from ranges reserved for examples.

You need Python 3.9 or later. Nothing else is installed. On Windows, type `py` instead of `python3`; we haven’t tested it there.

## The files

They’re opened in this order:

| File | When | What it is |
| --- | --- | --- |
| `en/1-reglas.md` | Part 2 | The rules for deciding |
| `lista.txt` | Parts 2 and 4 | Your list: the facts and relationships that can’t be missing |
| `en/2-resumenes.md` | Part 3 | The six summaries |
| `decisiones.txt` | Parts 3 and 4 | Your decisions, before and after |
| `en/3-eventos.md` | Part 4 | The twelve events of each case |
| `control.py` | Part 5 | The two functions you complete |
| `revisar.py` and `check.sh` | Part 5 | They test your control with sentences from another place |
| `correr.py` | Parts 5 and 6 | Runs the summaries through your control |
| `mio.txt` | Part 6 | The summaries you write with your template |

`comun.py` reads the files and has `nombra` (names): you don’t need to change it. `en/referencia.b64` is the reference list, stored so that you don’t read it by accident; `python3 correr.py en referencia` shows it. `probar.sh` and `probar.py` are for whoever maintains the class. Without `en`, the programs use the `es` folder, in Spanish.

## How to write `lista.txt`

```text
case 1
fact         | id | item | what it is
relationship | id id | item they share | what it is
+fact        | id | item | something you added after seeing the events
fact         | - | | an absence: there's no event that shows it
# a line the program skips
```

The item goes as it is in the record: `successful`, `812`, `reservas`. Capitals and accents don’t matter. If it’s empty, the ids are enough. There are always three bars `|` per line.

In `decisiones.txt`, the first column accepts `escalate`, `don't escalate` or `missing`; the second, `escalate` or `don't escalate`.

## What `correr.py` shows

- **missing:** a line on your list that no sentence meets. It says where to look; it can be a false alarm.
- **by hand:** an absence, which the control doesn’t look for.
- **events it doesn't name:** the ids that don’t appear in the summary. Many aren’t needed.
- **Decisions:** `same`, `changed` (from escalate to don’t escalate, or the other way round) or `wasn't enough` (you had put `missing`).

## If something fails

- **`python3` or `py` isn’t found**: Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **`can't open file`**: the terminal is in another folder. Use `cd` to enter this lab’s folder.
- **“I don't understand these lines”**: a bar `|` is missing or extra, or the line doesn’t start with `fact` or `relationship`. The number is the line’s.
- **“Check these ids”**: a `?` is left, the id is from another case, a fact has more than one id or a relationship has only one.
- **“Complete decisiones.txt”**: a decision is missing, isn’t understood or you didn’t save the file. `missing` can’t go in the second column.
- **`IndentationError` or “cannot be loaded”**: a line has the wrong indentation. Inside a function it’s four spaces; inside a `for`, eight.
- **Everything comes out as `missing`**: run `python3 revisar.py en` first. If it says “All good”, see that the item is written as in the record.
- **“There are no sentences”**: in `mio.txt`, each sentence goes on a line that starts with a dash, under `case 1` or `case 6`.
- **You want to start again**: unzip the .zip again in another folder.

When you finish, you can delete the whole folder.

## Maintenance

`bash probar.sh` runs what the solution publishes in a temporary folder, in both languages, and compares the outputs. It also tests the control with other correct versions and with versions that have a mistake, and checks that the events are the same in Spanish and in English. It reads `clases/09-resumir-sin-perder`. It runs as a regular user and with no network.
