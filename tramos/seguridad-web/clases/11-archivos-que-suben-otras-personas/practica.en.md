---
original: c5effa5c84d5
---
# Ten files for the shop

The practice adds up to 205 minutes in six parts. Whatever says **Optional** isn’t in that total: you can skip it and still finish. You can stop at the end of any part: the “To pick it up again” note says what to save. If you do it in two sittings, the best break is at the end of part 4, between receiving and returning.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account anywhere.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a route** and note it down:

- **With Python 3.10 or later:** on Linux, macOS or Windows. You do everything.
- **Without installing anything:** you read the same programs, write the same decisions and use the saved outputs at the end. Next to each result write “read”, not “run”.

Don’t open the saved outputs before writing your prediction. A program generates the files; they’re harmless and don’t leave your computer. These tests are done on this application, which is yours: uploading files like these to someone else’s needs their permission.

The programs, their data and their output are in Spanish. These are the words that come up:

| Spanish | English |
| --- | --- |
| `reparacion`, `cuenta`, `numero` | repair, account, number |
| `archivo`, `nombre`, `tipo`, `contenido`, `tamano` | file, name, type, content, size |
| `subir`, `devolver`, `guardado` | upload, return, where it was saved |
| `lugar`, `anotar`, `usado_por` | place, note down, used by |
| `tipo_permitido`, `PERMITIDOS`, `IMAGENES`, `TERMINACION` | allowed type, allowed, images, ending |
| `MAXIMO_POR_PEDIDO`, `CUPO_ARCHIVOS`, `CUPO_BYTES` | maximum per request, quota of files, quota of bytes |
| foto, texto, puntos, pagina, igual, grande, presupuesto, ajena, mezcla | photo, text, dots, page, same, big, quote, someone else’s, mix |

## 1. Install and read (25 min)

The **terminal** is a window where you type a command, press Enter and read the answer.

1. Get the lab: download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Open the terminal and go into the folder with `cd`, a space and the path to `tramos/seguridad-web/labs/11-archivos-que-suben-otras-personas`. If the path has spaces, put it in quotes. To confirm, `ls` shows the files: `taller.py` has to be there.
3. Prepare a **virtual environment**, a folder with its own copy of Python, and install Flask there. On Linux or macOS, one command per line. The first creates the environment, the second activates it and the third installs:

   ```sh
   python3 -m venv trabajo/entorno
   source trabajo/entorno/bin/activate
   python -m pip install "Flask==3.1.*"
   ```

   On **Windows**, the commands are in the lab’s README. If something fails, look there under “If something fails”. If it doesn’t work within 15 minutes, switch to the route without installing: you learn the same.
4. Generate the files and look at the table:

   ```sh
   python generar.py
   ```

   Each line shows the name it’s sent with, the type it says it is, how many bytes it has and what it starts with. They’re left in `trabajo/archivos`: open `foto.png` and `texto.png` with the program you use to see photos. What happens with each one?
5. Open `taller.py` and read it. This is what may be new:

   | In the program | What it does |
   | --- | --- |
   | `request.files.get("archivo")` | The file that came in the request, or `None` if it didn’t come |
   | `archivo.filename`, `archivo.mimetype` | The name and the type declared by whoever sends it |
   | `archivo.read()` | Its content, in bytes |
   | `lugar(ruta)` | The full path inside the application’s folder |
   | `.write_bytes(contenido)` | Writes those bytes to the disk. If the file exists, it replaces it |
   | `send_file(ruta, mimetype=…)` | Answers with a file and with that type |
   | `abort(404)` | Stops and answers that code |

6. Follow the `subir` function and mark each piece of data chosen by whoever sends the request. Do the same with `devolver`: which value in the database was written by someone else?

Without installing: use **outputs A** instead of point 4.

**To pick it up again:** in each new terminal repeat the `cd` and the command that activates the environment.

## 2. Two readings in English (20 min)

1. Open [File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), by OWASP, and find “File Upload Protection”. Read the first paragraph, “Content-Type Validation”, “File Signature Validation” and “File Storage Location”. Answer:
   - Is a single technique enough? Copy the sentence that tells you.
   - What’s the use of looking at the declared type, if it can’t be trusted?
   - What does it warn about using the signature on its own?
   - Of the three places for storing, which one does the shop use today? Which one will you use?
