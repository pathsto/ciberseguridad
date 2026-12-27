---
original: ad43db1dcfcb
---
# Opening, finding and rebuilding (160 min)

The practice adds up to 160 minutes in six parts. **You can stop after part 3 and go on another day.** Everything stays in `trabajo/` (work).

**Help allowed: documentation** in parts 1, 3, 4 and 5: the readings, the lab's README, the Python documentation and the linked pages. It is for looking up how something is used, not for being given the result. In parts 2 and 6, **no help**: your notes, the two tables from reading 1, these instructions and the files. Everything is free and needs no account. Only part 1 and the download use the internet.

You need Python 3.9 or later. You don't need Docker. **If a step fails, don't go on to the next one:** write down the command and the message, and look at “If something fails” in the README.

**All the cases and the keys are invented.** The images are written by a program that comes with the class, in the OCI format; they didn't come out of Docker. Open only images that are yours or that you have permission to review.

## 1. Two pages (20 min)

1. In [the OCI layer specification](https://github.com/opencontainers/image-spec/blob/v1.1.1/layer.md), read “Applying Changesets” and “Whiteouts”, with “Opaque Whiteout”.
   - What is done if the layer brings a file that already existed?
   - Which layers does a marker act on?
   - If the opaque marker is at the end of the tar, when is it applied?
2. In [the descriptor one](https://github.com/opencontainers/image-spec/blob/v1.1.1/descriptor.md), read “Digests” to the end of “Verification”.
   - What condition does it set for being able to check content that comes from an insecure place?
   - What is worth looking at before calculating the digest?

Copy the short sentence you rely on. If a page doesn't open, go on with the other one and the readings, and write down which one was missing.

**To resume:** keep the answers.

## 2. Opening the image (30 min)

The **Red de Bibliotecas Populares Calafate**, an invented network of community libraries, publishes its catalogue on a site that runs in a container. Its image, `catalogo-web:2027-05`, was published on 3 May 2027 in a place where other libraries download it from. Building it takes a key, used to ask a server for the catalogue. Nahuel Ortiz, who looks after the systems, copied the key, used it and deleted it. Nahuel says it isn't in the image.

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/nube/labs/12-capas-de-una-imagen
   python3 imagen.py preparar en
   ```

   It creates `trabajo/`, with the image in `trabajo/calafate/`. On Windows, the command may be `py` instead of `python3`; we haven't tested it there.
2. **Follow the chain by hand.** With your editor, open `trabajo/calafate/index.json` and look for the manifest's digest. The file with that name, without `sha256:`, is in `trabajo/calafate/blobs/sha256/`. Open it: there are the config and the four layers, in order.
3. Copy the digest of the **second** layer and look at what it brings, with the `tarfile` listing. Change `DIGEST` to the 64 letters and numbers:

   ```sh
   python3 -m tarfile -l trabajo/calafate/blobs/sha256/DIGEST
   ```

4. Now all four together. The class's program uses the same `tarfile`, and doesn't show the folders (`capas` is layers):

   ```sh
   python3 imagen.py capas calafate
   ```

5. **On paper**, apply the layers from 1 to 4. Then complete `trabajo/vista.csv` (view): `visible` takes `yes` or `no`; if it is visible, `layer` takes the number of the layer that content comes from. `explanation` stays empty for now.
6. Compare:

   ```sh
   python3 revisar.py vista
   ```

   Where it differs, don't change your prediction: write in `explanation` what you missed, and run it again.
7. Nahuel says the key isn't there. Look for it in its layer (`leer` is read):

   ```sh
   python3 imagen.py leer calafate 2 srv/app/catalogo.clave
   ```

   Write in two sentences what Nahuel is right about and what not.

**To resume:** keep the table and the manifest's digest. You will use it in part 4.

## 3. The program (45 min)

A real image can have thousands of files. Open `trabajo/aplicar.py` (apply). It has four gaps: each one says `raise NotImplementedError`, and that line is replaced by your code.

| Gap | Function | What it has to do |
| --- | --- | --- |
| 1 | `digest(datos)` | Return `sha256:` and the SHA-256 of those bytes, in hexadecimal |
| 2 | `tapar(vista, marca)` | Cover: take out of `vista` what that marker covers. It returns nothing: it changes the dictionary |
| 3 | `aplicar(capas)` | Inside the `for`: first that layer's markers, then its files |
| 4 | `buscar(capas, texto)` | Search: add to `hallados` (found) a pair `(numero, ruta)` for each file that contains the text |

What you need to know:

- `vista` is a dictionary. The key is the path that is visible, such as `srv/app/a.txt`, and the value, the number of the layer it comes from.
- `capas` is a list. Each layer is a dictionary: the path (`ruta`) and its content, in bytes. The markers are among the paths.
- `partir("srv/app/.wh.a.txt")` (split) gives `("srv/app/", ".wh.a.txt")`. The folder comes with its slash. At the very top it is `""`.
- `es_marca(ruta)` says whether the name starts with `.wh.`. `MARCA` is `".wh."` and `OPACA` is `".wh..wh..opq"`.
- `hashlib.sha256(datos).hexdigest()` gives the hash in hexadecimal.
- To take things out of a dictionary while going through it, go through a copy: `for ruta in list(vista)`.
- `texto in contenido` works with bytes.

In this lab a folder never replaces a file with the same name, or the other way round, and there are no links.

Complete them one at a time. While one is missing, the program tells you which:

```sh
python3 revisar.py programa
```

It tests it with twenty-five small cases. If a failure holds you up for more than 15 minutes, write in plain words what is needed in that gap and go back to the code.

With all four complete, compare with your table and search for the key (`ver` is view):

```sh
python3 imagen.py ver calafate
python3 imagen.py buscar calafate clave-inventada-calafate-7Q2M9X
```

Then break it on purpose: in `tapar`, make it take out everything that **starts with** the deleted name, without asking for the slash. **Predict** which file of `calafate` is going to disappear, and run `ver` again. Put it back as it was.

**To resume:** keep `trabajo/`. **You can stop here.**

## 4. One letter (20 min)

1. Your function `digest` calculates each name again:

   ```sh
   python3 imagen.py digests calafate
   ```

   “Says” is the digest written in the piece that names it: the index or the manifest. “Gives” is the one your function calculated.
2. This command creates two copies with **a single letter** changed in layer 3. In `alterada` (altered) nothing else is touched. In `rehecha` (redone), the digests, the config, the manifest and the index are also written again:

   ```sh
   python3 imagen.py alterar
   ```

   **Predict** what will be different in each one. Only then:

   ```sh
   python3 imagen.py digests alterada
   python3 imagen.py digests rehecha
   ```

3. Compare `python3 imagen.py seguir calafate` with `python3 imagen.py seguir rehecha` (`seguir` is follow). Which digests changed and which didn't? Why did the config's change, if nobody changed the program that starts? Look at `rootfs` in its JSON.
4. Another library receives `rehecha`. What does its tag say? Which piece of data would let it realize that this isn't the one Calafate published? Where does it have to get it from?
5. Write in one sentence what `catalogo-web:2027-05` promises and what its digest promises.

**To resume:** keep the answers.

## 5. Three recipes and a new image (30 min)

In `recetas/` (recipes) there are three Dockerfiles that build the same site: `uno`, `dos` and `tres` (one, two and three). `bajar-catalogo` (download the catalogue) is an invented program: it uses the key and writes `indice.json`, without keeping the key in it.

1. **Before building anything**, read them and complete `trabajo/recetas.csv`: is the key left in a layer?, is it left in the config? Each one takes `yes` or `no`.
2. The class brings a small builder, which imitates what Docker leaves. It receives the key as if you had written `docker build --build-arg CLAVE=… --secret id=clave,src=catalogo.clave .` (`clave` is key). Build all three and search (`armar` is build):

   ```sh
   python3 imagen.py armar uno
   python3 imagen.py buscar uno clave-inventada-calafate-7Q2M9X
   ```

   Repeat with `dos` and with `tres`. Look at `python3 imagen.py config dos`. Then run `python3 revisar.py recetas`. If a prediction differs, leave it and explain in its column.
3. `trabajo/Dockerfile` is Nahuel's. Change it so that the key isn't left anywhere and the site is still whole: `servidor.py`, `config.ini`, `leeme.txt`, `indice.json` and the `CMD`. The README has what the builder understands. **Predict** what the search will say, and (`corregida` is corrected):

   ```sh
   python3 imagen.py armar corregida
   python3 imagen.py buscar corregida clave-inventada-calafate-7Q2M9X
   python3 revisar.py corregida
   ```

   There is more than one way. If yours passes and is different from the solution, it counts.
4. Compare `seguir calafate` with `seguir corregida`: the tag and the manifest's digest.
5. **The old image has already been published.** If the key is cut, the site keeps working with the index it already has; what can't be done is build a new one. Write the note for Celia Brizuela, who coordinates, in six lines at most: what was found and where, what is done first and why, what comes next, and what isn't known. Don't write the key.

**To resume:** keep `trabajo/` and the note.

## 6. The lighthouse (15 min)

**No help.** Fictional case. A lighthouse (`faro`) open to visitors gives appointments with a program in a container. It is going to share the image `turnos-faro:7` with another lighthouse and asks you to look at it first. Nobody tells you whether there is a key, or how many.

```sh
python3 imagen.py capas faro
python3 imagen.py config faro
```

With `python3 imagen.py leer faro CAPA RUTA` (layer number, path) you open a file from a layer. **Don't run `ver` yet.**

1. Complete `trabajo/faro.csv`. `visible` and `layer`, as before. `key_in` takes the number of each layer where that file brings **a real key**, or `none`. An example to fill in isn't a key. In the row `configuracion` (config), only `key_in`, with `yes` or `no`.
2. Write what you answer the lighthouse: whether it can be shared like this, what you would change and whether anything has to be revoked. The image hasn't left its office.
3. Only then compare:

   ```sh
   python3 revisar.py faro
   python3 imagen.py ver faro
   python3 revisar.py
   ```

   In this table, if something doesn't match, correct it and write in `explanation` what confused you. The last command checks everything except your answers on paper: compare those with the solution.

**To resume:** keep everything before opening the solution.

## If you have Docker

It is optional, and we haven't tested this part. With an image of your own, `docker image save -o mia.tar NAME` saves it to a tar. Unpack it in an empty folder and follow the same chain. Depending on the version, you will see `index.json` and `blobs/`, or a `manifest.json` with the list of layers. The layers may be compressed. `docker history --no-trunc NAME` shows the history.
