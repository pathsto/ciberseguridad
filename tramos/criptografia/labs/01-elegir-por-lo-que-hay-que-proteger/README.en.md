---
original: 4c6ace6cbb43
---
# Three checks with Python

Three short programs for the practice in class 1. They use no network, accounts or special permissions, and there's no library to install. The data is made up.

You need Python 3.8 or later, on Linux, macOS or Windows. On Windows, where it says `python3` type `py`.

| File | What it does |
| --- | --- |
| `codificar.py` | Turns a text into Base64 and recovers it. It's complete |
| `huella.py` | Compares a weight with its hash. One line is missing |
| `marca.py` | Accepts or rejects a shift with a MAC. One line is missing inside `marca` and another at the end |
| `revisar.py` | Tests your `huella.py` and your `marca.py` with random texts |

The practice shows the first three so that you create them in your folder. If you prefer, copy them from here. Save `revisar.py` in the same folder and run:

```sh
python3 revisar.py
```

It says what works and what's missing, in Spanish: `bien` is right and `falta` is missing. It doesn't look at your table of requests, your predictions or the fifth line of `marca.py`: you compare those yourself with the practice's solution. With Bash you can also use `bash check.sh path/to/your/folder`, which copies `revisar.py` there and runs it.

## If something fails

- *can't open file*: the terminal is in another folder. Look with `pwd` and `ls`.
- “Hay un archivo tuyo llamado `hmac.py`” (you have a file with that name): rename it. Python finds yours instead of the module.
- “no termina” (it doesn't finish): your program has an error. Run it on its own, for example `python3 marca.py`, and read the last line.

## For whoever maintains the class

`bash probar.sh` checks that the practice shows these same programs, in Spanish and in English. Then it completes them, compares the outputs with the solution's and verifies that `revisar.py` rejects common mistakes. It works in a temporary folder.
