---
original: 623e53ed27ac
---
# Review: putting it all together

An invented case. A program builds an organization's cloud in a folder, makes between five and seven random changes to it and keeps the answer apart. You answer ten access requests on paper, complete a command that compares the cloud with what was decided, fix the cloud, and only then look at what had changed. Nothing connects to a provider or needs an account.

You need Python 3.9 or later. Nothing is installed, and you don't need internet or special permissions. The repository's automated tests run on Ubuntu 24.04. It wasn't tested on Windows or macOS.

## The files

| File | What it is |
| --- | --- |
| `nube.py` | Builds a case, compares your ten answers and shows the list of changes. |
| `piezas.py` | What is already done for your program, with the evaluator from class 2. You can read it. |
| `revisar.py` | Tests your program and checks the corrected cloud. |
| `inicial/` | The program with its five gaps. |
| `caso.py`, `solucion/` | They have the answers: the possible changes and the complete program. For later. |

`armar` (build) creates `trabajo/`, with `comprobar.py` and one folder per case: `practica`, `ensayo` (rehearsal) or `evaluacion`. The last one is for the stage's evaluation: don't build it before then. `python3 nube.py armar en` prepares it in English; the JSON files stay in Spanish. `probar.sh` and `probar.py` are for whoever maintains the class.

## Using it

From this folder:

```sh
python3 nube.py armar en
python3 nube.py pedidos practica
python3 revisar.py programa
python3 trabajo/comprobar.py practica
python3 nube.py respuesta practica
python3 revisar.py nube practica
```

`respuesta` (answer) goes after correcting. `bash check.sh` does both checks together. With `--numero` and a whole number, `armar` repeats that case; without it, it picks one and tells you which. To build another, rename the previous case's folder.

The answer isn't protected: `respuesta.sellada` and `caso.py` can be opened. They are kept apart so that you don't read it by accident.

## The Spanish words in the files

| Spanish | English |
| --- | --- |
| `permitido`, `rechazado` | allowed, rejected |
| `nadie de afuera`, `cualquiera` | nobody from outside, anyone |
| `prendido`, `apagado` | on, off |
| `entra`, `no entra` | gets in, does not get in |
| `quien`, `accion`, `recurso`, `espero` | who, action, resource, what I expect |
| `recibe`, `minutos`, `segundo_factor` | who receives it, minutes, second factor |
| `bloqueo`, `lista`, `etiquetas` | general block, access list, tags |
| `lecturas`, `guardado_en` | reads, where it is kept |
| `almacenamiento`, `accesos`, `credenciales`, `contenedor`, `registro` | storage, accesses, credentials, container, log |

## The ten requests

`pedidos.csv` is separated with commas or semicolons. `predicted` takes `allowed`, `it is forbidden`, `there is no permission` or `I can't evaluate this`. `line` takes the `Sid` of the line that decides, or `list` if the access list decides. They are compared with the cloud **as it reached you**, even if you have already corrected it. The program doesn't read `explanation`.

## What it checks, and what it doesn't

`revisar.py programa` tests whatever you have completed with eighty clouds: with no changes, with one change at a time, and with files missing.

`revisar.py nube CASE` looks at what your cloud allows, not at how you wrote it. It also looks at it with the general block off and with other tags. It accepts more than one correction: for example, the block on, or off with its row updated. In `decidido.json` you can add rows; the ones that were there change only if a request authorises it. If you revert something that had a request, it gives you a note and doesn't count it as a failure. It doesn't read your table, your order or your page: you compare those with the solution.

The evaluator is a cut-down one for studying: S3 files in a single account, with `Effect`, `Principal`, `Action`, `Resource` and three conditions. Don't use it to decide about a real account. The files in `nube/` are an invented summary, not what a provider exports.

## If something fails

| What you see | What to do |
| --- | --- |
| `python3: command not found` | Try `python` or `py`. If that doesn't work either, Python 3 has to be installed. |
| `can't open file` | You aren't in this folder. Go in with `cd` and try again. |
| `trabajo/practica/ already exists` | You have already built it. Go on with that case or rename the folder. |
| `Still to answer` | Some requests have no `predicted`. First all ten. |
| `has too many columns` | A text has commas and is missing its double quotes. |
| `NotImplementedError: gap…` | There is a gap left in `comprobar.py`. `python3 revisar.py programa` tests what you have completed. |
| `can't be loaded` | There is a typing mistake in your program. Look at the colons and the spaces at the start. |
| `Your program stopped at line…` | The program started and failed there. What follows is Python's message. |
| `can't be read: Expecting…` | A JSON file is badly written, nearly always because of one comma too many or too few. The message gives the line. |
| `The rule still has to be closed` | The general block is covering it. Remove it from the bucket. |

If you can't work it out, compare your file with the one in `solucion/`: write down which line changed and go on.
