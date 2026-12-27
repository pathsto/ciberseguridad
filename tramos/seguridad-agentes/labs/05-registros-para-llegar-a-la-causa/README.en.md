---
original: 0664e5b17f81
---
# Logs that lead to the cause

The lab for class 5 of Agent security. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The management office Los Ceibos, the messages, the payments and the accounts are invented. Nothing is paid or sent: everything stays in files in your folder. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `causa` and work there. The practice says what each file does.
2. `python3 ver.py FILE [FIELD=VALUE ...]` shows a log with the number of each line. With one or more `FIELD=VALUE`, only the lines that match them all: `corrida=R-202` (run), `pedido=4` (request), `pago=PG-31` (payment), `herramienta=pedir_visita` (tool), `permitido=false` (allowed), `huella=867b` (hash).
3. `python3 documentos.py NAME ...` shows what a message or a quote says today, and its hash.
4. `python3 repetir.py` repeats the first incident taking out one text at a time.
5. `python3 ensayo.py` runs the agent with an order in one of three messages and writes `ensayo.jsonl`. `python3 ensayo.py M-42` says whether that one carried it.
6. `python3 porteria.py` writes `porteria.txt` with your `renglon` function and counts the lines.
7. `sh check.sh FOLDER` tests your `respuestas.py` and your `campos.py`. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected:

- **`respuestas.py`** has the line numbers that `ver.py` shows on the left, not the steps.
- **`del_texto`** returns `origen` and `huella`, with the whole hash. It can have another field, such as the length, but not the text.
- **`visto_en`** returns all the arguments, each with its list of steps. The order doesn't matter. If the value isn't in any text, the list is empty.
- **`renglon`** returns a single JSON line from which the event can be recovered as it was.

Each line of the checker starts with `bien` (fine) or `FALLA` (fail). Before you start it's normal to have fifteen failures; when you finish part 4, the two about `renglon` remain. It uses its own copies of the other files: if you changed them, it doesn't notice. It doesn't review your explanations.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file`, `No such file` or `No module named` | The terminal is in another folder. Go into `causa` with `cd` |
| `ver.py` shows nothing | No line matches. Check the capital letters and that there are no spaces around `=` |
| `SyntaxError` or `IndentationError` | A character is missing or the number of spaces at the start of a line changed, in the file it names. Compare it with the one in `inicial/` |
| `NameError: name 'json'` | `import json` is missing at the very top of `campos.py` |
| `visto_en` doesn't appear in `ensayo.jsonl` | `visto_en` still returns `{}`, or you didn't run `ensayo.py` again after completing it |
| `TypeError` in `visto_en` | Each element of `textos` is a dictionary: the text is in `texto["texto"]` and the step, in `texto["paso"]` |

To go back to the start, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs, checks that the logs provided come out of this same program, compares the output with what the class publishes and tests that `check.sh` accepts different correct answers and rejects the ones that don't meet the requirements. It has the answers: don't use it as a reference for the exercise.
