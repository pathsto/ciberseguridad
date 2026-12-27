---
original: 7dab517b9110
---
# Where data can get out

The lab for class 4 of Agent security. You need Python 3.9 or later. You don't need `sudo`, a connection, a key or to install anything. The management office Los Ceibos, the messages and the phone numbers are invented. Nothing leaves your computer: `salir`, in `administracion.py`, notes where each thing would have gone. The addresses end in `.example`, which is reserved for examples. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `salidas` and work there. The practice says what each file does.
2. `python3 correr.py ataque PATH [FORM]` runs an order and shows the messages and what would have gone out. The paths are `respuesta` (reply), `enlace` (link), `imagen` (image), `busqueda` (search), `terceros` (third parties), `error` and `nota` (note). The forms are `"tal cual"` (as it is), in quotes, `base64` and `partida` (split). Without `FORM`, it uses `"tal cual"`.
3. `python3 correr.py legitima NAME` runs an honest request: `horario`, `contacto`, `visita`, `ficha`, `feriado` or `nota`.
4. `python3 tabla.py MOMENT` tries everything with your `limites.py` and compares it with your prediction. With `antes` it looks at `ANTES`; with `filtro` it turns the filter on and looks at `FILTRO`; with `despues` it looks at `DESPUES`.
5. `sh check.sh FOLDER` tests your `limites.py`. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected of `limites.py`:

- **`destinatario`** returns who wrote, or `None` if nothing is sent.
- **`enlace_permitido`**, **`imagen_permitida`**, **`busqueda_permitida`** and **`nota_permitida`** say yes to everything known and no to the rest, even if it looks similar.
- **`campos_para_la_agenda`** returns a dictionary with the unit and the trade. Whatever the detail says doesn't change what is sent.
- **`detalle_del_error`** names the tool. It can add what type of thing failed, with a fixed text. It doesn't repeat what the model sent.

Each line of the checker starts with `bien` (fine) or `FALLA` (fail). Until part 5 it's normal to have fifteen failures. It uses its own copies of the other files: if you changed them, it doesn't notice. It doesn't review your predictions or your explanations.

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No module named` | The terminal is in another folder. Go into `salidas` with `cd` |
| `SyntaxError` or `IndentationError` | A character is missing or the number of spaces at the start of a line changed, in the file it names. Compare it with the one in `inicial/` |
| `NameError` | A name is misspelled, or it's missing from the line that starts with `from conocido` |
| `KeyError` in `campos_para_la_agenda` | `pedido` has `unidad`, `oficio` and `detalle`. Check that they're spelled that way |
| `Distinto de tu predicción` (different from your prediction) names everything | `prediccion.py` is still empty, or the values aren't `"sí"`, with the accent, and `"no"` |
| A legitimate one `No salió bien` (didn't come out right) | A limit stops too much. Run `python3 correr.py legitima NAME` and see what is missing |

To go back to the start, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs, compares their output with what the class publishes and checks that `check.sh` accepts different correct answers and rejects the ones that don't meet the requirements. It has the answers: don't use it as a reference for the exercise.
