---
original: 38ed9aaa6fce
---
# Rehearsing an exit

The lab for class 11 of Economics and organizations. It turns a JSON export with 200 enrolments into CSV, reads it back and compares it. The music school, its suppliers and its enrolments are invented.

**What you need:** Linux or macOS, with Bash and Python 3.9 or later. It asks for no `sudo`, installs nothing and doesn’t use the network. On Windows, WSL or a virtual machine with Linux will do.

From the root of your copy of the path:

```sh
cd tramos/economia/labs/11-ensayar-una-salida
bash preparar.sh
cd trabajo
```

`preparar.sh` copies `inicial/` to `trabajo/`. If `trabajo/` already exists, it doesn’t touch it: to start from scratch, move it somewhere else.

| In `trabajo/` | What it is |
| --- | --- |
| `exportacion.json` | What the supplier handed over. Don’t change it |
| `pantalla.txt` | What the supplier’s program shows for three enrolments |
| `pasar.py` | Reads `exportacion.json` and writes `salida.csv` |
| `volver.py` | Reads both files back and compares the number of records and the sum of the fees. `python3 volver.py prueba.csv` uses another CSV |

## The checker

```sh
bash ../check.sh
bash ../check.sh prueba.csv
```

You run it from `trabajo/`. It compares the CSV with the original export, record by record and field by field, and changes nothing. Each difference starts with `FALLA`, and it exits with 0 only if there are none. If you made the CSV with your own program, that works too: it accepts rows and columns in another order, extra columns, and a comma, semicolon or tab as the separator.

It doesn’t look at what the export is missing, or at your predictions, or at the rest of the practice. That’s checked with the screen and with the solution.

## If something fails

- `No such file or directory` or `can't open file`: you’re not in `trabajo/`.
- `No existe trabajo/salida.csv`: you still have to run `python3 pasar.py`.
- `KeyError: 'cuota'` in `volver.py`: the CSV doesn’t have that column, or doesn’t use commas. It usually happens if a spreadsheet saved it.
- `0001: no está`, and the same with many others: a spreadsheet removed the zeros from `0001`. Run `python3 pasar.py` again.
- You changed `exportacion.json` by accident: copy it again with `cp ../inicial/exportacion.json .`

## Maintenance

`bash probar.sh` runs the practice in a temporary folder and compares the outputs with the ones in the solution. It also tests that `check.sh` accepts other valid forms of the CSV and rejects the ones that lost something.
