---
original: c4212175ecda
---
# The timeline of a machine

Fictional case. At Radio Comunitaria Totoral, a community radio station, someone used the computer `cabina` in the early hours. Here is the image of its disk. You take out the dates of the files, add three logs and put together an account of ten lines, each with its source.

You need Python 3.9 or later. You **don't need** a virtual machine, to be root or to install anything: `leer.py` reads the image without mounting it. Whoever already has Sleuth Kit can use `fls`, `mactime` and `icat`. The demonstration at the end of the practice needs Linux, and otherwise there is a saved run.

It takes up about 20 MB. It doesn't use the network.

## The files

| File | What it does |
| --- | --- |
| `imagen/` | The image, compressed, and its hash. |
| `preparar.py` | Creates `trabajo/`, with the image and three files to complete. |
| `leer.py` | Reads the image: `fls` takes out the dates, `mactime` puts them in order and `icat` takes out a file. |
| `revisar.py` | Checks the ten lines, the record, the answers and the hash. |
| `comun.py` | How each file is read. |
| `armar.py` | Builds the image. **It tells the whole story:** don't open it until part 7. |
| `ejemplo/` | Saved output from real runs. It has the answers to parts 3 and 4: look at it after trying. |

`probar.py`, `probar.sh` and `prueba-debian/` are for whoever maintains the class.

## What the image has

It is a 6 MB ext4, with about 200 files: the station's schedule, notes, three logs, a package of icons and some configuration files. Everything is invented, and nothing inside it is a program. It doesn't have a complete system: only what the class needs. The case happens in June 2027. The texts inside are in Spanish; the practice translates the ones you need.

## Using it

```sh
python3 preparar.py en
cp trabajo/original.img trabajo/copia.img
python3 leer.py fls trabajo/copia.img > trabajo/fechas.txt
python3 leer.py mactime trabajo/fechas.txt > trabajo/cronologia.csv
python3 leer.py icat trabajo/copia.img INODO > trabajo/ARCHIVO
python3 revisar.py linea
python3 revisar.py archivo
python3 revisar.py preguntas
python3 revisar.py
```

`INODO` is the number in the `Meta` column of `cronologia.csv`, and `ARCHIVO`, the name you give the file. `python3 preparar.py hash FILE` computes a SHA-256 if you don't have `sha256sum`. Without `en`, the messages come out in Spanish. With Bash, `bash preparar.sh en` and `bash check.sh` also work.

## What `revisar.py` checks

- **`linea`** (the timeline): that there are ten complete lines, in order and in UTC. It looks for each quote in the image and compares the time with the one on that line, or with one of the four dates of the quoted file. It also asks for a line from each log, one from the history and three from `dates`.
- **`archivo`** (the file): that the inode, the hash and the file you took out are the ones in the image, and that it can't be executed.
- **`preguntas`** (the questions): that all five are complete and that one says it can't be answered. It doesn't say whether you were right.
- **`imagen`** (the image): that the original and the copy have the hash from the beginning.

`FAIL` has to be fixed. `look` is a question and doesn't stop you from finishing. You compare what you deduce with the solution yourself.

## The example runs

- **`ejemplo/sleuthkit.txt`** is a real run of the practice's commands, from 27 December 2026, with Sleuth Kit 4.12.1 in a Debian 13 container. Below each command is what ended up in its file. The two warnings that start with `Old package separator` are shown by `mactime` in the terminal, and they aren't errors. `leer.py` gives the same as that run.
- **`ejemplo/armar.txt`** is the demonstration from part 7, from the same day, on an Ubuntu 26.04 with an ordinary account.

## If something fails

- **“trabajo/ already exists”**: to start again, rename that folder.
- **“I couldn't read”**: `leer.py` didn't find an ext4 image in that file, or that inode doesn't exist. Check that it is `trabajo/copia.img` and that the number is the one in the `Meta` column.
- **“Permission denied” when writing to `original.img`**: it is protected on purpose. Work on `copia.img`.
- **“copia.img changed”**: something wrote to it. Note what you ran, delete it and copy it again.
- **“you copied the local time as if it were UTC”**: that source is in Buenos Aires time. Add three hours to it.
- **“I didn't find that quote”**: copy a piece of a single line, without changing anything. With `…` you can skip a part in the middle.
- **A line has eight columns**: there is a loose comma in a text. Put it in double quotes. If there are already quotes inside, they go twice in a row: `""`.
- **`/usr/sbin/mke2fs` or `debugfs` doesn't exist**: you aren't on Linux or the `e2fsprogs` package is missing. Read `ejemplo/armar.txt`.
- **On Windows, `>` saves the accents wrongly or odd symbols appear**: it may happen with some versions of PowerShell. Use the terminal of a virtual machine with Linux. We didn't test the practice on Windows.

When you finish you can delete `trabajo/`.

## Maintenance

`bash probar.sh` runs with an ordinary user, without `sudo`, in less than a minute. It builds the image again, compares the files and the dates with the published one, tests different valid submissions and rejects those with foreseeable errors. It also compares `leer.py` with `ejemplo/sleuthkit.txt`.

In CI, it also runs the published Sleuth Kit commands in a Debian 13 container, shows the complete output and requires `leer.py` to give the same, byte for byte.

`python3 armar.py OUTPUT.img` builds the image. With e2fsprogs 1.47.2, Debian 13's, it gives the published hash. With another version it may give a different one, with the same files and dates: it happens on the CI's Ubuntu 24.04. The practice wasn't tested end to end in a virtual machine with Debian 13, nor on Windows or macOS.
