---
original: 323bc24d5f01
---
# What is inside an image

An invented case. You open a container image as a stack of tar files, find a key that was thought to be deleted, complete a program that applies the layers and build the image again. Everything is files: you don't need Docker, an account or a connection.

You need Python 3.9 or later. Nothing is installed, and no special permissions are needed. The repository's automatic tests run on Ubuntu 24.04. It hasn't been tested on Windows.

## The files

| File | What it is |
| --- | --- |
| `sitio/` | The catalogue site of the Red de Bibliotecas Populares Calafate, its Dockerfile and an invented key. |
| `recetas/` | Three Dockerfiles that build the same site (recipes). |
| `faro/imagen.json` | The image of the new case (lighthouse), for the program to write. Look at it in `trabajo/faro`. |
| `curtiembre/imagen.json` | The one from the report with errors (tannery). |
| `piezas.py` | What comes already done: reading and writing images, and the small builder. You can read it. |
| `imagen.py` | Prepares the practice and opens the images. |
| `revisar.py` | Checks what you wrote. It has the answers: open it after you finish. |
| `inicial/` | The program with its four gaps. |
| `solucion/` | The complete program, the tables and the corrected Dockerfile. For afterwards. |

`python3 imagen.py preparar en` creates `trabajo/` (work) in English, with the images `calafate`, `faro` and `curtiembre`, and with `aplicar.py` (apply), `Dockerfile` (a copy of the one in `sitio/`, for you to correct), `vista.csv` (view), `recetas.csv` and `faro.csv`. Without `en`, it prepares them in Spanish. `probar.sh` and `probar.py` are for whoever maintains the class.

## Using it

From this folder:

```sh
python3 imagen.py preparar en
python3 imagen.py seguir calafate
python3 imagen.py capas calafate
python3 imagen.py leer calafate 2 srv/app/config.ini
python3 imagen.py config calafate
python3 revisar.py vista
python3 revisar.py programa
python3 imagen.py ver calafate
python3 imagen.py buscar calafate TEXT
python3 imagen.py digests calafate
python3 imagen.py alterar
python3 imagen.py armar uno
python3 revisar.py recetas
python3 imagen.py armar corregida
python3 revisar.py corregida
python3 revisar.py faro
python3 revisar.py
```

`ver`, `buscar` and `digests` use your program: it has to be completed first. The last command checks everything together. `bash check.sh` does the same. `alterar` and `armar` write their folders again each time. To start again, rename `trabajo/`.

## The tables

They are separated with commas or with semicolons. If a text has commas, it goes in double quotes.

- **`vista.csv`:** `visible` takes `yes` or `no`. If it is yes, `layer` takes the number of the layer that content comes from.
- **`recetas.csv`:** `in_layer` and `in_config` take `yes` or `no`.
- In those two, if you predicted something else, don't change it: write in `explanation` what you missed.
- **`faro.csv`:** `key_in` takes the number of each layer where that file brings a real key, or `none`. In the row `configuracion` (config), `yes` or `no`. Here you do correct what doesn't match.

## What the builder understands

`armar` reads a short Dockerfile and writes the image in the OCI format. **It isn't Docker**: it imitates what is left in the layers, in the variables and in the history. It always works with the files in `sitio/`, and receives the key in two ways: as `--build-arg CLAVE` and as a secret with `id=clave`.

| Instruction | What it accepts |
| --- | --- |
| `FROM` | Only `base-catalogo:1`, and only once |
| `COPY` | Files from `sitio/`, one by one, and where they go. It doesn't accept `.` or `*` |
| `ARG`, `ENV` | One per line: `ARG CLAVE`, `ENV NAME=value` |
| `RUN` | The commands below, joined with `&&`. Before them it can take `--mount=type=secret,id=clave`, with `target=` or `env=` if you like |
| `USER`, `CMD` | As in Docker |

The commands are `bajar-catalogo --clave-en FILE`, `bajar-catalogo --clave KEY`, `rm`, `rm -r` and `cp SOURCE DESTINATION`. Paths are written in full, from `/`. You can use `$NAME` and `$(cat FILE)`. For anything else it answers “doesn't understand” and says on which line: that doesn't mean it is wrong in Docker.

How it differs from a real image: the layers aren't compressed, it doesn't keep dates or owners of the files, there are no links or several architectures, and it only writes named markers. If the layers are compressed, the digest the manifest writes down for each one is that of the compressed file.

`buscar` finds a text exactly as you write it. It doesn't see a key that is compressed, encrypted or written another way. It is for studying: don't use it to declare a real image clean.

## If something fails

| What you see | What to do |
| --- | --- |
| `python3: command not found` | Try `python` or `py`. If that doesn't work either, Python 3 has to be installed. |
| `can't open file` | You aren't in this folder. Go in with `cd` and repeat. |
| `trabajo/ already exists` | You have already prepared it. Carry on with those files or rename the folder. |
| `I can't find the image` | The message says which ones there are. `alterada`, `rehecha`, `uno`, `dos`, `tres` and `corregida` are created with `alterar` and `armar`. |
| `Gap … still has to be completed` | There is a `raise NotImplementedError` left in `aplicar.py`. |
| `can't be loaded` | There is a typing error in `aplicar.py`. The message says on which line. Look at the colons and the spaces at the beginning. |
| `Your program stopped at line…` | The program started and failed there. What follows is Python's message. |
| `dictionary changed size during iteration` | Go through a copy: `for ruta in list(vista)`. |
| `doesn't exist in that step` | The file wasn't copied, has already been deleted or isn't mounted in that `RUN`. |
| `I can't read trabajo/…` | The image was changed by hand. Create it again with `armar` or `alterar`. If it is `calafate`, `faro` or `curtiembre`, rename `trabajo/`, prepare again and copy your files. |

If you can't solve it, compare your file with the one in `solucion/`: write down which line changed and go on.
