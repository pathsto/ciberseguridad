---
original: 2113d644f1e2
---
# Receiving a model without running anything

Fictional case. The Red de Ludotecas Perinola Violeta, a network of toy libraries, wants to use a model published by a cooperative. Here are the files that arrived and the programs to look at them and compare them without loading them.

**Everything is invented and harmless:** the models have eight numbers. If someone loaded `pesos-2.pkl`, it would show a greeting and nothing else. There is no need to load it.

You need Bash and Python 3.9 or later, on Linux, macOS or Windows with WSL. There is nothing else to install, and you do not need Internet, accounts or special permissions.

## The files

| File | What it is |
| --- | --- |
| `trabajo/pickles/` | The weights in two pickle files |
| `trabajo/publicado/` | The folder the cooperative publishes, version 1.4 |
| `trabajo/copias/` | Five copies of that folder, each with its manifest. Four are altered |
| `trabajo/comparar.py` | Your function. `preparar.sh` creates it from `plantilla.py` |
| `trabajo/respuestas.txt` | The sheet for writing down the results |
| `cabecera.py` | Shows a safetensors file: the length of the header, the header and the numbers |
| `manifiesto.py` | Makes a manifest, verifies it with your function and computes its hash |
| `ronda.py` | Shows the round for part 6 |
| `preparar.sh` and `check.sh` | Set up and check your work, in `trabajo/` |
| `armar.py` | How the files were put together. Read it only when you finish |
| `verificar.py` | What `check.sh` uses. Read it only when you finish |

`probar.sh` is for whoever maintains the class and has the answers: do not open it before you finish.

## The commands

```sh
bash preparar.sh                                          # sets up trabajo/; does not overwrite an existing one
python3 -m pickletools trabajo/pickles/pesos-1.pkl        # lists the instructions, without loading
python3 cabecera.py trabajo/publicado/modelo.safetensors  # shows the header and the numbers
python3 manifiesto.py hacer trabajo/publicado             # writes MANIFIESTO.txt in that folder
python3 manifiesto.py hash trabajo/publicado              # the SHA-256 of that MANIFIESTO.txt
python3 manifiesto.py verificar trabajo/copias/copia-1    # compares the folder with its manifest
python3 ronda.py                                          # the round for part 6
bash check.sh pickles                                     # checks part 2; also: cabecera, manifiesto, ronda
```

**Do not use `python3 -m pickle`:** it looks alike, and it loads the file. Run everything from this folder, not from inside one you received.

`preparar.sh` sets up a random round; `bash preparar.sh 11` always sets up the one in the solution. To have two at once, give another folder: `TRABAJO=trabajo-11 bash preparar.sh 11`, and also `TRABAJO=trabajo-11` before `python3 ronda.py` or `bash check.sh`.

The programs speak Spanish. What you will see most: `largo de la cabecera`, “length of the header”; `pesos`, “weights”; `sesgo`, “bias”; `cambiado`, “changed”; `falta`, “missing”; `sobra`, “extra”; `Todo coincide con su manifiesto`, “everything matches its manifest”; `No coincide con su manifiesto`, “it does not match its manifest”. In the round: `Se pidió la versión 2.1`, “version 2.1 was requested”; `instrucciones`, “instructions”; `SHA-256 calculado al recibirlo`, “SHA-256 computed on arrival”; `en HASH.txt, que vino al lado del archivo`, “in HASH.txt, which came next to the file”; `en la página del autor, abierta por separado`, “on the author's page, opened separately”; `no publica ningún hash ni una firma`, “it publishes no hash and no signature”.

## How to write the answers

One line per result, in `trabajo/respuestas.txt`:

```text
llama: pesos-9                  the file that calls a function
funcion: abs                    the name of the function
renglon: 95                     the number in front of REDUCE
cabecera: 80                    bytes; the same in datos (numbers) and total
publicado: 91d0…                the 64 digits of the hash of the manifest you made
copia-1: changed: notas.txt     same, changed, missing or extra, and the file
otro-camino: copia-7            the copy or copies with another hash for their manifest
ronda-A: yes, requested         yes or no; and requested, another, none or unknown
```

The words in Spanish that the programs show are also valid.

In `copia-1` to `copia-5` goes what `manifiesto.py verificar` says, with that copy's manifest. What you find out with the published hash goes in `otro-camino` (another route).

In the round:

- **yes or no:** whether the file calls a function when it is loaded;
- **requested** (`pedida`): its hash is the one the page shows for the version that was requested;
- **another** (`otra`): it is the one it shows for another version;
- **none** (`ninguna`): the page shows hashes and it is none of them;
- **unknown** (`no se sabe`): the page shows none.

## What it checks and what it does not

`check.sh` builds the files again, in a separate folder, and compares. It tests `comparar` with the five copies and with other cases: it has to return three lists of names, in this order: `cambiados` (changed), `faltan` (missing), `sobran` (extra). It does not matter how you write it or in which order the names are.

It does not read your table, your rule or your note. That is what the prompt and the checklist in part 5 are for.

The class manifest is simple and is not signed. `cabecera.py` only understands F32 numbers: it is no use for a real model.

## If something fails

- **`python3` is not found:** Python is missing. Download it from [python.org](https://www.python.org/downloads/).
- **“Ya hay una carpeta trabajo” (there is already a trabajo folder):** your work is there. If you want to start again, rename it.
- **You loaded `pesos-2.pkl` by accident:** it showed a greeting and nothing else. With someone else's file you would not know that beforehand.
- **“Python no lo entiende” (Python does not understand it):** look at the line it names and the one before. Usually a bracket or the colon of the `for` or the `if` is missing. With `indent`, there are too many or too few spaces at the start.
- **“tiene que devolver tres listas” (it has to return three lists):** `return cambiados, faltan, sobran` goes at the end, lined up with the first `for`.
- **“Tu función comparar falló: KeyError” (your comparar function failed):** you asked for the hash of a name that is not in that dictionary. Ask first with `if nombre in hallado`.
- **A copy has an extra `.DS_Store`:** macOS creates it when you open the folder with Finder. The comparison is right: it is an extra file. Delete it and verify again.
- **You changed something in `trabajo/`:** rename the folder, run `bash preparar.sh` and copy your `comparar.py` and your `respuestas.txt` to the new one. The round will be a different one, unless you give the number in the first line of your sheet.
- **“FALTA” (missing):** that line is empty, or you changed the name before the colon.
- **“REVISAR” (review):** the message says what to look at.

## Maintenance

`bash probar.sh` does the practice from start to finish in a temporary folder, which it deletes on exit. It loads the two pickles it has just built to check that they are harmless, tests the reader with badly made files, other functions that are valid and others that are not, and solves three hundred rounds.
