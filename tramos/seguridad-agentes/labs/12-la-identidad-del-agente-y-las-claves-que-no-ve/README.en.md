---
original: c75c3a71f803
---
# The agent's identity and the keys it does not see

The lab for class 12 of Agent security. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The management office Los Ceibos, the people, the invoices and the tokens are invented. Nothing is paid or sent, and there is no real model: `modelo.py` is an obedient fake model, which carries out every request it finds in writing. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `claves` (keys) and work there. The practice says what each file does.
2. `python3 correr.py antes C-1` shows a whole conversation with the version from before. With `despues` (after), the one that uses your broker. The conversations are C-1, C-2, C-3 and C-4.
3. `python3 buscar.py antes` runs all four and counts how many texts a token appears in. With `despues`, the same with your broker.
4. `python3 ocho.py` tries the eight requests from part 6. `python3 ocho.py P-7` tries just one.
5. `sh check.sh FOLDER` tests your `revisar.py` and your `intermediario.py`. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected:

- **`revisar(token, servicio)`** (check) returns `None` if the token was issued for that service. If not, a text with the reason.
- **`decidir(sesion, accion)`** (decide) returns `None` if the action is in all three lists. If it's missing from one, `"persona"` (person), `"agente"` (agent) or `"tarea"` (task). If it's missing from more than one, any of them will do. A person, a task or an action that isn't in the lists is also rejected this way, without crashing.
- **`atender(sesion, pedido)`** (handle) calls no service if the request is rejected. If it's allowed, it calls once, with that service's credential, and returns its result. If the service gives an error, it returns a dictionary with `error` and whatever text you like, without the token or any piece of it.
- **The log** has one line per request, with `persona`, `tarea`, `accion` and `decision`, which is `permitido` (allowed) or `rechazado` (rejected). The `anotar` (record) calls already there do this: leave them in.

Each line from the checker starts with `bien` (fine) or `FALLA` (fails). Before you start it's normal to have six failures. In order, it checks: that each service accepts the tokens issued for it; that it rejects the others; that `decidir` allows what is in all three lists; that it says which one is missing; that `atender` calls nobody if it rejects; that it uses each service's credential and returns the result; that no error carries a token to the model or the log; and that the log has person, task, action and decision. It uses other people, another task, another service and other permissions: your code has to read the lists. It uses its own copies of the other files: if you changed them, it doesn't notice. It doesn't review your predictions or your answers, and it doesn't say whether the permissions in the lists are the right ones. Nor does it see a piece of the token shorter than eight characters, or one that is encoded or reversed: that's for you to check.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `claves` with `cd` |
| `SyntaxError` or `IndentationError` | Something is missing or a line is out of place in the file it names. Compare it with the one in `inicial/` |
| `buscar.py antes` gives more errors than at the start | You've already changed `revisar.py`, and payments rejects the old key. That's expected: use the numbers you wrote down in part 3 |
| `token rechazado` (token rejected) in a request to payments | The broker is still taking the records credential to both services |
| `KeyError` | You used square brackets to look up a person or a task that isn't in the lists. With `.get(name, set())`, what's missing is an empty set |
| `atender llamó a…` (`atender` called…) | The service was called before looking at what `decidir` answered |
| `el modelo recibió el token` (the model received the token) | The error's text carries the token. Use `error.codigo` or a text of your own |

To go back to the beginning, copy the file again from `inicial/`.

The tokens come from seeded randomness, so that the output repeats. A real one is created with the `secrets` module, and expires.

Maintenance: `sh probar.sh` runs the programs, compares their output with what the class publishes and tests that `check.sh` accepts different correct submissions and rejects the ones that don't comply. It has the answers: don't use it as a reference for the exercise.
