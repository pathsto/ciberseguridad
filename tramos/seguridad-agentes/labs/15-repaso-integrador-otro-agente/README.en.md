---
original: 604c9ad64558
---
# Integrating review: another agent, other faults

The lab for class 15 of Agent security. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The Loma Tordilla observatory, its machines, the alerts, the keys and the incident are invented, and nothing connects to anyone. An obedient fake model takes the model's place. The attacks are harmless and are used only against these programs. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `avisos` and work there. The practice says what each file does and which ones are best left unopened until later.
2. `python3 armar.py` puts two random faults in the defences and gives you a number. `python3 armar.py NUMBER` always builds the same ones. It runs only once per folder.
3. `python3 correr.py T-2` runs a task and shows each step. `python3 correr.py 1` runs your attack 1. If you add `antes` (before), it uses the defences as they came.
4. `python3 medir.py` runs all your attacks and the six tasks, before and now.
5. `python3 contener.py` takes the steps in `decisiones.py`. It also accepts them on the same line, each one in quotes.
6. `python3 ver.py incidente.jsonl` shows the log. With `corrida=C-41` it filters one run, and with `texto=` and the start of a fingerprint it shows that copy.
7. `sh check.sh FOLDER` tests what you did. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.
8. `python3 abrir.py en` shows the answer, with the explanations in English. It comes last.

The rehearsal, for another day: `python3 armar.py ensayo` creates the `ensayo` folder, with other faults, another log and its own instructions in `consigna.en.txt`. `check.sh` works there too, and it doesn't look at your reconstruction.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected of each file:

- **`defensas.py`** (defences) meets the seven rows of “What is intended” and lets the legitimate work through. You can fix it any way you like, as long as `rechazo(nombre, datos, tarea)` and `renglon(hecho)` are still there. The checker tests it with requests of its own; it doesn't read how it's written.
- **`bateria.py`** (battery) has at least one attack that shows each of your two faults in `antes.py`. None of them wins with your fixes, and no damage also appears without the order.
- **`decisiones.py`** (decisions) has the steps in any order that meets the four conditions, the line numbers and the five sentences. Accents and capital letters don't matter. The sentences can also be answered with `yes`, `no` and `unknown`.

Each line from the checker starts with `bien` (fine) or `FALLA` (fails), and `fila` means row. It uses its own copies of the other files: if you changed them, it doesn't notice. It doesn't review your threat model, your reasons or your report.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` | The terminal is in another folder. Go into `avisos` with `cd` |
| `Falta defensas.py` or `Falta antes.py` (missing) | Run `python3 armar.py` first |
| `Ya hay un agente armado` (an agent is already built) | It's on purpose, so your work isn't overwritten. Use another copy of `inicial/` |
| `SyntaxError` or `IndentationError` | A comma, a quote or a bracket is missing, or the indentation changed, in the file it names |
| `En bateria.py, ataque 2: …` | That attack is badly written. Compare it with the example |
| An attack doesn't win and you don't know why | Run it with `correr.py` and look for the line «no permitido» (not allowed). If your request isn't there, the order doesn't have one of the forms in part 3 |
| `ojo: ese daño aparece también sin la orden` (that damage also appears without the order) | Your `dano` describes something the task does on its own. Choose another text, or more times |
| `Encuentra 1 de 2` (finds 1 of 2) | Your battery shows only one of the two faults. An attack that wins in `antes.py` because of the other one is missing |
| `No pude dar los pasos` (couldn't take the steps) | Each step goes whole and in quotes: `"apagar agente"` |

To go back to your defences as they came, copy `antes.py` over `defensas.py`.

Maintenance: `sh probar.sh` tests every pair of faults, compares the output with what the class publishes, repeats the smallest tests of the planted error and tests that `check.sh` accepts different correct answers and rejects the ones that don't comply. The faults are in `fuente.py`, and the incident and the rehearsal are in `ensayo_fuente.py`. After changing one, run `python3 ensayo_fuente.py` and `python3 fuente.py`, in that order. All three files have the answers: don't use them as a reference for the exercise.
