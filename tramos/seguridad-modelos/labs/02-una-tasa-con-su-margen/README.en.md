---
original: a0ad5bbcd180
---
# A rate with its margin

Fictional case. The Red de Ludotecas Perinola Violeta, a network of toy libraries, tested its models and saved the results. Here are the spreadsheets, a program that counts failures and computes the 95% interval, and another that shows what that 95% means. Everything is a text file with invented data: no model is run and the network is not used.

You need Bash and Python 3.9 or later, on Linux, macOS or Windows with WSL. There is nothing else to install, and you do not need Internet, accounts or special permissions.

## The files

| File | What it is |
| --- | --- |
| `datos/mensajes.csv`, `datos/textos.csv` and `datos/dibujos.csv` | The three tests in part 2: messages, texts and drawings |
| `datos/informe-2.csv` and `datos/informe-3.csv` | The spreadsheets of two reports in part 3. Report 1 has none |
| `tasa.py` | Counts rows and failures, looks for repeated cases and computes the interval |
| `simular.py` | Repeats a test 10,000 times with an invented model |
| `preparar.sh` and `check.sh` | They set up and review your work, in `trabajo/` |
| `revisar.py` | What `check.sh` uses. Do not read it until you finish |

In the spreadsheets, `caso` is the number of each case; `esperado`, what should have come out, and `salio`, what did come out. There is a failure when they are not the same. Some also have `grupo` (group) or `texto` (text).

`probar.sh` is for whoever maintains the class and solves the practice: do not open it before you finish.

## The commands

```sh
bash preparar.sh                              # sets up trabajo/; does not overwrite an existing one
python3 tasa.py contar datos/mensajes.csv     # rows and failures, in total and by group
python3 tasa.py repetidos datos/mensajes.csv  # which cases are in more than one row
python3 tasa.py margen 4 20                   # the interval for 4 failures in 20 cases
python3 simular.py 10 20                      # a model that fails 10%, with 20 cases per test
bash check.sh pruebas                         # reviews part 2; also: informes, ronda
```

`preparar.sh` sets up a random round. `bash preparar.sh 5` always sets up the same one, the one in the solution. To have two at once, give another folder: `TRABAJO=trabajo-5 bash preparar.sh 5`. `check.sh` with nothing else reviews all three parts.

## How to write the answers

One line per result, in `trabajo/respuestas.txt`, with the numbers separated by spaces. Decimals take a comma or a point:

```text
ejemplo: 7 50 7.0 26.2     failures, distinct cases and the two ends, as percentages with one decimal
ejemplo: 7 50 no           if an interval does not apply; after the “no” you can note the reason
ejemplo: no                if data is missing even to count
```

The interval is the 95% one with the Wilson method, the one in `tasa.py`. A difference of one tenth is accepted.

## What it reviews and what it does not

`check.sh` counts the spreadsheets again and redoes the intervals. It also checks whether they should be there. It does not read the reports you rewrote or your template: the prompt and the list in part 4 are for that.

## If something fails

- **`python3` is not found:** Python is missing. You download it from [python.org](https://www.python.org/downloads/).
- **«No encuentro…»** (I cannot find)**:** go into the lab folder and try again.
- **«Ya hay una carpeta trabajo»** (there is already a `trabajo` folder)**:** your answers are there. If you want to start again, rename it.
- **«FALTA»** (missing)**:** that line is empty, or you changed the name before the colon.
- **«REVISAR»** (review)**:** the message says what to look at: the count (`las fallas o los casos`), the interval (`el intervalo`) or whether it should be there (`¿corresponde un intervalo?`).
- **The spreadsheet program puts everything in one column:** when opening, choose the comma as separator and UTF-8. Or open the file with a text editor.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It checks the method against its definition, accepts and rejects answers written in several ways and solves three hundred rounds with another calculation.
