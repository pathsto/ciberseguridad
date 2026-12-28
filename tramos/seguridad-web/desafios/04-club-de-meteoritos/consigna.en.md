---
original: a9cf2e03bd60
---

A club receives photos, links and requests for analyses from people who believe they have found a meteorite. It uses a key from a laboratory and packages other people wrote. You decide what to do about what has already leaked, and fix the application so that it trusts only what it has checked.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Do parts 1 and 2, which use classes 13 and 14. Parts 3, 4 and 5 use classes 11, 12 and 15, to go deeper: you can skip them. The essential one takes about 80 minutes, and the full one about 180.
-->

- **Help allowed: documentation.** Classes 11 to 15 and Python’s documentation, for [ipaddress](https://docs.python.org/3/library/ipaddress.html), [sqlite3](https://docs.python.org/3/library/sqlite3.html) and [json](https://docs.python.org/3/library/json.html), are fine. The assistant is optional and only comes in once you have finished.
- **Where it is done.** On your computer, with Python 3.9 or later, and in a text file. There is nothing to install: the packages in part 2 are made up.
- **At your own pace.** You can stop between one part and the next, and there is no limit on attempts.

## The case

Fictional case, with made-up people, keys and packages. **The output of the commands was prepared for the case.** A meteorite club helps people find out whether a stone came from space. Each person with an account registers their stone, uploads photos, leaves the link to a page where they talked about it and asks for an analysis. An outside laboratory does the analysis, and accepts the requests that bring the club’s key. Each account has a quota of analyses.

The club can go a few days without asking for analyses. What it does not want is someone else asking for them in its name.

### The keys

The laboratory’s keys start with `mto_`. Here they are written shortened. The repository is private: the four people who write the program read it. Today is 1 December 2026.

```text
$ git grep -n "mto_"
claves.ejemplo.env:1:CLAVE_LABORATORIO=mto_CAMBIAR_ESTA_CLAVE
meteoritos.py:19:        self.clave = entorno.get("CLAVE_LABORATORIO", "mto_h7Rk…jQk3")

$ git log --all --oneline --name-status -G"mto_"
e5c0b71 Clave nueva, página de la piedra y registro
M       meteoritos.py
90d2fa4 Ejemplo de configuración
A       claves.ejemplo.env
3b7e418 Primera versión
A       meteoritos.py
```

`mto_CAMBIAR_ESTA_CLAVE` means “change this key”. The three commit messages say, from the bottom up: first version; example configuration; new key, stone page and log.

- `3b7e418` is from May. It had another key written in it, `mto_Zt4c…pV8w`. At that time neither the stone’s page nor the log existed.
- `e5c0b71` is from October. It changed that key for `mto_h7Rk…jQk3`, and added the stone’s page and the log. Since that day, everyone who owns a stone opens its page.
- `registro.txt`, the log, is not in Git. On Sundays it is copied to a shared folder that twelve people from the club read. It has lines such as `ana pidió un análisis con la clave mto_h7Rk…jQk3` (“ana asked for an analysis with the key …”).
- On an old computer, a note turned up with a third key, `mto_q9Bd…Zn1x`.

The laboratory shows this:

| Key | Status | Today’s test |
| --- | --- | --- |
| `mto_h7Rk…jQk3` | active | accepted |
| `mto_Zt4c…pV8w` | active | accepted |
| `mto_q9Bd…Zn1x` | revoked in July | rejected |

The application uses only the first one.

### The packages

Another of the club’s programs makes the thumbnails of the photos and the labels. Its `requirements.txt` says this:

```text
imagen-chica==2.9.1 --hash=sha256:a0791f27e56cd0480252dceffbd3cb74fe65748c64390ac76bcbaf9f27c68380
mapa-facil==1.4.0
etiquetas-web==0.8.2 --hash=sha256:90664b46a7ef56f1d5b0e2b9f5d22422637860f33a509cd016991fd464e95886
```

`imagen-chica` also uses `numeros-rapidos`, which is not on the list. Version 3.1.4 is installed on the club’s computer.

Olga downloaded each file from its project’s page, compared the hash with the one the project shows and wrote it down on a sheet that only she can change:

| Package | SHA-256 |
| --- | --- |
| `imagen-chica` 2.9.1 | `a0791f27e56cd0480252dceffbd3cb74fe65748c64390ac76bcbaf9f27c68380` |
| `imagen-chica` 2.10.0 | `51a3b6e037c53512455820643fbaa0ceda6c6aafdb56ac0b88c74ff5f6dec55c` |
| `numeros-rapidos` 3.1.4 | `a61a5ec17c3aefd4755fb63834958a16907a9c343d5baa5bf04e3d891553c9d6` |
| `mapa-facil` 1.4.0 | `ee8b970985dc30a71ec74d547982f61496e9c9aaccb2f6af83bcf77d206cd692` |
| `etiquetas-web` 0.8.2 | `90664b46a7ef56f1d5b0e2b9f5d22422637860f33a509cd016991fd464e95886` |

The club installs from a mirror where several people can write. When it tried, pip answered this, shortened:

```text
ERROR: Hashes are required in --require-hashes mode, but they are missing from
some requirements. [...] Add lines like these to your requirements files to
prevent tampering.
    mapa-facil==1.4.0 --hash=sha256:06e2b3528e223703973a3492f15d624cb040c7046a343eaa05b5ecc6eeb8d3ee
```

Someone suggests copying that line and that is that.

Three security advisories have arrived too:

| Advisory | Package and versions | Severity | Which part fails | Fixed in |
| --- | --- | --- | --- | --- |
| A | `numeros-rapidos`, before 3.2.0 | critical | `leer_tabla`, with a file crafted on purpose | 3.2.0 |
| B | `imagen-chica`, before 2.10.0 | medium | `abrir`, with a photo crafted on purpose: the program hangs | 2.10.0 |
| C | `etiquetas-web`, before 0.8.0 | high | `pintar`, with a text crafted on purpose | 0.8.0 |

They searched the club’s program and inside the installed packages. The program calls `abrir` with each photo any account uploads. It calls `pintar` with the name of each stone. Nobody calls `leer_tabla`: `imagen-chica` uses only `redondear`. Version 2.10.0 uses the same `numeros-rapidos`, and Olga has not reviewed a newer version of that package yet.

### The application

This is what the club wants:

1. The key comes from the configuration, under the name `CLAVE_LABORATORIO`. If it is missing, empty or the one in the example, the application does not start, and it says which one is missing without showing any value.
2. No key appears in an answer or in the log, not even when something fails.
3. A stone’s page asks for the result at `GET /resultado?piedra=…`, in the application itself, and not at the laboratory. That route answers the laboratory’s text to whoever brought the stone. It answers `404` to another account.

<!-- con-niveles To go deeper, the--><!-- sin-niveles -->The<!-- /sin-niveles --> **photos**:

4. A photo is saved in the photo folder with a random name the server chooses. The name that arrives is not used for saving. When a photo is asked for, a name that is not one of those answers `404`.
5. Only PNG and JPG photos are saved. Two things have to match: the extension, in upper or lower case, and the first bytes, which are `89 50 4E 47 0D 0A 1A 0A` in PNG and `FF D8 FF` in JPG. Otherwise, `400`. More than 2,000,000 bytes, `413`. What is refused does not stay on the disk.
6. When it returns a photo, the server says what type it is according to what it checked, `image/png` or `image/jpeg`, and adds `X-Content-Type-Options: nosniff`.

The **addresses** in `/enlace`:

7. Only `https` pages are fetched. The name is looked up once. **All** the addresses it gives have to be public, and the application connects to one of those. It does not follow redirects. It stops reading if it goes over 100,000 bytes. Anything that does not comply answers `400`.

And **failures**:

8. If there is no way to know how much quota is left, the analysis is not requested. The discount from the quota and the row in `analisis` are both saved or neither is: if the laboratory fails, neither.
9. When something nobody expected fails, the answer is `500`, with a general message and a reference. It says nothing about what is inside.
10. The log has one event per line, in JSON, with `hora` (time, in UTC), `actor`, `accion` (action), `objeto` (object), `resultado` (result: `hecho`, done; `negado`, denied; or `error`) and `referencia` (reference). It records each analysis requested or denied because of the quota, each photo saved and each unexpected failure, with the same reference the person saw. It carries neither keys nor the exception’s message.

## The files

- [`meteoritos.py`](meteoritos.py): the application, with its faults put there on purpose.
- [`pruebas.py`](pruebas.py): for your tests. It comes with one written, and a pretend laboratory and network.

Download both from here or from “Working files”, further up. Make two folders, `recibido` (received) and `mio` (mine), with a copy of both files in each. In `recibido`, `meteoritos.py` is not touched. Open the terminal in one of them and run `python3 pruebas.py`; on Windows, `py pruebas.py`. It has to end in `OK`.

The application does not use Flask, so there is no need to install it, it does not open any port and it does not connect to the internet. `self.pedir(account, method, path, …)` sends a request from someone who has already signed in. With `self.laboratorio.anda = False`, the laboratory stops answering. In `self.red.nombres` and `self.red.paginas` you set what each name and each address answers, and `self.red.visitas` says which ones it connected to.

The code is the same as in the Spanish version, so its names are in Spanish:

| In the code | Means |
| --- | --- |
| `Club`, `entorno`, `clave`, `carpeta`, `registro` | the club, configuration, key, folder, log |
| `piedras`: `trajo` | stones: who brought it |
| `cupos`: `cuenta`, `quedan` | quotas: account, how many are left |
| `pedir`, `quien`, `es_suya` | make a request, who is asking, whether it is theirs |
| `/piedra`, `/analisis`, `/resultado` | a stone’s page, ask for an analysis, result |
| `/foto`: `subir`, `ver`, `nombre`, `contenido` | photo: upload, view, name, content |
| `/enlace`: `direccion` | link: address |
| `Laboratorio`: `pedidos`, `anda`, `analizar` | laboratory: requests, whether it is working, analyse |
| `Red`: `nombres`, `paginas`, `visitas`, `bajados` | network: names, pages, visits, pieces downloaded |
| `resolver`, `traer`, `codigo`, `pedazos`, `destino` | look up a name, fetch, code, pieces, target of the redirect |
| `arrancar`, `filas` | start, rows |
| `abrir`, `redondear`, `leer_tabla`, `pintar` | open, round, read a table, draw |

## What to do

**1. The key.**

- **a.** For each of the three keys: who could have seen it, and whether it works today.
- **b.** Write in order what is done with each one, how it is checked and what it costs. Answer too whether deleting it from the files, or rewriting Git’s history, is enough.
- **c.** In `mio`, correct the application so that it keeps rules 1 to 3. `Club` still receives the same things, and `clave` is still the name where it keeps the key.
- **d.** Write tests that **fail with the program you received and pass with yours**. One has to go through the answers and the log looking for the **shape** of a key, `mto_` and 32 letters or digits, also when the laboratory fails.

**2. The packages.**

- **a.** For each advisory: whether it is your version, whether the program reaches that part and with what data. Decide which one comes first and what is done with the other two. For the one left for later, what would make you look at it again.
- **b.** Write `requirements.txt` the way it has to end up, with the advisory you dealt with already solved.
- **c.** Answer the suggestion to copy pip’s line. What will happen when installing from the mirror with your file, if the mirror has not changed? What do you do then?
- **d.** On the club’s computer there is already an environment with these packages. Is it enough to repeat the installation there? How do you check that the update fixed the fault?
- **e.** An assistant suggests installing `fecha-corta` to write a date such as `1/12/2026`. Which four things do you look at before installing a package, and what do you answer in this case?

**3. The photos<!-- con-niveles  (to go deeper)-->.** Correct `subir` and `ver` so that they keep rules 4 to 6, with their tests. The ones that look for a refusal look at the disk too.

**4. The addresses<!-- con-niveles  (to go deeper)-->.** Correct `enlace` so that it keeps rule 7, with its tests. They look at `self.red.visitas`, as well as the answer.

**5. The failures<!-- con-niveles  (to go deeper)-->.** Correct `pedir` and `analisis` so that they keep rules 8 to 10, with their tests. To cause a failure you can switch off the laboratory or change the name of a table: `self.club.con.execute("ALTER TABLE cupos RENAME TO otra")`. An account’s row can be missing too: `self.club.con.execute("DELETE FROM cupos WHERE cuenta = 'ana'")`.

## What you submit

A single text with the five parts<!-- con-niveles , or the first two in the essential version-->: your answers, `meteoritos.py` corrected and your tests with what they gave in each folder. The program and the tests go in only once, with everything inside.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the answers, a program that does what is asked, a complete set of tests you can run against yours and the faults to put back in.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as the assignment, and each part says what its objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **Who could have seen a key:** find in the case the place where it was.
   - **A version:** compare it part by part, as numbers.
   - **A hash:** compare it with Olga’s sheet, at least the first eight characters and the last eight.
   - **Your program:** run your tests and the ones in the solution.
   - **Your tests:** put one fault at a time into your program and see whether one of them notices it.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all five objectives are “achieved”** and you have checked one case of each.<!-- con-niveles  In the essential version the first two count.--> You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the beginning of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste all five parts<!-- con-niveles , or the first two if you did the essential version,--> in a single message.
- **For each objective it answers** “achieved” or “not yet”<!-- con-niveles  (or “not applicable”, if you did the essential version)-->, with a specific case. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can say it ran something when it did not, or call something achieved when it is not. Do not believe it without looking:

- **If it says your program fails,** ask it for the exact case. Write it as a test and run it.
- **If it says a test of yours does not show anything,** ask it which bad program passes it all the same. Make that change in yours and try.
- **If it says “achieved”,** check one case yourself, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You do not know who could have seen a key.** Write down each place where it was and who opens that place. Go back to [reading 1 of class 13](../../clases/13-secretos-que-no-viajan/lectura-1.en.md).
- **You do not know where to start with the keys.** Ask yourself what makes every copy useless at once. Go back to [reading 3 of class 13](../../clases/13-secretos-que-no-viajan/lectura-3.en.md).
- **You do not know which hash to write down.** Ask yourself which file each one came from. Go back to [reading 2 of class 14](../../clases/14-lo-que-instalas-tambien-es-tu-aplicacion/lectura-2.en.md).
- **You do not know which advisory comes first.** Ask the three questions in order. Go back to [reading 3 of class 14](../../clases/14-lo-que-instalas-tambien-es-tu-aplicacion/lectura-3.en.md).
- **A photo is saved outside the folder.** Go back to [reading 1 of class 11](../../clases/11-archivos-que-suben-otras-personas/lectura-1.en.md).
- **The check passes and the connection goes somewhere else.** Count how many times you look up the name. Go back to [reading 3 of class 12](../../clases/12-cuando-el-servidor-busca-una-direccion/lectura-3.en.md).
- **The quota is discounted and there is no analysis.** Go back to [reading 2 of class 15](../../clases/15-fallar-sin-abrir-la-puerta/lectura-2.en.md).
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open “Compare your solution” and read only the part you are on.

> **Source:** the case, the programs, the advisories and the tests are our own. Revoking before deleting, from [Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), by OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summarised in our own words. pip’s message and how hashes are used, from [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), by pip, which is only linked. That a model can state something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2, which is only linked.
