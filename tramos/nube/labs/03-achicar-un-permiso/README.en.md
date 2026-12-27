---
original: 04b8f04b37fb
---
# Shrinking a permission without stopping the work

The lab for class 3 of Cloud and container security. You need Python 3.9 or later. You don't need `sudo`, a connection, a cloud account or to install anything. The Red de Bibliotecas Populares Calafate, its files and its log are invented, and no program connects to anyone. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `permisos` and work there. The practice says what each file does.
2. `python3 resumen.py registro.json` counts what «copias» used in thirty days.
3. `python3 tabla.py POLICY TABLE` tests each row of a table with a policy.
4. `sh check.sh FOLDER copias` tests the policy and the table of «copias». Without `copias`, it also tests the agent's. Without `sh`, for example on Windows: `py comprobar.py FOLDER copias`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected:

- **`copias.json` and `asistente.json`**: they allow what each task sheet says and nothing else. In each `Allow`, the actions go by name. There can be one rule per action, several actions in one rule or `Deny` rules.
- **`tabla-copias.json` and `tabla-asistente.json`**: each row expects what the task sheet says, and together they notice the badly made policies the checker tests. The number, the order and the names of the rows are up to you. In `espero` put `permitido` or `rechazado`; `allowed` and `rejected` are accepted too.

Each line of the checker starts with `bien` (fine) or `FALLA` (fail), and the one that fails says what to look at. If a row asks for something the task sheet doesn't decide, such as a file in `copias/` with another name, the checker doesn't dispute it. It doesn't review your predictions or your explanations.

The evaluator is for studying. It reads `Effect`, `Action`, `Resource` and three conditions, on storage and with a single policy. To anything else it answers «no lo puedo evaluar» (I can't evaluate this).

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No such file` | The terminal is in another folder, or the name is different. Go into `permisos` with `cd` |
| `No pude leer los archivos: Expecting...` or `Illegal trailing comma...` (I couldn't read the files) | The JSON has a character missing or too many. The message gives the line (`line`). It's usually a comma: it goes between two items, and not after the last one. The mistake may be on the line before |
| `la clave ... está dos veces` (the key is there twice) | Inside the same braces the same field appears twice. For several values, use a list: `["…", "…"]` |
| `a la fila 3 le falta...` (row 3 is missing…) | Compare that row with the two that were already there |
| `la fila 3 usa un comodín` (row 3 uses a wildcard) | A row is a request and names one file. Wildcards go in the policy |
| `no lo puedo evaluar` | The policy uses something outside the part we cover. The line says what |
| The list gives `no hay permiso` (there is no permission) | In the policy, the resource is the bucket, with nothing after it. In the row, the prefix goes in `datos` |
| Saving gives `no hay permiso` and the resource is right | Check whether the condition ended up in the same rule: only the list carries `s3:prefix` |

To go back to the start, copy the file again from `inicial/`.

Maintenance: `sh probar.sh` runs the programs, compares their output with what the class publishes and checks that `check.sh` accepts different correct answers and rejects the ones that don't meet the requirements. It has the answers, and so does `comprobar.py`: don't open them before you finish.
