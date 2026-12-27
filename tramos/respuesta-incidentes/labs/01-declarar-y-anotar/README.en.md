---
original: 8fd920cb012b
---
# Four cases and thirty messages

Fictional case. Radio Comunitaria Totoral is run by three people and an AI agent. You practise declaring an incident and keeping its log. Everything reads local files: the network isn't used and your computer isn't looked at.

You need Python 3.9 or later. Nothing is installed and no accounts or special permissions are needed. The repository's automatic tests run on Ubuntu 24.04. It hasn't been tested on Windows or macOS.

## The files

| File | What it is |
| --- | --- |
| `radio.py` | Prepares the practice and shows the texts when it's time. |
| `revisar.py` | Checks what you wrote. It has the answers: open it after you finish. |
| `comun.py` | What both of them use: how each file is read. |
| `textos/` | The radio's table, the four cases, the chat and the questions. If you open them early, you lose the practice. |
| `solucion/` | The declarations, the log and the answers of the solution. For later. |

`preparar en` creates `trabajo/` (work), with four files to complete: `tabla.txt` (table), `declaraciones.txt` (declarations), `bitacora.csv` (log) and `respuestas.txt` (answers). The English texts end in `.en.txt`. Without `en`, the practice is prepared in Spanish.

`probar.sh` and `probar.py` are for whoever maintains the class: don't open them before you finish.

## Using it

From this folder:

```sh
python3 radio.py preparar en
python3 revisar.py tabla
python3 radio.py tabla
python3 radio.py momento 1
python3 revisar.py declaraciones
python3 revisar.py filas
python3 radio.py chat 1
python3 revisar.py bitacora
python3 radio.py cerrar
python3 revisar.py respuestas
```

`momento` (moment) and `chat` take 1, 2 or 3. With Bash, `bash preparar.sh en` and `bash check.sh` also work; the second one, with nothing else, checks all four things. To start again, rename `trabajo/`.

## What `revisar.py` checks

- **`tabla`:** that each level has a row, who is brought in, who authorises a cut and how often it is checked. It has no opinion on your rows.
- **`declaraciones`:** that each level cites a row of your table, that exactly one person leads and not on their own account, and that the check falls within the minutes in your table.
- **`filas`** (rows): puts together the moments that cite the same row, for you to compare.
- **`bitacora`:** the times, the messages cited, the corrections, who leads at each moment and the four traps.
- **`respuestas`:** that each one matches the chat **and** comes from the entries you cite.

`FAIL` has to be fixed. `look` is a question and doesn't stop you from finishing. The program looks for words, numbers and times: it doesn't read whether your sentences are true. You compare that with the solution.

## If something fails

- **“can't open file”** or **“No such file or directory”**: you aren't in the lab folder. `pwd` shows which one you're in.
- **“I can't find trabajo/…”**: you haven't run `preparar en`, or you renamed a file. If `trabajo/` doesn't exist yet, this message appears in Spanish: «No encuentro trabajo/…».
- **«Ya existe trabajo/»** or **“trabajo/ already exists”**: `preparar` doesn't overwrite what you did. Rename the folder.
- **“First complete your table”**: the radio's table and the cases are shown when yours has all its information.
- **“First declare moment…”**: the next one is shown when the previous one has `se sabe` and `estado` in all four cases.
- **“has N columns and there must be 9”**: a comma is missing or extra, or a text with commas isn't in double quotes. A line without a correction ends in a comma.
- **“Did you convert the time to UTC?”**: add three hours to the time in the chat.
- **A spreadsheet changed the times:** when opening `bitacora.csv` with a spreadsheet, choose text for every column. A text editor doesn't have that problem. Commas or semicolons are accepted.
- **“I can't find who leads…”**: the word and the name go together, in a `decision`: `Dirige marta`.
- **“it is right, but it does not come from the entries you cite”**: check the numbers in `entradas`. If the entry doesn't say it, it was missing: add another at the end.

## Maintenance

`bash probar.sh` goes through the practice end to end in a temporary folder, in under a minute. It uses the published solution in both languages, tries other valid submissions and rejects the ones with the foreseeable mistakes. It doesn't touch `trabajo/`.
