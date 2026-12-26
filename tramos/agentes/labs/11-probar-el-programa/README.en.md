---
original: 0ac33d17fba9
---
# Testing the program without calling the model

The lab for class 11 of Agent design and verification. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The case, the data and the scripts are invented: a fake model takes the model's place. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `pruebas` and work there. The practice says what each file does.
2. Write your tests in `test_agente.py`.
3. `python3 -m unittest`, from your folder, runs them all. With `-v` it shows their names. Each test builds `mesa.db` from scratch.
4. `sh check.sh FOLDER` tests your tests. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

What is expected of `test_agente.py`:

- With the complete program they all pass, in any order and even if the words of the messages change.
- When each protection is removed at least one fails, and there is a different test for each of the five.
- At least one fails if the protection answers that it stopped the request and it's carried out anyway, if the program rejects everything and if a yes for one notice is good for any other.
- They always finish: a script with no end counts as a failure after ten seconds.

The names of the tests, how many there are and how they're written don't matter. Each line of the checker starts with `bien` (good) or `FALLA` (fail). If it says that a test «se cortó con un error» (“broke with an error”), the test noticed, but the program broke before it could compare. If it says «al guion le falta la respuesta final» (“the script is missing its final answer”), that doesn't count: add `responde("...")` and run it again. It doesn't check your predictions or your explanations. It uses its own copy of the other files and doesn't change yours.

A person's yes is simplified: here it doesn't expire or get used up, and it isn't stored in the database.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `Ran 0 tests` or `No module named` | The terminal is in another folder. Go into `pruebas` with `cd` |
| `falta escribir` | The line `self.fail(...)` of that test still has to be deleted |
| `el guion se terminó y le falta una respuesta final` | Add `responde("...")` at the end of the script |
| `IndentationError` in `agente.py` | You put `#` on only one of the two lines. Both need it, the `if` and the `return` |
| The test doesn't finish | Stop it with `Ctrl` and `C`. The script has no end |
| A test fails with the complete program | Check whether `agente.py` was left with an extra `#`. To go back to the beginning, copy it again from `inicial/` |

Maintenance: `sh probar.sh` runs the programs published in the class, compares their outputs with those in the solution and checks that `check.sh` accepts different correct tests and rejects the ones that don't qualify. It has the answers: don't use it as a reference for the exercise.
