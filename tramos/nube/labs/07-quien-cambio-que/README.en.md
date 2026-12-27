---
original: c329e67ad62d
---
# Who changed what?

An invented case. You read one day of an audit log in the AWS CloudTrail format, put together the timeline of a change, classify what is claimed about it and complete two searches in Python. The program doesn't connect to anything or need an account.

You need Python 3.9 or later. Nothing is installed, and no internet or special permissions are needed. The repository's automatic tests run on Ubuntu 24.04. It hasn't been tested on Windows or macOS.

## The files

| File | What it is |
| --- | --- |
| `red/registro.json` | The eighteen events of the Red de Bibliotecas Populares Calafate. |
| `museo/`, `taller/` | Those of the new case (museum) and of the planted error (workshop). |
| `piezas.py` | What comes already done for your program. You can read it. |
| `registro.py` | Prepares the practice, shows the events and runs your searches. |
| `revisar.py` | Checks what you wrote. It has the answers: open it after you finish. |
| `inicial/` | The program with its three gaps. |
| `solucion/` | The complete program and the tables. For afterwards. |

`python3 registro.py preparar en` creates `trabajo/` (work) in English, with `busquedas.py` (searches), `linea.csv` (timeline), `ocho.csv` (the eight statements), `casos.csv` (cases) and `museo.csv`. Without `en`, it prepares them in Spanish. `probar.sh` and `probar.py` are for whoever maintains the class.

## Using it

From this folder:

```sh
python3 registro.py preparar en
python3 registro.py lista red
python3 registro.py lista red --sin-sesion
python3 registro.py ver red r-07
python3 revisar.py linea
python3 revisar.py ocho
python3 registro.py buscar red
python3 revisar.py busquedas
python3 revisar.py casos
python3 revisar.py museo
python3 revisar.py
```

`lista` lists, `ver` shows one event, `buscar` searches and `--sin-sesion` means “without the session”. The last command checks everything together. `bash check.sh` does the same. To start again, rename `trabajo/`.

## The tables

They are separated with commas or semicolons. If a text has commas, it goes in double quotes. Field names are written as in the file: `errorCode`, `sourceIPAddress`. You can put the whole path, `userIdentity.arn`, and more than one.

- **`linea.csv`:** one row per request, in time order. `who` takes the session if the role is shared. With the others, the role's name. `result` takes `done` or `rejected`. In a rejection, `field` takes `errorCode`. You can add more requests than the ones you are asked for.
- **`ocho.csv` and `museo.csv`:** `verdict` takes `a field shows it`, `a field contradicts it` or `can't be known`. The first two take `event` and `field`; the third, `missing`.
- **`casos.csv`:** `search` takes `policy` or `switched off`; `predicted`, `appears` or `doesn't appear`; and `why` can't be left empty. If your program gives the opposite and the program is right, don't change the prediction: write in `explanation` what you missed.

The checker doesn't read `what`, `missing`, `why` or `explanation`: it sees that they aren't empty where they are needed, and you compare them with the solution yourself.

## What it does, and what it doesn't

The events are a subset of the CloudTrail fields, with invented values. A real event has more fields, and a longer identifier. `accessKeyId` is empty on purpose: AWS warns that this can happen.

The searches only look at the requests named in the instructions. They don't see changes in the general block, in the access lists or in each identity's permissions, and they don't understand AWS's other way of choosing what is recorded, advanced selectors. It is for studying: don't use it to decide about a real account.

## If something fails

| What you see | What to do |
| --- | --- |
| `python3: command not found` | Try `python` or `py`. If that doesn't work either, Python 3 has to be installed. |
| `can't open file` | You aren't in this folder. Go into it with `cd` and repeat. |
| `trabajo/ already exists` | You have already prepared it. Go on with those files or rename the folder. |
| `The first line of … has to be` | The table's header was deleted or changed. Copy the one in the message. |
| `there are too many columns` | A text has commas and is missing its double quotes. |
| `Gap … still has to be completed` | There is a `raise NotImplementedError` left in `busquedas.py`. |
| `can't be loaded` | There is a typing error in your program. The message says on which line. Look at the colons and the spaces at the start. |
| `Your program stopped at line…` | The program started and failed there. What follows is Python's message. |

If you can't solve it, compare your file with the one in `solucion/`: write down which line changed and go on.
