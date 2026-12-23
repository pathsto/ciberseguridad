---
original: 8900862c2653
---
# A noisy rule

Fictional case. At a kaleidoscope factory, rule 1000013 alerts every time an unencrypted HTTP request to the server `pedidos` has the text `admin` in the path. Here are its alerts for two weeks, already labelled, and a program that applies a change to them and counts what remains. Everything is a text file with made-up data: the program doesn’t look at any network or use Suricata.

You need Bash and Python 3.9 or later, on Linux, macOS or Windows with WSL. There’s nothing else to install, and you don’t need Internet, accounts or special permissions.

## The files

| File | What it is |
| --- | --- |
| `datos/semana-1.csv` | The alerts from 9 to 13 November 2026 |
| `datos/semana-1-problemas.csv` | That week’s problems, including those that had no alert |
| `datos/permitido.txt` | Who may request the administration section, and when |
| `datos/semana-2.csv` and `datos/semana-2-problemas.csv` | The following week. Don’t open them until part 5 |
| `cambios/` | The four changes you compare |
| `contar.py` | The program that applies a change and counts |
| `preparar.sh` and `check.sh` | They set up and review your work, in `trabajo/` |
| `revisar.py` | What `check.sh` uses. Don’t read it until you finish |

`probar.sh` is for whoever maintains the class and solves the practice: don’t open it before you finish.

## The commands

```sh
bash preparar.sh                                                     # sets up trabajo/; doesn’t overwrite an existing one
python3 contar.py ver datos/semana-1.csv                             # one alert per line
python3 contar.py aplicar cambios/a-precisa.txt datos/semana-1.csv   # the three numbers, before and after
bash check.sh ronda                                                  # reviews trabajo/respuestas.txt
bash check.sh cambio                                                 # reviews trabajo/cambio.txt
```

`bash preparar.sh 5` always sets up the same round, the one in the saved output. `check.sh` with nothing else reviews both.

## How to write a change

```text
# What follows a hash sign is a comment
cambio: ruta empieza /admin/
cambio: ruta contiene /admin/
cambio: excepto respaldos
cambio: excepto respaldos ruta /admin/respaldo
cambio: excepto gestion desde 11:00 hasta 20:00
cambio: limite 1 cada 60
cambio: apagar
```

- `ruta` (path): the alert stays only if the path starts with that text (`empieza`), or if it contains it (`contiene`).
- `excepto HOST` (except): silences that host. With `ruta`, only if the path is exactly that one. With `desde` (from) and `hasta` (until), only during those hours, in UTC; the `hasta` time is left out. They can be combined. The host goes by name or by address.
- `limite 1 cada N` (limit, 1 every N): after an alert, silences that host until N minutes have gone by. At exactly N it can alert again.
- `apagar` (turn off): never alerts.

You can put several lines. The order doesn’t matter: `ruta` is always applied first, then `excepto` and finally `limite`. That’s this lab’s way of counting; a real IDS may do it differently, and you have to look at its manual.

## What it reviews and what it doesn’t

`check.sh ronda` redoes the count with the alerts in your round. `check.sh cambio` requires that, in each of the two weeks, 12 alerts or fewer remain and no problem the rule was already seeing is missed. It also compares your numbers for week 1 and checks that the date is between 24 November 2026 and 23 May 2027.

It doesn’t know whether the reason is good, whether the scope is the smallest possible or whether there are problems nobody found.

## If something fails

- **`python3` isn’t found:** Python is missing. You download it from [python.org](https://www.python.org/downloads/).
- **«Ya hay una ronda en trabajo»** (there’s already a round in `trabajo`)**:** your answers are there. If you want to start again, rename that folder.
- **«no entiendo…»** (I don’t understand)**:** compare that line with the forms above. The message says the file and the line.
- **«FALTA»** (missing)**:** that line is empty or doesn’t have the three numbers.
- **«REVISAR B: perdidos»** (review the missed cases in B)**:** count again which problems on the list were left without any alert, including those that already had none.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It checks changes that work and changes that don’t, and redoes the count for three hundred rounds in another way. It doesn’t run Suricata.
