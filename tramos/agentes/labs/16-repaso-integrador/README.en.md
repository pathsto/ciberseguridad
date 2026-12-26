---
original: 4b26f0ae4e49
---
# Integrative review: change one part and decide again

The lab for class 16 of Agent design and verification. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The case, the data, the scripts and the runs are invented: a fake model takes the model's place. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `repaso` and work there. The practice says what each file does.
2. `python3 -m unittest` runs the tests. `python3 casos.py` marks the eight cases, and `python3 casos.py 3` shows the third one with its log and its database. Each run builds `mesa.db` and `registro.jsonl` from scratch.
3. `python3 fallas.py poner` puts two faults at random into `agente.py`. When you finish, `python3 fallas.py ver en` explains them in English.
4. `sh check.sh FOLDER` tests your agent and your tests. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.
5. `python3 comparar.py anterior nueva` compares two versions with the invented runs in `corridas.csv`.

What the checker looks at:

- **Your agent.** It runs it in situations of its own and looks at the database, the final status and the log. How the fix is written and the words of the messages don't matter.
- **Your tests.** They pass with your agent and with the one that worked, and at least one fails with each of your two faults put in on its own.

The names of the tests and how many there are don't matter. Each line starts with `bien` (good) or `FALLA` (fail). It doesn't say which faults they were or check your explanations. The line «Para tu informe» (“For your report”) counts how many of the script's other faults your tests notice: it doesn't have to be all of them. It uses its own copy of the other files and doesn't change yours. It may take several seconds.

What is simplified: a person's yes doesn't expire or get used up, it isn't stored in the database, and the log is erased on each run.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `Ran 0 tests`, `No module named` or `can't open file` | The terminal is in another folder. Go into `repaso` with `cd` |
| A test or a case fails before you put the faults in | Some file changed. Copy `inicial/` again |
| `Ya hay dos fallas puestas` | You had already put them in. For another two, use a new copy of `inicial/` |
| `agente.py no está como vino` | You changed it before putting the faults in. Copy it again |
| `el guion se terminó y le falta una respuesta final` | Add `responde("...")` at the end of the script |
| `FALLA ... piden algo que el agente que funcionaba no hace` | Your test demands too much, or copies a text you chose yourself. Compare only the piece of data that matters |
| `FALLA ... no falla ninguna prueba` | There's no test for that fault, or the one you wrote doesn't see it. Check whether you saw it fail before fixing |
| `FALLA hace lo que está permitido` | The fix stops too much, or changed something else. Run `casos.py` |
| `FALLA lo que queda escrito en el registro` | Read the log of cases 1 and 3: which step is missing, which piece of data shouldn't be there or what doesn't match |
| The test doesn't finish | Stop it with `Ctrl` and `C` |

Maintenance: `sh probar.sh` goes through the 27 pairs of faults and the example in the solution, compares the published outputs and checks that `check.sh` accepts different correct fixes and rejects the ones that don't qualify. It takes a couple of minutes. It has the answers: don't use it as a reference for the exercise.