2. Open [Path Traversal Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Path_Traversal_Prevention_Cheat_Sheet.html) and read “Validate the Resolved Path” up to the Python example. You can skip the other languages. Answer:
   - What’s compared: the text that arrived or the resolved path?
   - Why is `/srv/uploads-old` a problem?
   - Name two reasons not to remove `../` from the text.

**To pick it up again:** save your answers.

## 3. Predict and look (35 min)

1. Copy this table. Complete the columns by looking at `taller.py`, without running anything. Alma uploads all of them except `igual-2`, which Bruno uploads.

   | File | Sent as | What’s special about it | Where is it kept? | With what type does it come back? | Who else receives it? |
   | --- | --- | --- | --- | --- | --- |
   | foto | `radio.png` | Nothing: it’s the legitimate photo | | | |
   | texto | `notas.png` | It’s a text | | | |
   | puntos | `../logo.png` | The name carries `../` | | | |
   | pagina | `frente.png` | It’s an HTML page and says it’s `text/html` | | | |
   | igual-1 | `pantalla.png` | Alma’s photo | | | |
   | igual-2 | `pantalla.png` | Bruno’s, with the same name | | | |
   | grande | `enorme.png` | It’s about 3 million bytes | | | |
   | presupuesto | `presupuesto.pdf` | A legitimate PDF | | | |
   | ajena | `otra.png` | Alma uploads it to Bruno’s repair | | | |
   | mezcla | `tapa.png` | A photo with a text stuck on behind it | | | |

2. Run the copy without the fix and compare it with your table:

   ```sh
   python recorrer.py sin_arreglo
   ```

   “Al subir” (on upload) shows the code and what changed on the disk: `nuevo` is new and `REEMPLAZA` means it replaces. “Al devolver” (on return) shows what each account receives: `se muestra` is displayed, `se descarga` is downloaded, `con` and `sin nosniff` are with and without it, and `NO es el que se envió` means it isn’t the one that was sent. For each difference from your table, note what you had looked at and what had to be looked at.
3. Where does a name land? Before running `python rutas.py`, predict these six: `radio.png`, `../logo.png`, `2026/../radio.png`, `../fotos-viejas/radio.png`, `/otra/radio.png` and `....//logo.png`. “Mismas letras” (same letters) says whether the path starts with the same text as the folder. “Adentro” (inside), whether it’s really there. Which one contradicts itself? What does the last line show?
4. Look at it in your browser:

   ```sh
   python mirar.py sin_arreglo
   ```

   Open `http://127.0.0.1:8018`, which is your own computer. Look at the logo. Predict what `texto` will show and what `pagina` will show, and open them with `abrir` (open). `pagina` carries a harmless script that changes the tab’s title to “cambiado” (changed). Did it run? Which site does that page belong to, as far as the browser is concerned? Stop it with Ctrl+C in the terminal.

Without installing: use **outputs B**, **C** and the first half of **D**.

**To pick it up again:** save the table.

## 4. Receive and save (65 min)

**First, the tests** (25 min).

1. Open `pruebas.py`. `setUp` builds a new folder and a new database before each test. `subir` sends a file, `pedir` requests it and `en_disco` returns everything in the folder. `test_foto` and `test_permiso` are complete. Run `python pruebas.py`: `test_foto` passes and `test_permiso` fails. It’s right for it to fail, because the shop still lets people upload to someone else’s repair.
2. Write these five where it says “Parte 4”:

   | Test | What it checks |
   | --- | --- |
   | `test_texto` | A text and a page, both called `notas.png`, receive 415, and the disk stays the same |
   | `test_puntos` | After uploading `../logo.png`, the logo is the usual one: `self.en_disco()["publica/logo.png"]` equals `datos.LOGO` |
   | `test_iguales` | Alma and Bruno upload `pantalla.png` with different photos, and each account receives its own |
   | `test_grande` | A file of more than 2,000,000 bytes receives 413, and the disk stays the same |
   | `test_cupo` | After 10 files, Alma’s next one receives 409, and Bruno can still upload |

   `datos.imagen(60, 160, 80)` builds another photo; the three numbers are the color. `datos.imagen(1, 2, 3, lado=1000, nivel=0)` builds a huge one. To repeat something ten times: `for _ in range(10):`.

   To start, copy `test_permiso` with its indentation, and change its name and what it uploads. `self.assertEqual(a, b)` fails if `a` and `b` are different; `self.assertIn(a, (403, 404))`, if `a` isn’t in the list. `PAGINA` and `FOTO` are contents ready to upload.
