---
original: 15c6512b5817
---
# What is left of a deleted file

Fictional case. At Radio Comunitaria Totoral, a community radio station, the list of members no longer shows up on a floppy disk. Here is the image of that disk, with two visible files and three deleted ones. You read the entries by hand, predict what will come back and compare what you recovered with the hash from before.

You need Python 3.9 or later. You **don't need** a virtual machine, to be root or to install anything: `leer.py` reads the image without mounting it. Whoever already has Sleuth Kit can use `fls`, `istat` and `icat`.

It takes up about 3 MB. It doesn't use the network.

## The files

| File | What it does |
| --- | --- |
| `preparar.py` | Creates `trabajo/`, with the image and three files to complete. |
| `disquete.sha256` | The hash of the image. |
| `leer.py` | Reads the image: `fls` lists the names, `istat` shows the metadata, `icat` takes out content and `xxd` shows bytes. |
| `revisar.py` | Checks the table, what was recovered, the report and the hash. |
| `comun.py` | How each file is read. |
| `armar.py` | Builds the image. **It has the answers:** don't open it until the end of part 6. |
| `ejemplo/salidas.txt` | What `leer.py` gives throughout the practice. It has the answers too: look at it after trying. |
| `solucion/` | The table, the report and the log, solved, in Spanish and in English (`.en`). |

`probar.py`, `probar.sh` and `prueba-debian/` are for whoever maintains the class.

## What the image has

It is a 1.44 MB floppy disk with FAT12, in a file of 1,474,560 bytes. It has five invented text files, and nothing inside it is a program. The case happens in September 2027. The texts inside are in Spanish; the practice translates the ones you need. On a used floppy disk, the system chooses where it writes each file. Here `armar.py` chooses it, so that three different cases can be seen.

## Using it

```sh
python3 preparar.py en
cp trabajo/original.img trabajo/copia.img
python3 leer.py xxd trabajo/copia.img 9728 160
python3 leer.py fls trabajo/copia.img
python3 leer.py istat trabajo/copia.img ENTRADA
python3 leer.py icat trabajo/copia.img ENTRADA > trabajo/recuperado-ENTRADA.txt
python3 revisar.py entradas
python3 revisar.py prediccion
python3 revisar.py recuperados
python3 revisar.py
```

`ENTRADA` (entry) is the number `fls` gives. `python3 preparar.py hash FILE` calculates a SHA-256 if you don't have `sha256sum`. Without `en`, the messages come out in Spanish. With Bash, `bash preparar.sh en` and `bash check.sh` work too.

## What `revisar.py` checks

- **`entradas`** (entries): the name, the size and the first cluster, against the 32 bytes of each entry.
- **`prediccion`** (prediction): the clusters each file used and which are in use today. For the prediction it only looks at whether it is there.
- **`recuperados`** (recovered): that what you took out is what `icat` gives, and whether its hash is the one from before deleting. If your prediction didn't come true, it asks you about it and doesn't count it as an error.
- **`informe`** (report): that the report and the log are complete. It doesn't say whether a sentence claims too much.
- **`imagen`** (image): that the original and the copy have the hash from the start.

`FAIL` has to be fixed. `look` is a question and doesn't stop you finishing.

## If something fails

- **“trabajo/ already exists”**: to start again, rename that folder.
- **“I couldn't read”**: `leer.py` didn't find a FAT12 in that file, or there is no file in that entry. Check that it is `trabajo/copia.img` and that the number is from 3 to 7.
- **“Permission denied” when writing to `original.img`**: it is protected on purpose. Work on `copia.img`.
- **“copia.img changed”**: something wrote to it. Note what you ran, delete it and copy it again.
- **“those are sectors: subtract 31”**: you copied the numbers from `istat` without turning them into clusters.
- **“isn't what icat takes out of entry”**: the file was saved from an editor, or came out of another entry. Take it out again.
- **A line has more columns than it should**: there is a loose comma in a text. Put it in double quotes. If there are already quotes inside, use two in a row: `""`.
- **`xxd` doesn't exist**: use `python3 leer.py xxd trabajo/copia.img 9728 160`.
- **On Windows, the recovered files don't match**: some versions of PowerShell change the bytes when saving with `>`. Use the terminal of a virtual machine with Linux. We didn't test the practice on Windows.

When you finish you can delete `trabajo/`.

## Maintenance

`bash probar.sh` runs as an ordinary user, without `sudo`, in less than a minute. It builds the image again, compares the published output with the real one, tries different valid submissions and rejects the ones with foreseeable mistakes.

In CI it also runs the published Sleuth Kit and `xxd` commands in a Debian 13 container, shows the whole output and requires `leer.py` to give the same, byte for byte. The output in `ejemplo/salidas.txt` and in the solution is from `leer.py`, not from Sleuth Kit.

The practice wasn't tested from start to finish on a virtual machine with Debian 13, or on Windows.
