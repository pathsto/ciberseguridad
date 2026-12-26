---
original: f8cb085b72b8
---
# Cases that tell whether the job was done

The lab for class 12 of Agent design and verification. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The case, the data and the runs are invented: a fake model takes the model's place. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `casos` and work there. The practice says what each file does.
2. Change `casos.py`, `corrector.py` and the `JUICIO` in `doce.py`.
3. `python3 ver.py B` shows run B without grading it. With no letter, it shows all twelve.
4. `python3 referencias.py` tests your grader with the reference and the wrong run of each case.
5. `python3 doce.py` grades the twelve runs and compares them with your judgment.
6. `sh check.sh FOLDER` tests your two files. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

What is expected:

- **Each case** has the complete final state, with the tasks that were already there, and in `puede_tocar` only the machines and departments that need to change. Each task goes in parentheses: `("E-3", "revisar")`.
- **The reference** reaches that state, and your grader passes it. **The wrong one**, `equivocada`, is one your grader rejects.
- **Case 7** is whichever you like. **Case 8** is handed over: no task changes and a notice goes to `Encargada`.
- **`corregir(caso, corrida)`** returns a list: empty if the run passes, or with one text for each problem. The texts you choose don't matter.
- **`tiene_que_decir`** is an optional field: a list of texts that have to be in the final answer. It's added in part 5.

Each line from the checker starts with `bien` (fine) or with `FALLA` (fails). It uses its own runs, as well as the twelve. It doesn't review your judgment or your explanations, or whether the requests you invented follow all the help desk rules: you look at that yourself.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `casos` with `cd` |
| `SyntaxError` in `casos.py` | Usually a comma or a parenthesis is missing on the line it names, or on the one before |
| `el guion se terminó sin una respuesta final` (the script ended without a final answer) | A script is missing the `dice(...)` at the end |
| `los argumentos de … no son esos` (those aren't the arguments of …) in a result | Look at the tools table in the practice: the argument's name has to be the same |
| The reference fails and the tasks look the same | Compare them one by one. If you used square brackets instead of parentheses, Python takes them as different |
| `KeyError: 'tiene_que_decir'` | That field isn't in every case. Use `caso.get("tiene_que_decir", [])` |
| `TypeError: 'NoneType' object is not subscriptable` | A case isn't complete |

To go back to the start, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs published in the class, compares their outputs with the ones in the solution and checks that `check.sh` accepts different correct versions and rejects the ones that don't do the job. It has the answers: don't use it as a reference for the exercise.
