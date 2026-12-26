---
original: a16bfc1cf22d
---
# Keeping evidence

Fictional case. A language school’s agent proposed a refund of 480 instead of 48, and it was paid. There are five files to preserve. You practise copying them, computing their hashes, noticing a change and filling in the custody sheet. Nothing uses the network or needs special permissions.

The commands already come with each system: `sha256sum` on Linux, `shasum` on macOS and `Get-FileHash` on Windows. The automatic check needs Python 3.9 or later; without Python you can still do the whole practice. On Windows the command may be `py` instead of `python3`.

## The files

| File | What it is |
| --- | --- |
| `entregado/` | The five files of the case, as delivered. They are not changed |
| `plantillas/` | The two empty sheets |
| `comprobar.py` | Computes the hashes again and reviews the sheets. It has the answers to part 3: open it afterwards |
| `check.sh` | A Bash shortcut for `comprobar.py` |

In `trabajo/`, which you create in part 2 of the practice, you end up with `original/`, `copia/` (the copy), `hashes.txt`, `archivos.csv` (files) and `pases.csv` (handovers).

## Using it

The commands are in the practice. To check, from this folder:

```sh
bash check.sh carpetas
bash check.sh archivos
bash check.sh pases
bash check.sh
```

The last one reviews all three parts. On Windows, `py comprobar.py carpetas`, and the same with the others.

## What it accepts

- **Hashes,** in upper or lower case, always complete.
- **The time,** in whichever time zone you prefer: it compares the moment. `UTC-3`, `UTC−03:00`, `-03:00`, `GMT-3`, `UTC` and `Z` are all fine.
- **CSV files,** with commas, semicolons or tabs, and the rows in any order.
- **Handovers,** together or with one row per file. You can add the ones from a system to whoever collected the file.

**It doesn’t read your sentences.** It checks that they aren’t missing: where each file came from, what changed hands and what for, you compare with the solution yourself.

## If something fails

The messages are in Spanish. These are the likely ones:

- **`No such file or directory`** or **`Cannot find path`**: you aren’t in the lab folder. Go back in with `cd`.
- **`File exists`** when running `mkdir`: there is already a `trabajo` folder. Rename it and start again.
- **`command not found: sha256sum`**: on macOS use `shasum -a 256`.
- **«entregado/… no es el que trae el laboratorio»** (it is not the one that comes with the lab): that file changed. Download the lab again.
- **«trabajo/copia/… cambió»** (it changed): that is what you expect after changing the letter. Restore it from `trabajo/original/`.
- **«revisá la hora de… junto con su huso»** (review the time together with its time zone): that moment isn’t the one in the account. Most likely a time in UTC was written down as UTC−3, or the other way round.
- **«la fecha va como 2026-12-11»** (the date goes like this): your spreadsheet program changed it when saving. Correct it with a text editor.
- **«sobran columnas»** (too many columns): there is a text with a comma. Put it in quotation marks.

## Maintenance

`bash probar.sh` does the practice in a temporary folder with the commands and the answers the class publishes, in both languages. It runs the Linux or macOS ones depending on the system, and the Windows ones if PowerShell 7 (`pwsh`) is there, although that isn’t the same as testing them on Windows. It also accepts other ways of writing the same thing and rejects the most likely mistakes. It doesn’t touch `trabajo/`.

The people, the emails and the amounts are invented. `captura.png` is a screen made for the class: it doesn’t come from any real system.
