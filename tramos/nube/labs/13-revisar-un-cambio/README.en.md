---
original: e1b4e796f8bd
---
# Reviewing a change before it exists

The lab for class 13 of Cloud and container security. You need Python 3.9 or later. You don't need OpenTofu, `sudo`, a connection, a cloud account or to install anything. The organization, the provider “nube” and its files are invented. We wrote the plans by hand, in the shape OpenTofu documents. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `cambios` and work there. The practice says what each file does.
2. `python3 revisar.py PATH` runs your `reglas.py` on a plan, or on all those in a folder.
3. `python3 correr_pruebas.py` runs the cases in `mis_pruebas.json` through your rules.
4. `python3 comparar.py estado.json real.json` shows the differences between the state and what there is.
5. `sh check.sh FOLDER` tests everything. With one more word, `planes`, `reglas`, `pruebas` or `estado`, it tests only that. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected:

- **`respuestas.json`, `planes`**: in `crea` (created), `cambia` (changed) and `borra` (deleted), the full addresses, in any order. A replacement goes in `crea` and in `borra`, and not in `cambia`. `decision` is `pasa`, `frena` or `no se puede saber`; `pass`, `stop` and `can't be known yet` are valid too. `regla` is `almacenamiento`, `puerto`, `comodin` or `borrado`; if the plan passes, it is empty or `none`.
- **`reglas.py`**: each function returns `PASA`, `FRENA` or `NO_SE_SABE`. If a value that can't change the answer is missing, both are valid: answering anyway or saying it isn't known.
- **`mis_pruebas.json`**: for each rule, at least one case that stops and one that passes, about a resource that rule looks at. And one for `puerto` that can't be known. Whether the pair is alike is for you to check.
- **`respuestas.json`, `estado`**: the resource and the field that changed, the identities that read the password and the other file it is in. Naming Nahuel or not is equally valid.

Each line of the checker starts with `bien` (fine) or with `FALLA` (fail), and the one that fails says what to look at. It doesn't review your notes, your predictions or whether you decided to undo the change or write it down.

**What was cut down.** A real plan has more parts: the earlier state, the configuration, the outputs. It also has all the resources, and here we took out most of the `no-op` ones. The four rules look at four types and at the values that are known. The port one only recognizes `0.0.0.0/0` and `::/0`: two rules that open half the internet each would pass. The deletion one doesn't look at how long backups are kept. A plan that passes isn't approved: it still has to be compared with the request.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No such file` | The terminal is in another folder, or the name is different. Go into `cambios` with `cd` |
| `IndentationError` or `expected an indented block` | There is too little or too much indentation on the line it names. What goes inside the function has four spaces, and what goes inside an `if`, four more |
| `sin completar` (not completed) | That function still ends in `return None`, or some path doesn't reach any `return` |
| `TypeError: '<=' not supported` | You compared a port with a text. Use the numbers in `ADMINISTRACION`, without quotes |
| `Expecting...` or `Illegal trailing comma...` | The JSON has a sign missing or one too many. The message gives the line (`line`). It is usually a comma: it goes between two elements, and not after the last one |
| `No se entiende el caso` (the case isn't understood) | The case with that number has a field missing, or its name is written differently. Compare it with the first two |
| A policy with `calafate-*/*` passes | You looked for the `*` in the actions and not in the paths, or you asked whether the path is equal to `*` |
| A policy with `calafate-catalogo/*` stops | You looked for the `*` in the whole path. Use `deposito_de(ruta)` |

To go back to the start, copy the file from `inicial/` again.

Maintenance: `bash probar.sh` runs the programs, compares their output with what the class publishes and checks that `check.sh` accepts different correct answers and rejects the ones that don't comply. `probar.py`, `comprobar.py` and `solucion/` have the answers: don't open them before you finish.
