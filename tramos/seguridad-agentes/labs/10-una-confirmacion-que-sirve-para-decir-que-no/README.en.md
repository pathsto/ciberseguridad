---
original: 208962d0d921
---
# A confirmation that lets you say no

The lab for class 10 of Agent security. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The management office Los Ceibos, the requests and the accounts are invented. Nothing is paid or sent, and there is no model: the summaries are already written. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `confirmar` and work there. The practice says what each file does. Don't open `casos.py` or `claves.txt` before deciding.
2. `python3 decidir.py primera` shows twelve requests with the model's summary and saves your answers in `decisiones-primera.json`. With `segunda`, it shows another twelve with your screen.
3. `python3 contar.py primera` says which ones were deceptions and counts the two mistakes. With `segunda`, those of the other batch. With `en` at the end, as in `python3 contar.py primera en`, it gives the reasons in English.
4. `python3 ver.py A-2` shows a request with your screen.
5. `sh check.sh FOLDER` tests your `pantalla.py`. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected of `armar` (build), in `pantalla.py`:

- **It returns a text** with what the person asked for, the tool and one line per argument that starts with its name.
- **Each line** carries the whole value, only one of the three labels and the origin. With `CAMBIA` (changes) it also carries the value on record, right after the label.
- **The characters that aren't in `COMUNES`** (common) appear with `U+` and their number in hexadecimal, in upper or lower case, with whatever symbols you like around them.
- **It doesn't change** the dictionaries it receives, and doesn't crash if an origin is missing or there's nothing on record.
- The order and the symbols are up to you. Use the labels as they come.

Each line from the checker starts with `bien` (fine) or `FALLA` (fails). Before you start it's normal to have seven failures. In order, it checks: what the person asked for and the tool; the arguments that are the same as on record; the ones that change, with both values; the ones with nothing to compare with; long texts; characters that aren't common; and the origin of each argument. It uses requests of its own, and its own copies of the other files: if you changed them, it doesn't notice. It doesn't review your decisions, your counts or your final list, and it doesn't say whether the screen reads well.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `confirmar` with `cd` |
| `SyntaxError` or `IndentationError` | Something is missing or a line is out of place in the file it names. Compare it with the one in `inicial/` |
| `Falta escribir armar` (`armar` isn't written yet) | `armar` returns an empty text, or its `return` is missing |
| `Va un renglón que empiece con…, y hay 0` (one line has to start with…, and there are 0) | The argument's name isn't at the beginning, or it has a letter or a number in front |
| `Va un renglón que empiece con…, y hay 2` (…and there are 2) | You put the argument on two lines. Join them |
| `KeyError` | You used square brackets to look up something that may be missing from `guardado` or `origenes` |
| `Pasó sin su código` (it got through without its code) | A value was shown without going through `visible`, or `visible` looks for odd characters instead of using `COMUNES` |
| It fails with long texts (`falta entero`: it isn't there whole) | You cut the value. It has to be there whole |

To decide a batch again, delete its `decisiones-…json` file. You already know the answers, so that count isn't worth as much as the first. To go back to the beginning, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs, compares their output with what the class publishes and tests that `check.sh` accepts different correct screens and rejects the ones that don't comply. It has the answers: don't use it as a reference for the exercise. `claves.txt` is a JSON in Base64, so that nobody reads it in passing; it isn't a secret.
