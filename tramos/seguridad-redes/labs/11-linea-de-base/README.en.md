---
original: c44d79df516a
---
# A baseline from fourteen days of flows

Fictional case. A music box workshop has a sensor on its router, which writes down what its hosts send. With fourteen saved days you describe the usual, compare it with day fifteen and find out what each difference means. The programs read files: none of them captures traffic or uses the network.

You need Linux or macOS, Bash and Python 3.9 or later. Nothing gets installed and no accounts or special permissions are needed. On Windows, WSL or a virtual machine with Linux will do.

## The files

| File | What it is |
| --- | --- |
| `linea.py` | `dias` gathers a host’s flows by day, `destinos` says who it talked to, `linea` works out the usual and `comparar` puts it next to another day. |
| `datos/historia.csv` | The flows from 17 to 30 November 2026. Outbound only: what each host sent. |
| `datos/dia-15.csv` | Those of 1 December. |
| `registros/` | Tasks, backups, updates and necessary destinations. They’re for part 4, and the practice has their translation. |
| `preparar.sh` | Creates `trabajo/`, with the answers file and another four hosts to decide on. |
| `check.sh` | Reviews what you wrote and says which line to look at. |

`revisar.py` and `datos.py` build the data: open them after part 5. `probar.sh` is for whoever maintains the class and solves the practice: don’t open it before you finish.

## Using it

From this folder:

```sh
bash preparar.sh
python3 linea.py dias datos/historia.csv oficina
nano trabajo/respuestas.txt
bash check.sh mano
python3 linea.py linea datos/historia.csv
python3 linea.py comparar datos/historia.csv datos/dia-15.csv
python3 linea.py destinos datos/dia-15.csv oficina
python3 linea.py dias trabajo/historia.csv A
bash check.sh ronda
```

In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. `bash preparar.sh 5` always sets up round 5. To start another one, rename `trabajo/`. `bash check.sh`, with nothing else, reviews both parts.

In `respuestas.txt`, the numbers can go without a separator (`2430906`) or with dots or commas for thousands, but with no spaces inside. The hours go in UTC, alone or with a hyphen: `06 12-21`.

`check.sh` says “todo coincide” when everything matches and “todavía no coincide” when something is still wrong. “Falta” means it’s missing, and “revisá” means review: `mediana` is the median, `mínimo` the minimum and `máximo` the maximum.

## The rules of this class

- The days are cut at midnight UTC, and a flow counts on the day and in the hour in which it started.
- Bytes and destinations are outside if they go over the maximum or don’t reach the minimum of the history.
- An hour is usual if it appears on half of the days or more. The hours are outside if there’s activity in one that isn’t usual.

## If something fails

- **“No such file or directory”** or **“No puedo abrir”** (I can’t open): you aren’t in the lab folder. `pwd` shows which one you’re in.
- **“A no aparece en trabajo/historia.csv”** (A doesn’t appear): that host has no flows in that file. It isn’t a failure.
- **“van tres números, sin espacios adentro”** (three numbers go here, with no spaces inside): the line has to read `oficina bytes 5200 4100 9800`, with your numbers.
- **“revisá mediana”** (review the median): with fourteen sorted values, it’s the average of the seventh and the eighth.
- **“está dos veces en respuestas.txt”** (it’s there twice): the empty line from the start was left along with another one with your answer. Keep one.
- **“Ya hay una ronda”** (there’s already a round): `preparar.sh` doesn’t overwrite your work. Rename `trabajo/`.

## Maintenance

`bash probar.sh` does the practice from end to end in a temporary folder, in less than a minute: it rebuilds the data and compares it, repeats the calculations by another path, checks that the three traps are there, accepts several ways of writing the same thing, rejects the wrong answers and solves 41 rounds. It also checks that the output published in the class is the output you get.

`datos.py` builds the flows, with made-up hosts and addresses. They aren’t captured traffic. The internet addresses are from ranges reserved for documentation.