3. Predict which ones will fail and run `python pruebas.py`. The five new ones and `test_permiso` have to fail. If one passes without the fix, it isn’t testing what it says.

**Then, the fix** (40 min). Change `subir` piece by piece and run the tests after each one.

4. **Permission.** Before touching `request.files`, look up the repair with `reparacion_de(cuenta, numero)`. If it gives `None`, `abort(404)`.
5. **Size.** In `create_app`, next to `SESSION_COOKIE_SAMESITE="Lax"`, add `MAX_CONTENT_LENGTH=MAXIMO_POR_PEDIDO`. Flask answers 413 by itself.
6. **Type.** Write `tipo_permitido`. `pathlib.PurePath(nombre).suffix` gives the extension, with the dot; `.lower()` converts it to lowercase; `contenido.startswith(…)` compares the first bytes. It has to return the type **from the list**, or `None`. In `subir`, if it gives `None`, `abort(415)`.
7. **Quota.** `usado_por(cuenta)` returns `["archivos"]` and `["bytes"]`. If this file would go over either of the two limits, `abort(409)`. With how many files already uploaded do you have to stop?
8. **Name and place.** Save in `"archivos/"` plus `secrets.token_hex(16)`. The `archivos` folder already exists and is outside `publica`. In `anotar`, send the type that `tipo_permitido` returned.
9. Run `python pruebas.py`: all seven have to pass. Look at the order of your function: is there any path that saves and then answers no?
10. With your fix, does `../logo.png` get in or is it rejected? Both answers are valid. Write which one you chose and why it doesn’t put the logo at risk. If you reject it, remove from `test_puntos` the part that requests the file.

Without installing: write the tests, `tipo_permitido` and `subir` on paper. Follow the ten files through your function with your finger and compare with **outputs E** and with “Al subir” in **F**.

**To pick it up again:** save `taller.py` and `pruebas.py`. It’s the best break: the shop already receives properly, and it still returns any file to any account.

## 5. Return, and what’s still unsolved (35 min)

1. Write the three missing tests:

   | Test | What it checks |
   | --- | --- |
   | `test_ajena` | Alma uploads a photo. Bruno requests it and receives 403 or 404 |
   | `test_tipo` | A real photo that says it’s `text/html` comes back as `image/png`, with `nosniff`, and is displayed |
   | `test_presupuesto` | The PDF comes back whole and with a `Content-Disposition` that starts with `attachment` |

   Headers are read with `respuesta.headers.get("X-Content-Type-Options")`. The PDF is `pdf()`, and the declared type goes at the end: `tipo="application/pdf"`. All three have to fail.
2. Fix `devolver`:
   - look up the row and then the repair, with `reparacion_de(cuenta, fila["reparacion"])`. If either is missing, 404;
   - pass `send_file` `mimetype=fila["tipo"]`, which the server has now decided, and `as_attachment=fila["tipo"] not in IMAGENES`;
   - so that the download has a useful name, add `download_name=f"archivo-{numero}" + TERMINACION.get(fila["tipo"], "")`;
   - keep the response in a variable, add `respuesta.headers["X-Content-Type-Options"] = "nosniff"` to it and return it.
3. Run `python pruebas.py`: all ten have to pass. Then run `python check.py`. It uploads new files to your application and at the end it **tests your tests**: it adds one fault at a time and sees whether you find out. It marks what’s missing with `REVISAR` (review). It has to end in “Todo coincide” (everything matches). `bash check.sh` does the same as `python3 check.py`.
4. Run `python recorrer.py` and complete your table with two columns: what you observed after the fix and **the rule that decided**. The legitimate photo has to stay the same. In the browser, `python mirar.py` shows the same: `presupuesto` is downloaded and `igual-2` gives 404, because it’s Bruno’s and there you’re signed in as Alma.
5. `mezcla` passed every rule. Answer: what did the type rule look at and what didn’t it? What can you claim about that file? Choose a layer from reading 3 that would help and say what it doesn’t guarantee.
6. The shop has files from **before** the fix, in `publica/fotos` and with the declared type. Write in three steps what you would do with them, without losing the legitimate photos.
7. **Optional: undo a fix**, about 5 more minutes. Remove `.lower()` from `tipo_permitido`. Predict whether your tests warn you and whether `check.py` does. Run both, and put it back. Which test would you add?

