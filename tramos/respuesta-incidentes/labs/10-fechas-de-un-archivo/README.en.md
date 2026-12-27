---
original: 52e8637067c4
---
# A file's dates

You do eight operations with a file of your own, look at which dates change and then use those rules to decide which stories are possible for six invented files. It touches nothing outside `trabajo/` (work), doesn't use the network and doesn't ask you to be root.

You need Linux and Python 3.9 or later, and `stat`, `cp`, `mv`, `tar` and `touch`, which are already there. It takes up less than 1 MB.

## The files

| File | What it does |
| --- | --- |
| `fechas.py` | Prepares the practice, shows a file's four dates and repeats the ten tests. |
| `revisar.py` | Checks what you wrote. |
| `comun.py` | How each file is read. |
| `datos.py` | The six cards. **It has the answers:** for later. |
| `ejemplo/macos-apfs.txt` | A run saved on macOS. It shows results: look at it after part 4. |
| `solucion/` | The solution files, in Spanish and in English. For later. |

`preparar` creates `trabajo/`, with `carpeta/` (folder) for the tests by hand, `prediccion.csv`, `observado.csv`, `fichas.txt`, `fichas.csv` and `bitacora.csv`. `probar.sh` and `probar.py` are for whoever maintains the class.

## Using it

From this folder:

```sh
python3 fechas.py preparar en
python3 revisar.py prediccion
python3 fechas.py mirar trabajo/carpeta/grilla.txt
python3 fechas.py repetir
python3 revisar.py observado
python3 revisar.py fichas
python3 revisar.py bitacora
python3 revisar.py
```

`mirar` works once you have created `grilla.txt`. `repetir` does the ten tests in `trabajo/repeticion/`, not in your folder, and saves the result in `trabajo/repeticion.csv`. The last command checks everything. Without `en`, the messages come out in Spanish. With Bash, `bash preparar.sh en` and `bash check.sh` also work.

## What `revisar.py` checks

- **`prediccion`:** that it is complete. It doesn't say whether you got it right.
- **`observado`:** it compares it with the repetition on your own computer. A difference without a note is `FAIL`. With a note, what you saw counts. Then it shows you what you had predicted differently.
- **`fichas`:** that the possible stories are all the ones that fit and no others, and that each one ruled out names a date that doesn't fit.
- **`bitacora`:** that entry 1 is still the same and that there is a correction and a question.

`FAIL` has to be fixed. `look` is a question and doesn't stop you from finishing. **It doesn't read whether `otro_dato` is good or whether your correction says too much:** you compare that with the solution.

## Where it comes out differently

- **macOS, with APFS:** the birth date is also set back with `cp -p`, `tar` and `touch`. The run in `ejemplo/macos-apfs.txt` is from 27 December 2026, with macOS 26.4. There `stat` has other options: use `python3 fechas.py mirar`.
- **A disk mounted with `noatime`:** no read moves the access date. `repetir` shows the options at the top.
- **A folder shared with another system, or a USB stick:** the birth or the detail of the time may be missing. Do the practice on the Linux disk.

## If something fails

- **“can't open file”** or **“No such file or directory”**: you aren't in the folder the step says. `pwd` shows which one you are in.
- **“trabajo/ already exists”**: rename that folder to start again.
- **You did one operation too many or skipped one**: delete what is in `trabajo/carpeta/` and start part 3 again from `crear`.
- **`Birth: -`**: your system doesn't keep that date or `stat` doesn't show it. Write `-`, and in `nota`, which system it is.
- **`cat` moved the access date both times**: it may be a mount option, or more than a day may have gone by. Write what you saw.
- **“has N columns”**: a comma is missing or left over, or a text with commas isn't in double quotes.
- **A spreadsheet changed the times**: open the `.csv` files with a text editor.

When you finish you can delete `trabajo/`.

## Maintenance

`bash probar.sh` runs with a regular user, in about a minute. It does the ten tests, runs the commands from parts 3 and 4 of the practice, applies each story on the cards with rules written separately and tries valid and wrong submissions. In CI, which uses Ubuntu 24.04, it requires the disk to be ext4 with `relatime` and the published table to be the one that system gives.
