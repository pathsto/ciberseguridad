---
original: 1167ddb0fcf1
---
# What can reach what?

An invented case. You read a cloud network in a file, predict which connections get there, complete in Python the function that answers it and correct two firewall rules. The program opens no connection and needs no account.

You need Python 3.9 or later. Nothing is installed, and no internet or special permissions are needed. The repository's automatic tests run on Ubuntu 24.04. It hasn't been tested on Windows.

## The files

| File | What it is |
| --- | --- |
| `calafate/red.json` | The practice's network: subnets, machines, routes, nine rules and twelve connections. |
| `astillero/`, `club/` | Those of the new case (shipyard) and of the planted error. |
| `piezas.py` | What comes already done for your program. You can read it. |
| `redes.py` | Prepares the practice, shows a network and runs your program. |
| `revisar.py` | Checks what you wrote. It has answers: open it after you finish. |
| `inicial/` | The program with its four gaps. |
| `solucion/` | The complete program, the tables and the corrected rules. For afterwards. |

`python3 redes.py preparar en` creates `trabajo/` (work) in English, with `alcance.py` (reach), `reglas.json` (rules), `predicciones.csv` (predictions), `casos.csv` (cases) and `astillero.csv`. Without `en`, it prepares them in Spanish. `probar.sh` and `probar.py` are for whoever maintains the class.

## Using it

From this folder:

```sh
python3 redes.py preparar en
python3 redes.py ver calafate
python3 revisar.py programa
python3 redes.py correr calafate
python3 redes.py probar calafate sitio base 5432
python3 revisar.py predicciones
python3 redes.py correr calafate --corregidas
python3 revisar.py reglas
python3 revisar.py casos
python3 revisar.py astillero
python3 revisar.py
```

`ver` shows a network, `correr` runs every connection and `probar` tries one. The last command checks everything together. `bash check.sh` does the same. To start again, rename `trabajo/`.

At the end of `correr` and `probar` you can ask “what if…?” without changing any file: `--prioridad r-6=1100` (priority), `--publica copias=198.51.100.99` (public address). `--corregidas` (corrected) uses your `reglas.json`, only with `calafate`.

## The Spanish words in the files

| Spanish | English |
| --- | --- |
| `subredes`, `maquinas`, `rutas`, `reglas`, `conexiones` | subnets, machines, routes, rules, connections |
| `nombre`, `rango`, `direccion`, `publica` | name, range, address, public address |
| `identidad`, `grupos` | identity, groups |
| `destino`, `sale_por` | destination, goes out through |
| `sentido`: `entrada`, `salida` | direction: in, out |
| `accion`: `permitir`, `rechazar` | action: allow, reject |
| `prioridad`, `puertos`, `todos`, `nota` | priority, ports, all, note |
| `aplica_a`, `otra_punta`, `todas` | applies to, the other end, all machines |
| `por_defecto` | by default |
| `sitio`, `sitio-nuevo`, `base`, `copias`, `asistente` | site, new site, database, backups, assistant |
| `planos`, `medidas`, `archivo` | drawings, measurements, archive |

## The tables and the rules

Tables are separated with commas or semicolons. If a text has commas, it goes in double quotes.

- **`predicciones.csv` and `astillero.csv`:** `result` takes `gets there`, `no public address`, `no route` or `no permission`. `rule` takes the one that decides, like `r-3`, or `none`. If your prediction doesn't match, don't change it: with something written in `explanation`, the checker takes it as explained.
- **`casos.csv`:** `solved by` takes `network`, `policy` or `both`, and `why` can't be left empty. Here it does have to match.
- **`reglas.json`:** you can delete, change or add rules, with the same fields. `sentido` is `entrada` or `salida`; `accion`, `permitir` or `rechazar`; `prioridad`, a number from 0 to 65535. `aplica_a` and `otra_punta` take `todas`, `grupo:X`, `identidad:X` or a range. `puertos` is `"todos"` or a list, like `[22]`.

The checker doesn't read `why` or `explanation`: it sees that they aren't empty where they are needed, and you compare them with the solution yourself.

## What it does, and what it doesn't

It is a cut-down version for studying. Rules are chosen as in Google Cloud: the smallest number, and in a tie, the one that rejects. What happens if none applies is written in each file, because each provider has its own.

There are only IPv4 addresses and the protocol isn't looked at. Each route says which subnets it is valid in, and it is enough for one to contain the destination: the program doesn't choose between several or look at where it leads. There is no NAT, load balancers or joined networks, and it doesn't see storage, the console or any other service used through the provider's API. Don't use it to decide about a real network.

`revisar.py reglas` looks at what gets there and what doesn't, between all the machines and from the edges of every range you write. It doesn't look at how you wrote it.

## If something fails

| What you see | What to do |
| --- | --- |
| `python3: command not found` | Try `python` or `py`. If that doesn't work either, Python 3 isn't installed. |
| `can't open file` | You aren't in this folder. Go in with `cd` and repeat. |
| `trabajo/ already exists` | You have already prepared it. Carry on with those files or rename the folder. |
| `The first line of … has to be` | The table's header was deleted or changed. Copy the one in the message. |
| `there are too many columns` | A text has commas and is missing its double quotes. |
| `Gap … still has to be completed` | There is a `raise NotImplementedError` left in `alcance.py`. |
| `can't be loaded` | There is a typing mistake in your program. The message says on which line. Look at the colons and the spaces at the start. |
| `Your program stopped at line…` | The program started and failed there. What follows is Python's message. |
| `reglas.json can't be read` | There is a comma missing or left over, often after deleting the last rule. |

If you can't solve it, compare your file with the one in `solucion/`: write down which line changed and go on.
