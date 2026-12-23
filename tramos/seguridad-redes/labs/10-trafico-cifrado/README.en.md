---
original: 788773790522
---
# What can be claimed about four encrypted connections

Fictional case. A workshop repairs accordions and keeps records of what crosses its network: flows, name queries, the start of TLS, requests to the proxy and what a backup program logs. The content is encrypted. With those lines you practise saying what is proven, what is a clue and what isn’t known. Everything is made up: no record came from a network, and the programs only read files. They don’t capture, decrypt or open connections.

You need Linux or macOS, Bash and Python 3.9 or later. Nothing gets installed and no accounts or special permissions are needed. On Windows, WSL or a virtual machine with Linux will do.

## The files

| File | What it is |
| --- | --- |
| `datos/` | The records of the four connections in the practice, in CSV, and `equipos.txt`, with each computer’s address |
| `registros.py` | `mostrar` prints a record as a table and `buscar` brings the lines that have a given value |
| `preparar.sh` | Creates `trabajo/`, with the answer sheet and a new round |
| `check.sh` | Reviews what you wrote and says which claim to look at |

`rondas.py` builds the rounds and `revisar.py` marks them: open them after part 4. `probar.sh` is for whoever maintains the class and it solves the practice: don’t open it before you finish.

## Using it

From this folder:

```sh
bash preparar.sh
python3 registros.py mostrar datos/tls.csv
python3 registros.py buscar datos 10.12.1.22
nano trabajo/respuestas.txt
bash check.sh doce
python3 registros.py mostrar trabajo/ronda/flujos.csv
bash check.sh ronda
```

In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. `bash preparar.sh 3` always builds round 3. To start another, rename `trabajo/`. `bash check.sh`, with nothing else, reviews both parts.

`buscar` compares whole values: `10.12.1.9` doesn’t bring `10.12.1.90`.

## How to write an answer

```text
number | category | lines | missing data
```

- The category is `proven`, `compatible` or `without evidence`. They are also accepted in Spanish: `probada`, `compatible` and `sin evidencia`.
- Lines go with their `id`, separated by spaces or commas. One that shows it is enough. You can add others from the same connection.
- In the proven ones, the missing data stays empty. In the other two, write it.

## What it reviews and what it doesn’t

`check.sh` reviews the category, that some line is enough and that none belongs to another connection. **It doesn’t judge the missing data:** it only checks that something is written. Compare that with the practice solution.

## If something fails

- **«No such file or directory»** or **«No puedo abrir»** (I can’t open): you aren’t in the lab folder. `pwd` shows which one you are in.
- **«No entiendo este renglón»** (I don’t understand this line): the `|` bars or the number are missing.
- **«revisá la categoría»** (review the category): go back to the two questions in the first reading.
- **«esa línea no alcanza»** (that line isn’t enough): it is from the right connection and speaks about something else. Look for the one that has what the sentence says.
- **«es de otra conexión»** (it is from another connection): compare addresses, ports and time.
- **«no hay ningún registro»** (there is no such record): the `id` doesn’t exist. The ones in the round start at 101.
- **«Ya hay una ronda»** (there is already a round): `preparar.sh` doesn’t overwrite your work. Rename `trabajo/`.
- **«todo coincide»** (everything matches): that part is right. **«todavía no coincide»** (it doesn’t match yet): look at the claims listed above it.
- **«falta.»** (missing): you haven’t answered that claim.
- **«falta la línea que la sostiene»** or **«falta la línea que apunta a eso»** (the line that supports it, or points to it, is missing): add its `id`.
- **«falta escribir qué dato la decidiría»** (write which data would decide it): the fourth part is empty.
- **«no entiendo «…»»** (I don’t understand “…”): the category has to be `proven`, `compatible` or `without evidence`.
- **«está dos veces»** (it is there twice): keep only one line for that claim.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, in under a minute: it checks that the records are consistent with each other, tries good and bad answers, solves 41 rounds reading only their files and checks that the tables and the solution published in the class are the lab’s.

The records were written for the class. `tls.csv` uses some field names from Zeek’s `ssl.log`, and Zeek didn’t write it. `proxy.csv` and `equipo.csv` have a format of their own. Names end in `.example` and the internet addresses are from the blocks reserved for documentation.
