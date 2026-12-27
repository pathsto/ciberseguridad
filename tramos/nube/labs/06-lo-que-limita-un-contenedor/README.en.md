---
original: 6e11244efabb
---
# What a container limits and what removes the limit

The lab for class 6 of Cloud and container security. You need Python 3.9 or later. You don't need Docker, `sudo`, a connection, a cloud account or to install anything. The organizations and their configurations are invented, and no program launches a container. The programs and their output are in Spanish.

1. Copy the `inicial/` folder to a place of your own, call it `contenedores` and work there. The practice says what each file does.
2. `python3 mirar.py PATH` runs your `revisar.py` on a configuration, or on all those in a folder.
3. `sh check.sh FOLDER programa` tests your `revisar.py` with configurations you haven't seen. `sh check.sh FOLDER sitio` compares your `catalogo.json` with the task sheet. Without the second word, it does both. Without `sh`, for example on Windows: `py comprobar.py FOLDER`.

On Windows, type `py` where it says `python3`. We haven't tested it on Windows.

What is expected:

- **`revisar.py`**: the function `revisar` returns a list with the names from the practice: `root`, `socket`, `carpeta`, `red`, `privilegiado`, `capability`, `filtro` and `memoria`. The order doesn't matter. With privileged mode, `capability` and `filtro` are accepted too, because it includes them. With the socket, `carpeta` is accepted too.
- **`catalogo.json`**: it meets each line of the task sheet and gives nothing extra. The account can be `10001`, `catalogo` or another one that isn't root. The caps are up to you, within what S5 says.

Each line of the checker starts with `bien` (fine) or with `FALLA` (fail), and the one that fails says what to look at. It doesn't review your table, your predictions or your explanations, and it doesn't prove that the site works.

The configurations use eleven fields of `docker inspect`, plus the name. A real container has many more: when it finds a field it doesn't know, `leer.py` answers «no lo puedo evaluar» (I can't evaluate this).

## If something fails

| What you see | What to do |
| --- | --- |
| `command not found: python3`, or Windows opens the store | Try `py` or `python`. If it isn't there, install it from [python.org](https://www.python.org/downloads/) |
| `can't open file` or `No such file` | The terminal is in another folder, or the name is different. Go into `contenedores` with `cd` |
| `IndentationError` or `expected an indented block` | There is too little or too much indentation on the line it names. An `if` and what goes inside it are separated by four spaces |
| `KeyError` | The field's name is misspelled. They go with the JSON's capital letters: `config["CapAdd"]` |
| `Expecting...` or `Illegal trailing comma...` | The JSON has a sign missing or one too many. The message gives the line (`line`). It is usually a comma: it goes between two elements, and not after the last one |
| `el valor de Memory no es del tipo que usa Docker` (the value of Memory isn't of the type Docker uses) | It takes a number in bytes, without quotes or letters |
| `no lo puedo evaluar` and the name of a field | The configuration uses a field the class doesn't look at, or it is misspelled |
| A configuration gives one finding and you expected two | See whether you chained the checks with `elif`: the first one that matches skips the rest |

To go back to the beginning, copy the file again from `inicial/`.

`salidas-docker.txt` comes from a run of `evidencia.sh` on a disposable GitHub machine. Don't run that script on your computer: it gives a container Docker's socket and privileged mode. Outside GitHub it refuses to run.

Maintenance: `bash probar.sh` runs the programs, compares their output with what the class publishes and checks that `check.sh` accepts different correct answers and rejects the ones that don't comply. In CI it also runs `evidencia.sh`. Those files, `comprobar.py` and `solucion/` have the answers: don't open them before finishing.
