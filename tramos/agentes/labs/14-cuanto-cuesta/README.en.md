---
original: 8b534f25bbdc
---
# What a job well done costs

The lab for class 14 of Agent design and verification. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The prices, the sizes and the logs are invented: no model did those runs, and in `bucle.py` a fake model takes its place. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `costos-agente` and work there. The practice says what each file does.
2. Complete the three functions in `costos.py`. It's the only file you change.
3. `python3 vueltas.py 4` shows what a four-turn task costs, call by call. It uses the first two functions.
4. `python3 tabla.py` compares the three designs. With a number at the end, such as `python3 tabla.py 20`, it uses that price for the minute.
5. `sh check.sh FOLDER` tests your `costos.py`. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

What is expected:

- **`costo_llamada(llamada, precios)`** returns the credits of one call, `[model, input, output]`. Prices are per 1,000 tokens.
- **`costo_corrida(corrida, precios)`** returns the sum of the calls of one run. They can be from different models.
- **`resumir(corridas, precios, minuto)`** returns a dictionary with `modelo`, `minutos`, `cumplidas`, `total` and `por_cumplida`. The runs that failed count in `modelo` and in `minutos`. If none was completed, `por_cumplida` is `None`. You can add other keys.

All three use the prices they receive, not the ones in `precios.py`: the checker passes others. It makes no difference whether the results are whole numbers or decimals, or whether you round to two decimal places. Each line starts with `bien` (good) or `FALLA` (fail). It doesn't check your calculations on paper, your choice or your explanations.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `costos-agente` with `cd` |
| `falta escribir` (still to be written) and a function's name | It's one of those you complete. Delete the `raise` line when you write it |
| A cost a thousand times bigger | You still have to divide by 1,000 |
| `TypeError: list indices must be integers` | A call is a list: you take its parts by position, not by name |
| `KeyError` | The key's name doesn't match. Look at it in `registros.json` or in the text of `resumir` |
| `ZeroDivisionError` | You still have to check whether any was completed before dividing |
| `unsupported operand type(s)` with `NoneType` | A function is missing its `return` |

To go back to the start, copy `costos.py` again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs published in the class, compares their output and calculations with the solution's and checks that `check.sh` accepts different correct versions and rejects the ones that fall short. It has the answers: don't use it as a reference for the exercise.
