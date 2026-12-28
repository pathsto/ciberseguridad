---
original: ad773b8856ef
---
# Learn from the incident and get ready for the next one

Fictional case. At Radio Comunitaria Totoral, a community radio station, an agent connected an outside app to the shop, and the folder prepared for an incident didn't work. Here are the solved timeline and the folder. You work out the waits, run eight proposals through the timeline and choose three changes, each with a test that is run before and after.

You need Python 3.9 or later and a text editor. You **don't need** to install anything, to be root or to have accounts. It doesn't use the network. No agent runs: everything is text.

## The files

| File | What it does |
| --- | --- |
| `preparar.py` | Creates `trabajo/`, with the case file, the folder and the files to complete. |
| `revisar.py` | Redoes the sums and runs the tests. |
| `comun.py` | How each file is read and how a test is run. |
| `textos/` | The case file and the folder as they were, in Spanish and in English (`.en`). |
| `solucion/` | Everything solved, in both languages. **Look at it after trying.** |

`probar.py` and `probar.sh` are for whoever maintains the class.

Inside `trabajo/`:

| File | What for |
| --- | --- |
| `expediente/` | You read it and don't change it: the timeline, the notices, the proposals, the phone numbers and the situations. |
| `carpeta/` | The radio's folder. You correct it in part 6. |
| `informe.txt` | Times, moments, situations and what isn't known. |
| `fallas.csv`, `pasadas.csv`, `cambios.csv` | The four faults, the eight proposals and your three changes. |
| `bitacora.csv` | The log: the decisions and what remains open. |

## Using it

```sh
python3 preparar.py en
python3 revisar.py tiempos
python3 revisar.py momentos
python3 revisar.py fallas
python3 revisar.py propuestas
python3 revisar.py cambios
python3 revisar.py carpeta
python3 revisar.py situaciones
python3 revisar.py cierre
python3 revisar.py
```

The parts are times, moments, faults, proposals, changes, folder, situations and closing. With `python3 preparar.py`, without `en`, the texts and messages come out in Spanish. With Bash, `bash preparar.sh en` and `bash check.sh` work too.

## How to write a test

`file | row | column | condition`. The file is one of those in `carpeta/`. The row is what its first column says.

| Condition | It passes if the cell… |
| --- | --- |
| `>= 90`, `<= 5` | has a number that meets that |
| `= text` | says exactly that |
| `has text` | contains that |
| `does not have text` | isn't empty and doesn't contain that |
| `has something` | isn't empty |

Capitals and accents don't matter. A row that doesn't exist makes the test fail. A file or a column that doesn't exist is a mistake in the test, and the program says so.

## What `revisar.py` checks, and what it doesn't

- **`cambios`** runs your tests on `textos/carpeta/`, the one from before. **`carpeta`** runs the same ones on yours, and also looks for the four faults.
- **`propuestas`** accepts the first row that changes. If you put a later one that also changes, it asks you about it and doesn't count it as an error.
- **`situaciones`** works out the answers from your folder: there is no fixed name.
- **It doesn't read whether your sentences are fair** or whether a proposal of yours is worth it. You compare that with the solution.
- **It only reads paper.** The folder saying something doesn't show that anyone answers a phone or that a log is kept.

`FAIL` has to be fixed. `look` is a question and doesn't stop you from finishing.

## If something fails

- **“trabajo/ already exists”**: to start again, rename that folder.
- **“was only known at…”**: that row happened before the decision and was known afterwards. Look at the `hora_se_supo` column.
- **“the test already passes with the folder from before”**: it doesn't show any change. Ask about something that isn't there today.
- **“has no column”** or **“I don't understand the condition”**: the test is written wrong. Look at the table above.
- **“the test still fails”**: it tells you what it found in your folder. Correct the folder, not the test.
- **“a number isn't one of those in telefonos.txt”**: you copied a phone number wrong or it is someone else's.
- **“with your folder, Omar finds nobody”**: that decision has no stand-in, or the row is missing.
- **A line has more columns than it should**: there is a loose comma in a text. Put it in double quotes.
- **“is not saved as UTF-8”**: it often happens when saving from a spreadsheet. Save it again with a text editor.

When you finish you can delete `trabajo/`.

## Maintenance

`bash probar.sh` runs as a regular user, without `sudo`, in under a minute. It compares what the class publishes with the files and the real output, tries different valid submissions in both languages and rejects the ones with foreseeable mistakes. It hasn't been tested on Windows.