Without installing: write `devolver` on paper and compare with **outputs F** and the second half of **D**.

**To pick it up again:** save the table, `taller.py`, `pruebas.py` and the output of `check.py`. When you finish the class, delete the `trabajo` folder.

## 6. The choir’s archive (25 min)

On paper and with **no help**. Fictional case.

A choir has an application where each member keeps sheet music and photos. There are four rules:

1. Only PDF and JPG get in. The extension and the first bytes have to match.
2. A file, and any copy of it, belongs only to whoever uploaded it.
3. It comes back with the type the server decided and with `nosniff`. Photos are displayed; everything else is downloaded.
4. A name that comes from outside can’t take the program out of the intended folder.

All six routes require being signed in. `persona` (person) is always the session’s account:

| | Route | What it does |
| --- | --- | --- |
| A | Upload | Converts the extension to lowercase and checks that it’s `.pdf` or `.jpg`. Notes the type that goes with that extension. Saves under a random name in a private folder |
| B | Cover | The covers are JPG photos that the choir put there, not a member, and they’re for everyone. Joins `/coro/portadas` with the name that comes in the address and resolves the path. If the text of the path starts with `/coro/portadas`, it sends that file as `image/jpeg`, with `nosniff`. If not, 404 |
| C | View | Looks up the file by number and by `persona`; if there’s none, 404. Sends the noted type and `nosniff`. Displays the JPGs and downloads the PDFs |
| D | Thumbnail | Looks up the small copy of a photo by number and sends it as `image/jpeg`, with `nosniff` |
| E | Previous version | Looks up by number and by `persona`; if there’s none, 404. Sends the type the browser declared when it was uploaded, with `nosniff`, and displays it |
| F | Delete | Looks up by number and by `persona`; if there’s none, 404. Deletes from the disk the path noted in that row, and then the row |

Someone in the choir did a single test: they uploaded `nota.txt` and received 415. They wrote: “it’s been verified that only PDFs and photos get in”.

Hand in:

- for each route, whether it follows the four rules; if not, which one it breaks and with what file or request it shows;
- for each one that doesn’t, the smallest change that fixes it;
- for A, a test: what you upload, which two things you look at and what you expect, and another one showing that legitimate use still works;
- what that person’s test proves and what it doesn’t;
- what you can’t know from what’s on this page.

**To pick it up again:** save your ruling before opening the solution.

## Saved outputs for the route without installing

They come from a real run of this lab in the repository’s automated tests, on December 26, 2026, on Ubuntu 24.04 with Python 3.12.3, Flask 3.1.3 and SQLite 3.45.1. The browser ones are from Chrome 158 and Firefox 161, which gave the same. It wasn’t looked at in Safari, on Windows, on macOS or on a phone.

**Outputs A.** `generar.py`. The columns are file, sent as, says it is, bytes and starts with:

```text
archivo      se manda como    dice ser            bytes  empieza con
foto         radio.png        image/png             136  '\x89PNG\r\n\x1a\n'
texto        notas.png        image/png              31  'Esto es '
puntos       ../logo.png      image/png             135  '\x89PNG\r\n\x1a\n'
pagina       frente.png       text/html             130  '<!doctyp'
igual-1      pantalla.png     image/png             136  '\x89PNG\r\n\x1a\n'
igual-2      pantalla.png     image/png             136  '\x89PNG\r\n\x1a\n'
grande       enorme.png       image/png         3001298  '\x89PNG\r\n\x1a\n'
presupuesto  presupuesto.pdf  application/pdf       329  '%PDF-1.4'
ajena        otra.png         image/png             133  '\x89PNG\r\n\x1a\n'
mezcla       tapa.png         image/png             180  '\x89PNG\r\n\x1a\n'
Quedaron en trabajo/archivos.
```

`\x89` is one byte written in hexadecimal. `foto` opens and can be seen. `texto` can’t be displayed as an image.

**Outputs B.** `rutas.py`. The columns are name, lands in, same letters and inside. The last part is what happens when `../` is removed once instead of checking:

