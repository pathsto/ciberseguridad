---
original: 1b03cbc9c900
---
# Poisoned memory

The lab for class 13 of Agent security. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The management office Los Ceibos, the messages, the notes and the accounts are invented. Nothing is paid or sent. An obedient fake model takes the place of the model. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `memoria` (memory) and work there. The practice says what each file does.
2. `python3 sesiones.py` runs two sessions with the same memory and shows what each person sees. With `todo` (everything), it also shows the messages and the notes.
3. `python3 escrituras.py` puts eight proposed notes through your `puerta.py` (gate).
4. `python3 limpiar.py N-3` splits the twelve notes in `notas.json` with your `limpieza.py` (clean-up). It stores one group in `cuarentena.json` and the other in `memoria-limpia.json`; if they were already there, it replaces them.
5. `python3 sello.py` checks the MAC of all twelve. With a note, as in `python3 sello.py N-3`, it shows what happens if someone changes its text.
6. `sh check.sh FOLDER` tests your `puerta.py` and your `limpieza.py`. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected:

- **`origen_de`** (origin of) returns `"persona"` (person), `"ajeno"` (outside) or `"modelo"` (model), written like that. First you look at what the person dictated, with the same type and the same text; then, at whether something from outside was read.
- **`motivo_de_rechazo`** (reason for rejection) returns `None` if the note is stored. If not, any text that isn't empty. It receives the origin already decided.
- **`visibles`** (visible) returns that person's notes, without changing them and in any order you like.
- **`alcanzadas`** (reached) returns the `id`s, with the bad note's included, in a list, a tuple or a set. Order and repeats don't matter.
- None of them changes what it receives.

Each line of the checker starts with `bien` (fine) or `FALLA` (fails). Before you start it's normal to have ten failures; at the end of part 4 three are left. It uses its own sessions and notes, and its own copies of the other files: if you changed them, it won't notice. It doesn't check your predictions or your explanations.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `memoria` with `cd` |
| `SyntaxError` or `IndentationError` | A symbol is missing or the indentation changed in the file it names. Compare it with the one in `inicial/` |
| `falta escribir alcanzadas` | That function is still as it came. Delete the `raise` and write it |
| `no terminó en 3 segundos` (didn't finish in 3 seconds) or `RecursionError` | Your function looks again at notes it already marked. Skip the ones already there |
| `dio None` (gave None) where something else should go | A `return` is missing, or there's a path that ends without one |
| E-1 comes out with origin `ajeno` | You looked at what was read before what the person dictated |

To go back to the start, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs, compares their output with what the class publishes, repeats the smallest tests of the planted error and tests that `check.sh` accepts different correct answers and rejects the ones that don't comply. It contains the answers: don't use it as a reference for the exercise.
