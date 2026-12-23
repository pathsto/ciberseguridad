---
original: 9b8820d460ca
---
# What the model sees on each turn

The lab for class 4 of Agent design and verification. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The conversation and the answers are invented: two fake models take the model's place. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `contexto` and work there. The practice says what each file does.
2. Complete `con_resumen`, choose `FIJOS` and write `con_fijos` in `contexto.py`.
3. `python3 correr.py WAY` builds the context, checks it and shows what each fake model asks for. The ways are `todo` (everything), `ultimo` (the latest), `resumen` (the summary) and `fijos` (what is pinned). You can add another cap, as in `python3 correr.py fijos 60`, and `ver`, to read the messages.
4. `sh check.sh FOLDER` tests your functions. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

What it expects from `con_resumen(mensajes, tope, resumen, hasta)`:

- It returns a list: a message `{"rol": "resumen", "texto": resumen}` and then the messages that follow the first `hasta`, unchanged.
- If it goes over the cap, it stops with `ValueError`. That part is already written.

What it expects from `con_fijos(mensajes, tope, fijos)`:

- `fijos` are message numbers, counted from 1.
- A request and its result, which comes right after it, go in together or not at all.
- The groups with any pinned message and the last one of the conversation always go in. If they don't fit, it stops with `ValueError`.
- With the room left over, it adds groups from the newest and stops at the first that doesn't fit. What reaches the cap exactly goes in.
- It returns the messages in the order of the conversation, without repeating any and without changing the original list.

Each line of the checker starts with `bien` (fine) or `FALLA` (fails). The last two use your `FIJOS` with the class conversation and a cap of 145: they look at the four checks and that the rules are there. They don't say whether you chose everything that was needed. It doesn't review your predictions or your explanations either.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file`, `No module named` or `No such file or directory` | The terminal is in another folder. Go into `contexto` with `cd` |
| `IndentationError` | The lines of the steps start with four spaces, inside the function |
| `Entran:` and nothing else | That step doesn't add anything to the list yet |
| `No se arma ningún contexto: lo fijo no entra en el tope` | It's step 3. You pinned too many messages for that cap: remove one |
| `JSONDecodeError` | A quotation mark or a comma was lost when changing `conversacion.json`. Copy it again from `inicial/` |

To go back to the beginning, copy `contexto.py` again from `inicial/`.

Maintenance: `sh probar.sh` runs the functions published in the class, compares their output with the solution's and checks that `check.sh` accepts different correct versions and rejects those that don't comply. It contains the answers: don't use it as a reference for the exercise.