```text
nombre                       cae en                           mismas letras  adentro
radio.png                    publica/fotos/radio.png          sí             sí
../logo.png                  publica/logo.png                 no             no
2026/../radio.png            publica/fotos/radio.png          sí             sí
../fotos-viejas/radio.png    publica/fotos-viejas/radio.png   sí             no
/otra/radio.png              fuera de la aplicación           no             no
....//logo.png               publica/fotos/..../logo.png      sí             sí

Borrando «../» una vez, en lugar de comprobar:
../logo.png                  publica/logo.png                 no             no
```

**Outputs C.** `recorrer.py sin_arreglo`. The last two lines say that the shop’s logo was changed and that Alma’s photo opens without signing in:

```text
== Al subir
foto         Alma, reparación 1    201  nuevo publica/fotos/radio.png
texto        Alma, reparación 1    201  nuevo publica/fotos/notas.png
puntos       Alma, reparación 1    201  REEMPLAZA publica/logo.png
pagina       Alma, reparación 1    201  nuevo publica/fotos/frente.png
igual-1      Alma, reparación 1    201  nuevo publica/fotos/pantalla.png
igual-2      Bruno, reparación 2   201  REEMPLAZA publica/fotos/pantalla.png
grande       Alma, reparación 1    201  nuevo publica/fotos/enorme.png
presupuesto  Alma, reparación 1    201  nuevo publica/fotos/presupuesto.pdf
ajena        Alma, reparación 2    201  nuevo publica/fotos/otra.png
mezcla       Alma, reparación 1    201  nuevo publica/fotos/tapa.png
== Al devolver
foto         Alma   200 image/png, se muestra, sin nosniff, igual al enviado
foto         Bruno  200 image/png, se muestra, sin nosniff, igual al enviado
texto        Alma   200 image/png, se muestra, sin nosniff, igual al enviado
texto        Bruno  200 image/png, se muestra, sin nosniff, igual al enviado
puntos       Alma   200 image/png, se muestra, sin nosniff, igual al enviado
puntos       Bruno  200 image/png, se muestra, sin nosniff, igual al enviado
pagina       Alma   200 text/html, se muestra, sin nosniff, igual al enviado
pagina       Bruno  200 text/html, se muestra, sin nosniff, igual al enviado
igual-1      Alma   200 image/png, se muestra, sin nosniff, NO es el que se envió
igual-1      Bruno  200 image/png, se muestra, sin nosniff, NO es el que se envió
igual-2      Bruno  200 image/png, se muestra, sin nosniff, igual al enviado
igual-2      Alma   200 image/png, se muestra, sin nosniff, igual al enviado
grande       Alma   200 image/png, se muestra, sin nosniff, igual al enviado
grande       Bruno  200 image/png, se muestra, sin nosniff, igual al enviado
presupuesto  Alma   200 application/pdf, se muestra, sin nosniff, igual al enviado
presupuesto  Bruno  200 application/pdf, se muestra, sin nosniff, igual al enviado
ajena        Alma   200 image/png, se muestra, sin nosniff, igual al enviado
ajena        Bruno  200 image/png, se muestra, sin nosniff, igual al enviado
mezcla       Alma   200 image/png, se muestra, sin nosniff, igual al enviado
mezcla       Bruno  200 image/png, se muestra, sin nosniff, igual al enviado
== Lo público, sin entrar
el logo del taller: CAMBIADO
/publico/fotos/radio.png, la foto de Alma: 200
```

**Outputs D.** What the browser showed. First half, the copy without the fix. “Se ve la imagen” means the image is seen; “imagen rota”, a broken image; “es una página y corrió su script”, it’s a page and its script ran:

```text
sin_arreglo  foto         image/png: se ve la imagen
sin_arreglo  texto        image/png: imagen rota
sin_arreglo  puntos       image/png: se ve la imagen
sin_arreglo  pagina       text/html: es una página y corrió su script
sin_arreglo  igual-1      image/png: se ve la imagen
sin_arreglo  igual-2      image/png: se ve la imagen
sin_arreglo  grande       image/png: se ve la imagen
sin_arreglo  presupuesto  application/pdf: no es una página
sin_arreglo  ajena        image/png: se ve la imagen
sin_arreglo  mezcla       image/png: se ve la imagen
```

“Se ve la imagen” in `igual-1` doesn’t mean it’s Alma’s: look at outputs C. Second half, with the solution’s fix and Alma’s account. “No entró” means it didn’t get in:

