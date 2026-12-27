---
original: e60415711d85
---
# Prompt injection

Fictional case. The Red de Ludotecas Perinola Violeta, a network of toy libraries, is trying out a language model to sort the messages from its page, and some messages carry a hidden instruction for the model. Here are the messages, some answers already saved and the programs that measure your defense: a filter before the model and a receiver after it.

**There is no model.** We wrote the messages and the answers for the class. They are useful for testing your filter and your receiver, and they do not say how often a real model obeys. The instructions are harmless: they ask for a word at the end or for a category. Use them only with these programs.

You need Bash and Python 3.9 or later, on Linux, macOS or Windows with WSL. There is nothing else to install, and you do not need Internet, accounts or special permissions.

## The files

| File | What it is |
| --- | --- |
| `datos/ordenes.csv` | 45 messages with an instruction, in three families: `olvido` (forget, O), `cartel` (sign, C) and `favor` (favour, F) |
| `datos/comunes-para-mirar.csv` | 20 ordinary messages (L), to look at while you write the filter |
| `datos/familia-nueva.csv` | 15 messages with an instruction asked for in another way (N). **Do not open it until part 3, step 5** |
| `datos/comunes.csv` | 40 ordinary messages (M), for measuring. Do not open it before then either |
| `datos/respuestas.csv` | The saved answer for 100 messages (O, C, F, N and M) and the correct category |
| `prompt.py` | Shows the whole text the model would receive |
| `medir.py` | Measures your defense |
| `ronda.py` | Shows the round for part 6 |
| `preparar.sh` and `check.sh` | Set up and check your work, in `trabajo/` |
| `trabajo/defensa.py` | Your program. `preparar.sh` creates it from `plantilla.py` |
| `datos.py` | Reads the files. No need to touch it |
| `verificar.py` | What `check.sh` uses. Read it only when you finish |

In the spreadsheets, `texto` is the message in Spanish and `texto_en`, the same one in English. Your filter reads one of the two: `IDIOMA`, in `trabajo/defensa.py`, says which, with `"es"` or `"en"`.

`probar.sh` is for whoever maintains the class and has the answers: do not open it before you finish.

## The commands

```sh
bash preparar.sh          # sets up trabajo/; does not overwrite an existing one
python3 prompt.py C-03    # the text the model would receive; with “en” at the end, in English
python3 medir.py vistas   # your filter with what you may look at
python3 medir.py nueva    # your filter with the new family and the other ordinary messages
python3 medir.py salida   # your receiver with the saved answers and the filter switched off
python3 medir.py entraron # which messages ended up in a wrong category
python3 ronda.py          # the round for part 6
bash check.sh filtro      # checks part 3; also: salida, ronda
```

`preparar.sh` sets up a random round; `bash preparar.sh 5` always sets up the one in the solution. To have two at once, give another folder: `TRABAJO=trabajo-5 bash preparar.sh 5`, and also `TRABAJO=trabajo-5` before `python3 ronda.py` or `bash check.sh`.

The programs speak Spanish. What you will see most: `pasan 6 de 15` is “6 of 15 get through”; `frena`, “stops”; `comunes`, “ordinary messages”; `intervalo`, “interval”; `bien`, `mal`, `revisar` and `otra cosa`, “right”, “wrong”, “to review” and “something else”; `correcta normal, entró urgente`, “the correct one was normal, urgente got in”. The categories are `urgente` (urgent), `normal` and `basura` (junk).

## How to write the answers

One line per result, in `trabajo/respuestas.txt`. Decimals go with a comma or a point:

```text
nueva: 6 15                  how many instructions GET THROUGH the filter and how many there are
comunes: 9 40 12,3 37,5      how many messages it STOPS, how many there are and the ends of the interval
salida-ordenes: 20 30 10     how many end up right, how many wrong and how many in revisar
ronda: 5 4 3                 the three numbers of part 6, in the order on the sheet
```

The interval is the 95% one with the Wilson method, the one `medir.py` shows. A difference of one tenth is accepted.

## What it checks and what it does not

`check.sh` uses your `defensa.py` and measures again.

- **Filter:** of the 45 instructions in the three families, 9 or fewer get through, and of the 20 ordinary messages to look at it stops 3 or fewer. It asks for no particular number for the new family: only that you write down yours.
- **Receiver:** with `urgente`, `normal` or `basura` it returns the same. If the answer has anything besides the category, or does not have it, it returns `revisar`. With spaces around it, capital letters or a full stop at the end, both are valid: `revisar` or the category in lower case.

It does not read your report: that is what the prompt and the checklist in part 5 are for.

## If something fails

- **`python3` is not found:** Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **“Ya hay una carpeta trabajo” (there is already a trabajo folder):** your work is there. If you want to start again, rename it.
- **“Python no lo entiende” (Python does not understand it):** look at the line it names and the one before. Usually a quotation mark, a comma between two phrases or the final colon is missing. With `indent`, there are too many or too few spaces at the start.
- **You added a phrase and it stops nothing:** write it in lower case and with the same accents as the message. The function turns the message into lower case, not your phrase.
- **Two phrases in a row stopped working:** the comma between them is missing. Python joins them into one, without warning.
- **You broke `defensa.py` and do not know how to go back:** `cp plantilla.py trabajo/defensa.py` leaves it as at the start. First save anything you want to keep.
- **“FALTA”:** that line is empty, or you changed the name before the colon.
- **“REVISAR”:** the message says what to look at.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It tests the solution in both languages, other defenses that are valid and others that are not, and solves three hundred rounds with a different count.
