---
original: 7c420351d20e
---
# Who does this file reach?

An invented case. You predict whether a file kept in the cloud reaches someone outside, complete a function that answers the same, fix the buckets that have a rule too many and make a signed URL. The policies and access lists are files in the AWS format: the program doesn't connect to anything or need an account.

You need Python 3.9 or later. Nothing is installed, and no internet or special permissions are needed. The repository's automatic tests run on Ubuntu 24.04. It hasn't been tested on Windows or macOS.

## The files

| File | What it is |
| --- | --- |
| `red/` | The eight buckets of the Red de Bibliotecas Populares Calafate. |
| `teatro/`, `radio/` | The ones for the new case and for the planted error. |
| `cuentas.json`, in each folder | The accounts and whether their general block is on (`prendido`) or off (`apagado`). |
| `piezas.py` | What is already done for your programs. You can read it. |
| `evaluar.py` | Prepares the practice, builds the tables and tests a single bucket or link. |
| `revisar.py` | Checks what you wrote. It has the cases with their answers: open it after you finish. |
| `inicial/` | The two programs with their five gaps. |
| `solucion/` | The complete programs, the tables and the fixed buckets. For later. |

`preparar en` creates `trabajo/`, with `publico.py`, `enlaces.py`, `ocho.csv`, `enlaces.csv`, `teatro.csv`, two invented keys in `claves.json` and a copy of the eight buckets in `depositos/`. Without `en`, it prepares them in Spanish. `probar.sh` and `probar.py` are for whoever maintains the class.

## Using it

From this folder:

```sh
python3 evaluar.py preparar en
python3 revisar.py publico
python3 evaluar.py tabla ocho
python3 revisar.py arreglo
python3 revisar.py enlaces
python3 evaluar.py tabla enlaces
python3 evaluar.py tabla teatro
python3 revisar.py
```

The last command checks everything. With Bash, `bash preparar.sh en` and `bash check.sh` also work. To start again, rename `trabajo/`.

For a single bucket, the folder and the name. The options can be combined:

```sh
python3 evaluar.py mirar red red-calafate-planillas --sin-bloqueo
python3 evaluar.py mirar trabajo red-calafate-fotos --etiqueta estado=publicado
python3 evaluar.py mirar trabajo red-calafate-fotos --sin-etiqueta
```

`red`, `teatro` and `radio` are the originals; `trabajo`, your copies. `tabla` always uses the originals.

For a link: a name, the file and when it expires. Then, the name and the time it is opened.

```sh
python3 evaluar.py armar tallerista red-calafate-planillas/turnos/2027-03.csv 2027-03-15T10:15:00Z
python3 evaluar.py abrir tallerista 2027-03-15T10:05:00Z
python3 evaluar.py retirar enlaces-marzo
```

`armar` uses the first key left in `claves.json`; with a fourth value, `enlaces-abril`, it uses that one.

## The tables

In `ocho.csv` and `teatro.csv`:

- `predicted` takes one of these four: `anyone`, `anyone with an account`, `nobody outside` or `I can't evaluate this`.
- `rule` takes the one that decided, just one: the `Sid` of a line, `list`, `block` or `none`. If the block or a `Deny` decided, you can name next to it what would open it. With `I can't evaluate this`, put whatever you like.
- `without_block` takes the same as `predicted`, or `same`.

In `enlaces.csv`, `predicted` takes `gets in` or `rejected`, and `rule`, only if it is rejected, `signature`, `expired` or `key`.

`explanation` goes only where your prediction differs. A prediction that is wrong and explained is fine: don't change it. They are separated with commas or semicolons. If a text has commas, it goes in double quotes.

## What it reads, and what it doesn't

It answers for someone outside, who isn't in the organization `o-ejemplo2027`, when they ask to read a file. It reads the bucket policy, with the conditions `StringEquals`, `StringLike` and `StringNotEquals` on a tag of the file, and the two equality ones on `aws:PrincipalOrgID`; the groups in that file's access list; and the general block, as if it were a single switch. Faced with anything else it answers “I can't evaluate this”.

It is for studying. It doesn't replace the provider's tools: don't use it to decide about a real account. The links don't use any provider's format either, and the keys are in plain sight because they are invented.

## If something fails

| What you see | What to do |
| --- | --- |
| `python3: command not found` | Try `python` or `py`. If that doesn't work either, Python 3 has to be installed. |
| `can't open file` | You aren't in this folder. Go into it with `cd` and repeat. |
| `trabajo/ already exists` | You have already prepared it. Go on with those files or rename the folder. |
| `Gap … still has to be completed` | There is a `raise NotImplementedError` left in the file it names. |
| `can't be loaded` | There is a typing error in your program. The message says on which line. Look at the colons and the spaces at the start. |
| `Your program stopped at line…` | The program started and failed there. What follows is Python's message. |
| `can't be read as JSON` | When fixing a bucket, there was a comma too many or too few, or a brace left open. The message says on which line. If you can't find it, copy that file again from `red/`. |
| `I can't evaluate it, because of…` | Your fix uses something the class doesn't read. Look for another way. |
| `The key “enlaces-marzo” is not in…` | You have already retired it. Write it in `claves.json` again as it is here below. |

`claves.json` starts like this:

```json
{
  "enlaces-marzo": "clave-inventada-para-la-clase",
  "enlaces-abril": "otra-clave-inventada"
}
```

If you can't solve it, compare your file with the one in `solucion/`: write down which line changed and go on.
