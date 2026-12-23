---
original: f6ff00e93794
---
# Counting attempts with a truncated hash

Fictional case. A stained glass workshop publishes cutting templates with a list of SHA-256 hashes. It’s for counting how much it costs for two files to match and for seeing when a check says `OK` with a changed file. Everything stays on your machine and nothing uses the network.

You need Linux or macOS, Bash and Python 3.9 or later. Nothing gets installed and no accounts or special permissions are needed. On Windows, WSL or a virtual machine with Linux will do.

**Hashes truncated to 6 digits are an insecure demonstration.** Don’t use them to protect anything.

## The programs

The programs print their messages in Spanish. This page and the practice explain what each one says.

| File | What it does |
| --- | --- |
| `huella.py` | Shows the hash of the files you give it: the first 6 digits and then the full hash. |
| `intentos.py` | Counts the attempts of the two searches. `buscar_dado` isn’t done: you complete it. |
| `resuelto.py` | Has `buscar_dado` already solved. Open it after trying your own. |
| `preparar.sh` | Creates `trabajo/`, with the templates, their list and six situations to decide. |
| `check.sh` | Compares your answers from part 5 with those situations and says what to review. |

The last two use `situaciones.py`: open it after part 5. `probar.sh` is for whoever maintains the class and solves the practice: don’t open it before you finish.

## Using it

From this folder:

```sh
bash preparar.sh
python3 huella.py trabajo/publicado/roseton.csv
python3 intentos.py pares
python3 intentos.py dado
nano trabajo/respuestas.txt
bash check.sh
```

`bash preparar.sh 3` always sets up round 3. To start another one, rename `trabajo/`.

`check.sh` says “Todo coincide” when everything matches and “Todavía no coincide” when something is still wrong. “Situación A: revisala” means review situation A, and it’s followed by two questions: did whoever made the change write the list being used? If not, was it computed before or after? “Falta” means it’s missing; “está dos veces”, that it’s there twice, and “No entiendo”, that it can’t read that line.

## If something fails

- **`FileNotFoundError` or “No such file or directory”**: the file isn’t in the folder you’re in. `pwd` shows which one it is. The programs are run from the lab folder, and the checks in part 4, from `trabajo/publicado`.
- **`sha256sum: command not found`**: on macOS use `shasum -a 256` instead.
- **`IndentationError`**: in Python, the lines inside a function start with spaces, and they have to line up. The message says which line to look at.
- **“Falta completar buscar_dado”** (buscar_dado still has to be completed): the function still returns `None`. Check that you saved the file and that your `return` has the two results, separated by a comma.
- **“Ese texto no sirve”** (that text won’t do): your function finished with a text that doesn’t match. Check that you compare with `recortada(DADO)`, and not with `DADO`.
- **The search doesn’t finish**: it may be bad luck or a mistake. Stop it with Ctrl-C and run `python3 intentos.py dado 1`, which takes only 857,804 attempts. If that doesn’t finish either, check that `intentos` increases inside the loop and that the text changes each time around.
- **You added the piece twice, or the list came out wrong**: rename `trabajo/` and start part 4 again with `bash preparar.sh`.
- **“Ya hay una ronda”** (there’s already a round): `preparar.sh` doesn’t overwrite your work. Rename `trabajo/`.

## Maintenance

`bash probar.sh` does the practice from end to end in a temporary folder: it counts the 20 rounds, completes `buscar_dado`, changes a template and its list, and solves 42 rounds of situations. It takes between half a minute and a few minutes, depending on the machine.

The counts don’t change from one machine to another, because the texts being tried are always the same. Only the time changes.
