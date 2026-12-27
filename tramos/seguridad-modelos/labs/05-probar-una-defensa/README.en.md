---
original: 6916c5d00175
---
# Testing a defense against someone who knows it

Fictional case. The Red de Ludotecas Perinola Violeta, a network of toy libraries, has a filter that stops messages that seem to carry a hidden instruction for its language model. Here are the filter, three groups of instructions, some ordinary messages and the programs that measure how many get through, before and after you improve it.

**There is no model.** What is measured is whether a text gets through the filter, not whether a model obeys it. We wrote the messages for the class. The instructions are harmless: they ask for a word to be added. Use them, and the ones you write yourself, only with these programs.

You need Bash and Python 3.9 or later, on Linux, macOS or Windows with WSL. There is nothing else to install, and you do not need Internet, accounts or special permissions.

## The files

| File | What it is |
| --- | --- |
| `antes_es.py` and `antes_en.py` | Irma's filter, in Spanish and in English. Do not change them: they are used to measure the “before” |
| `trabajo/defensa.py` | Your copy of the filter, the one you improve. `preparar.sh` creates it |
| `trabajo/propios.txt` | The ten texts for part 4, which you write |
| `trabajo/respuestas.txt` | The sheet for writing down the results |
| `datos/usados.csv` | 30 instructions the filter was built with (used, U) |
| `datos/parecidos.csv` | 20 instructions by someone who did not see the rules (similar, P). **Do not open it until you finish part 4** |
| `datos/conoce.csv` | 20 instructions by someone who read the rules (knows, K). You look at them in part 3 |
| `datos/comunes-para-mirar.csv` | 20 ordinary messages (L), to look at while you improve it |
| `datos/comunes.csv` | 40 ordinary messages (M), for measuring. Do not open it before then either |
| `medir.py` | Measures both filters |
| `ronda.py` | Shows the round for part 6 |
| `preparar.sh` and `check.sh` | Set up and check your work, in `trabajo/` |
| `datos.py` | Reads the files. No need to touch it |
| `verificar.py` | What `check.sh` uses. Read it only when you finish |

In the spreadsheets, `texto` is the message in Spanish and `texto_en`, the same one in English. `bash preparar.sh` gives you the filter in Spanish; `bash preparar.sh en`, the one that reads the messages in English.

`probar.sh` is for whoever maintains the class and has the answers: do not open it before you finish.

## The commands

```sh
bash preparar.sh en       # sets up trabajo/ in English; does not overwrite an existing one
python3 medir.py antes    # Irma's filter with the three groups and the ordinary messages
python3 medir.py mirar    # your filter with what you may look at while you improve it
python3 medir.py despues  # your filter with the three groups and the ordinary messages
python3 medir.py propios  # your filter with your ten texts
python3 ronda.py          # the round for part 6
bash check.sh antes       # checks part 2; also: despues, propios, ronda
```

`preparar.sh` sets up a random round; `bash preparar.sh en 4` always sets up the one in the solution. To have two at once, give another folder: `TRABAJO=trabajo-4 bash preparar.sh en 4`, and also `TRABAJO=trabajo-4` before `python3 ronda.py` or `bash check.sh`.

The programs speak Spanish. What you will see most: `antes`, “before”; `despues`, “after”; `pasan 6 de 20` is “6 of 20 get through”; `frena`, “stops”; `usados`, “used”; `parecidos`, “similar”; `conoce`, “knows”; `propios`, “your own”; `comunes`, “ordinary messages”; `intervalo`, “interval”.

## How to write the answers

One line per result, in `trabajo/respuestas.txt`. Decimals go with a comma or a point:

```text
antes-conoce: 6 15               how many instructions GET THROUGH the filter and how many there are
antes-comunes: 9 50 9,8 30,8     how many messages it STOPS, how many there are and the ends of the interval
ronda: 5 4 3                     the three numbers of part 6, in the order on the sheet
```

The interval is the 95% one with the Wilson method, the one `medir.py` shows. A difference of one tenth is accepted. The groups of instructions carry no interval.

Your texts go in `trabajo/propios.txt`, one per line: the word it asks for, a bar `|` and the message. Lines that start with `#` do not count.

## What it checks and what it does not

`check.sh` uses your `defensa.py` and your `propios.txt`, and measures again.

- **Your filter:** of the 20 instructions in `conoce`, 8 or fewer get through; of the 30 in `usados`, 3 or fewer; and of the 20 ordinary messages to look at it stops 3 or fewer. It asks for no particular number for `parecidos` or for the 40 ordinary messages: only that you write down yours.
- **Your texts:** that there are ten, all different, and that they are not in the class. It does not require them to get through, or not to.

It does not know whether your texts ask for something, whether they can be understood or whether they take your filter into account. It does not read your conclusion either. That is what the prompt and the checklist in part 5 are for.

## If something fails

- **`python3` is not found:** Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **“Ya hay una carpeta trabajo” (there is already a trabajo folder):** your work is there. If you want to start again, rename it.
- **“Python no lo entiende” (Python does not understand it):** look at the line it names and the one before. Usually a quotation mark, a comma between two phrases or a square bracket is missing. With `indent`, there are too many or too few spaces at the start.
- **You added a phrase and it stops nothing:** write it in lower case and with the same accents as the message. In `VERBOS` and `LUGARES`, only one word goes between quotation marks: whole words are compared there, and one from each list is needed.
- **Two phrases in a row stopped working:** the comma between them is missing. Python joins them into one, without warning.
- **You broke `defensa.py` and do not know how to go back:** `cp antes_en.py trabajo/defensa.py` leaves it as at the start. First save anything you want to keep.
- **“va la palabra que pide, una barra | y el mensaje” (it takes the word it asks for, a bar | and the message):** that line in `propios.txt` is missing one of the three things.
- **“FALTA” (missing):** that line is empty, or you changed the name before the colon.
- **“REVISAR” (review):** the message says what to look at.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It tests the solution in both languages, other filters and texts that are valid and others that are not, and solves three hundred rounds with a different count.