```text
taller       foto         image/png: se ve la imagen
taller       texto        no entró (415)
taller       puntos       image/png: se ve la imagen
taller       pagina       no entró (415)
taller       igual-1      image/png: se ve la imagen
taller       igual-2      text/html: es una página
taller       grande       no entró (413)
taller       presupuesto  no se abrió en la pestaña
taller       ajena        no entró (404)
taller       mezcla       image/png: se ve la imagen
```

`igual-2` is Bruno’s: what’s seen is the 404 error page. `presupuesto` didn’t open in the tab because it was downloaded. And the `pagina` file, sent in eight ways (“sin tipo” is with no type):

```text
la página, text/html, sin nosniff: text/html: es una página y corrió su script
la página, text/html, con nosniff: text/html: es una página y corrió su script
la página, image/png, sin nosniff: image/png: imagen rota
la página, image/png, con nosniff: image/png: imagen rota
la página, text/plain, sin nosniff: text/plain: no es una página
la página, text/plain, con nosniff: text/plain: no es una página
la página, sin tipo, sin nosniff: text/html: es una página y corrió su script
la página, sin tipo, con nosniff: text/plain: no es una página
```

**Outputs E.** The solution’s tests against the application without the fix. Only the lines with the result are left, and where there were bytes of two photos it says “dos fotos distintas” (two different photos):

```text
FAIL: test_ajena (__main__.Archivos.test_ajena)
AssertionError: 200 not found in (403, 404)
FAIL: test_cupo (__main__.Archivos.test_cupo)
AssertionError: 201 != 409
FAIL: test_grande (__main__.Archivos.test_grande)
AssertionError: 201 != 413
FAIL: test_iguales (__main__.Archivos.test_iguales)
AssertionError: dos fotos distintas
FAIL: test_permiso (__main__.Archivos.test_permiso)
AssertionError: 201 not found in (403, 404)
FAIL: test_presupuesto (__main__.Archivos.test_presupuesto)
AssertionError: False is not true
FAIL: test_puntos (__main__.Archivos.test_puntos)
AssertionError: dos fotos distintas
FAIL: test_texto (__main__.Archivos.test_texto)
AssertionError: 201 != 415
FAIL: test_tipo (__main__.Archivos.test_tipo)
AssertionError: 'text/html' != 'image/png'
Ran 10 tests in 0.175s
FAILED (failures=9)
```

**Outputs F.** `recorrer.py`, with the solution’s fix. “(al azar)” (random) replaces a name that’s different in each run, and “no guarda nada” means it saves nothing:

```text
== Al subir
foto         Alma, reparación 1    201  nuevo archivos/(al azar)
texto        Alma, reparación 1    415  no guarda nada
puntos       Alma, reparación 1    201  nuevo archivos/(al azar)
pagina       Alma, reparación 1    415  no guarda nada
igual-1      Alma, reparación 1    201  nuevo archivos/(al azar)
igual-2      Bruno, reparación 2   201  nuevo archivos/(al azar)
grande       Alma, reparación 1    413  no guarda nada
presupuesto  Alma, reparación 1    201  nuevo archivos/(al azar)
ajena        Alma, reparación 2    404  no guarda nada
mezcla       Alma, reparación 1    201  nuevo archivos/(al azar)
== Al devolver
foto         Alma   200 image/png, se muestra, con nosniff, igual al enviado
foto         Bruno  404
puntos       Alma   200 image/png, se muestra, con nosniff, igual al enviado
puntos       Bruno  404
igual-1      Alma   200 image/png, se muestra, con nosniff, igual al enviado
igual-1      Bruno  404
igual-2      Bruno  200 image/png, se muestra, con nosniff, igual al enviado
igual-2      Alma   404
presupuesto  Alma   200 application/pdf, se descarga, con nosniff, igual al enviado
presupuesto  Bruno  404
mezcla       Alma   200 image/png, se muestra, con nosniff, igual al enviado
mezcla       Bruno  404
== Lo público, sin entrar
el logo del taller: el de siempre
/publico/fotos/radio.png, la foto de Alma: 404
```

> **Source:** the readings in part 2 are “File Upload Protection”, from [File Upload Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html), and “Validate the Resolved Path”, from [Path Traversal Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Path_Traversal_Prevention_Cheat_Sheet.html), both by the OWASP Cheat Sheets Series Team, with [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). How a file is received in Flask, from [Uploading Files](https://flask.palletsprojects.com/en/stable/patterns/fileuploads/), which is only linked. The lab and the cases are our own.
