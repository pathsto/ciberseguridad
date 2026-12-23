---
original: 3c6bc33985c3
---
# One run is not enough

The lab for class 13 of Agent design and verification. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The case and the runs are invented: no model took part. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `corridas` and work there. The practice says what each file does.
2. Complete `regla.py` before opening the measurements, and then the six functions in `medir.py`.
3. `python3 informe.py cambio-1` shows a measurement with your functions. The other one is `cambio-2`.
4. `python3 separados.py cambio-2` does the calculation that doesn't belong, to compare.
5. `sh check.sh FOLDER` tests `regla.py` and `medir.py`. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.
6. `python3 generar.py` shows with which probabilities the runs were invented. It's for the end of part 6.

What is expected of each function:

- **`proporcion(casos, version)`**: successes over runs, between 0 and 1. It works with any number of cases.
- **`diez_de_diez(casos, version)`**: in how many cases it succeeded all ten times. There are always ten runs per case and version.
- **`sin_ventaja(casos, veces, azar)`**: in how many of those `veces` resamples the new one ties or loses. In each resample as many cases as there are come out, with replacement, and each one brings all its runs from both versions. It uses `azar`, so with the same seed it gives the same result.
- **`con_prohibida(casos, version)`**: in how many runs it happened, not in how many cases.
- **`sin_verla(probabilidad, corridas)`**: a number between 0 and 1.
- **`decidir(prohibidas, empates_y_derrotas, tope)`**: `USAR` (use the new one), `SEGUIR` (stay with the previous one) or `JUNTAR` (collect more runs), out of 1000 resamples. It looks at what is forbidden first. With exactly the cap, the new one is used; with exactly 1000 minus the cap, you stay with the previous one.

Each line of the checker starts with `bien` (good) or `FALLA` (fail). It uses its own measurements and doesn't read yours. It doesn't check whether your reason is a good one, whether you wrote the rule before looking, or your explanations.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` | The terminal is in another folder. Go into `corridas` with `cd` |
| `Primero la regla` (the rule first) | `TOPE`, a whole number from 1 to 100, is missing, or `PORQUE`, a text in quotes |
| `falta escribir` (still to be written) and the name of a function | It still has the `raise`. Delete that line when you write it |
| `TypeError` with `NoneType`, or `None` in the report | The function ends without a `return` |
| `string indices must be integers` | `for caso in casos` gives the names. The cases are in `casos.values()` |
| `AttributeError` with `choices` | `azar` got lost: use the one the function receives, without creating another |
| `sin_ventaja` gives 0 for both changes | If you used `sample` or `shuffle`, each case comes out once and all the resamples are the same: it has to go back in the bag. If not, check that the sum goes back to 0 in each resample |
| `sin_ventaja` gives 1000 for both changes | The sum isn't changing: check that it's updated with each case that comes out |

To go back to the start, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs published in the class, compares their output with the solution's, redoes the calculations in the texts and checks that `check.sh` accepts different correct versions and rejects the ones that fall short. It has the answers: don't use it as a reference for the exercise.
