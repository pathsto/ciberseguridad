---
original: 27aa4faff593
---
# A reference solution

Your functions may be written differently. What has to match is what gets in, where it’s kept and how it comes back.

## 1. The programs

`foto.png` can be seen. `texto.png` can’t be displayed: the program opens it as an image because of the name, and there are letters inside.

In `subir`, whoever sends the request chooses the repair number, the name, the type and the content. The account comes from the session. In `devolver`, `fila["tipo"]` and `fila["guardado"]` look like the shop’s data because they come from the database, but whoever uploaded the file wrote them.

## 2. The readings

**File Upload Protection.**

- It isn’t enough: “no one technique is enough to secure the service”.
- For quickly warning someone who picks the wrong file by accident.
- Not to use it on its own, because it’s easy and common to get around it: “This should not be used on its own, as bypassing it is pretty common and easy”.
- The shop stores inside what’s public, the third option. You’ll use the second, outside what’s public. The first is another machine.

**Validate the Resolved Path.**

- The resolved path.
- It starts with the same letters as `/srv/uploads` and it’s a different folder.
- Two of these: a `../` can be left if it’s removed only once; there are systems where `\` separates folders too; the text may be decoded after the check; it does nothing about a path that starts with `/`.

## 3. Without the fix

| File | Where is it kept? | With what type does it come back? | Who else receives it? |
| --- | --- | --- | --- |
| foto | `publica/fotos/radio.png` | `image/png` | Bruno, and anyone without signing in |
| texto | `publica/fotos/notas.png` | `image/png` | The same |
| puntos | **It replaces `publica/logo.png`** | `image/png` | Everyone who sees the logo |
| pagina | `publica/fotos/frente.png` | **`text/html`** | Bruno. Through `/archivos/` it opens as a page |
| igual-1 | `publica/fotos/pantalla.png` | `image/png`, and **it’s Bruno’s photo** | Bruno, and anyone |
| igual-2 | **It replaces the previous one** | `image/png` | Alma, and anyone |
| grande | `publica/fotos/enorme.png` | `image/png` | Bruno, and anyone |
| presupuesto | `publica/fotos/presupuesto.pdf` | `application/pdf`, displayed | Bruno, and anyone |
| ajena | `publica/fotos/otra.png`, in repair 2 | `image/png` | Bruno, and anyone |
| mezcla | `publica/fotos/tapa.png` | `image/png` | Bruno, and anyone |

**The paths.** The one that contradicts itself is `../fotos-viejas/radio.png`: same letters yes, inside no. The last line shows that `....//logo.png`, after removing `../` once, lands in `publica/logo.png`.

**In the browser.** The logo changed. `texto` gives a broken image. `pagina` opens as a page, and the title becomes “cambiado”: as far as the browser is concerned, it’s one of the shop’s pages.

**What this doesn’t prove:** what any browser does. It was looked at in Chrome and Firefox, on Linux.

## 4. Receive and save

```python
def tipo_permitido(nombre, contenido):
    extension = pathlib.PurePath(nombre).suffix.lower()
    if extension not in PERMITIDOS:
        return None
    tipo, primeros = PERMITIDOS[extension]
    return tipo if contenido.startswith(primeros) else None


def subir(numero):
    cuenta = cuenta_actual()
    if reparacion_de(cuenta, numero) is None:
        abort(404)
    archivo = request.files.get("archivo")
    if archivo is None or not archivo.filename:
        abort(400)
    contenido = archivo.read()
    tipo = tipo_permitido(archivo.filename, contenido)
    if tipo is None:
        abort(415)
    usado = usado_por(cuenta)
    if usado["archivos"] >= CUPO_ARCHIVOS or usado["bytes"] + len(contenido) > CUPO_BYTES:
        abort(409)
    guardado = "archivos/" + secrets.token_hex(16)
    lugar(guardado).write_bytes(contenido)
    return {"archivo": anotar(numero, cuenta, archivo.filename, tipo, len(contenido), guardado)}, 201
```

And in `create_app`:

```python
    app.config.update(SECRET_KEY=secrets.token_hex(32), CARPETA="trabajo/taller", SESSION_COOKIE_SAMESITE="Lax",
                      MAX_CONTENT_LENGTH=MAXIMO_POR_PEDIDO, TRUSTED_HOSTS=["localhost", "127.0.0.1"])
```

In the quota, you stop with 10 already uploaded: `>=`. With `>`, an eleventh would get in.

**The five tests.** One way to write them:

```python
    def test_texto(self):
        for contenido in (b"Esto es un texto", PAGINA):
            antes = self.en_disco()
            respuesta = self.subir(ALMA, 1, "notas.png", contenido)
            self.assertEqual(respuesta.status_code, 415)
            self.assertEqual(self.en_disco(), antes)

    def test_puntos(self):
        respuesta = self.subir(ALMA, 1, "../logo.png", FOTO)
        self.assertEqual(self.en_disco()["publica/logo.png"], datos.LOGO)
        self.assertEqual(self.pedir(ALMA, respuesta).data, FOTO)

    def test_iguales(self):
        otra = datos.imagen(60, 160, 80)
        de_alma = self.subir(ALMA, 1, "pantalla.png", FOTO)
        de_bruno = self.subir(BRUNO, 2, "pantalla.png", otra)
        self.assertEqual(self.pedir(ALMA, de_alma).data, FOTO)
        self.assertEqual(self.pedir(BRUNO, de_bruno).data, otra)

    def test_grande(self):
        antes = self.en_disco()
        respuesta = self.subir(ALMA, 1, "enorme.png", datos.imagen(1, 2, 3, lado=1000, nivel=0))
        self.assertEqual(respuesta.status_code, 413)
        self.assertEqual(self.en_disco(), antes)

    def test_cupo(self):
        for _ in range(taller.CUPO_ARCHIVOS):
            self.assertEqual(self.subir(ALMA, 1, "radio.png", FOTO).status_code, 201)
        antes = self.en_disco()
        self.assertEqual(self.subir(ALMA, 1, "radio.png", FOTO).status_code, 409)
        self.assertEqual(self.en_disco(), antes)
        # The quota is per account: Bruno still can.
        self.assertEqual(self.subir(BRUNO, 2, "radio.png", FOTO).status_code, 201)
```

**`../logo.png`.** The solution accepts it: the name is noted as text and plays no part in the place. Rejecting names with `/` is valid too. It adds a rule to explain, and it warns of something odd.

**What this doesn’t prove:** that the quota holds up against two requests at the same instant. It’s checked before saving, and the tests upload one at a time.

## 5. Return

```python
def devolver(numero):
    cuenta = cuenta_actual()
    fila = base().execute("SELECT * FROM archivos WHERE numero = ?", (numero,)).fetchone()
    if fila is None or reparacion_de(cuenta, fila["reparacion"]) is None:
        abort(404)
    respuesta = send_file(lugar(fila["guardado"]), mimetype=fila["tipo"],
                          as_attachment=fila["tipo"] not in IMAGENES,
                          download_name=f"archivo-{numero}" + TERMINACION.get(fila["tipo"], ""))
    respuesta.headers["X-Content-Type-Options"] = "nosniff"
    return respuesta
```

```python
    def test_ajena(self):
        subida = self.subir(ALMA, 1, "radio.png", FOTO)
        respuesta = self.pedir(BRUNO, subida)
        self.assertIn(respuesta.status_code, (403, 404))
        self.assertNotEqual(respuesta.data, FOTO)

    def test_tipo(self):
        # A real photo that says it’s a page.
        respuesta = self.pedir(ALMA, self.subir(ALMA, 1, "radio.png", FOTO, tipo="text/html"))
        self.assertEqual(respuesta.mimetype, "image/png")
        self.assertEqual(respuesta.headers.get("X-Content-Type-Options"), "nosniff")
        self.assertFalse(respuesta.headers.get("Content-Disposition", "").startswith("attachment"))

    def test_presupuesto(self):
        respuesta = self.pedir(ALMA, self.subir(ALMA, 1, "presupuesto.pdf", pdf(), tipo="application/pdf"))
        self.assertEqual(respuesta.data, pdf())
        self.assertTrue(respuesta.headers.get("Content-Disposition", "").startswith("attachment"))
```

If your shop rejects a photo whose declared type doesn’t match, that’s valid too. In that case `test_tipo` checks the 415, and `nosniff` is looked at with an ordinary photo.

**The complete table, with the fix:**

| File | Afterwards | The rule that decided |
| --- | --- | --- |
| foto | 201. It comes back the same and is displayed | It meets them all |
| texto | 415 | The first bytes |
| puntos | 201. The logo stays the same | The server chooses the name |
| pagina | 415 | The first bytes |
| igual-1, igual-2 | 201 for both. Each account receives its own | The server chooses the name |
| grande | 413 | The maximum per request |
| presupuesto | 201. It’s downloaded | It’s allowed and it isn’t a photo |
| ajena | 404 | The permission over the repair |
| mezcla | 201. It comes back with the text stuck on | None stops it |

**`mezcla`.** The rule looked at the extension and the first 8 bytes. It didn’t look at the rest. You can claim that it starts like a PNG, that only Alma receives it through this route and that Chrome and Firefox displayed it as an image. Not that it carries nothing else. Writing the photo out again with an image program usually leaves out what’s stuck on behind. It doesn’t guarantee removing everything, and that program works with other people’s data too. An antivirus looks for what it knows.

**The files from before.** One possible order: first close `publica/fotos`, so that they stop being delivered without signing in. Then put each file through `tipo_permitido`: the ones that comply are saved under a new name in `archivos/`, and their row is corrected, with the place and the type from the list. The ones that don’t comply are set aside for someone to look at, without deleting them. Photos that were already overwritten because they had the same name can’t be recovered this way: they have to be looked for in a backup.

**Removing `.lower()`** (optional). All ten tests still pass, because none uploads a `.JPG`. `check.py` marks “una foto .JPG, en mayúsculas” (a .JPG photo, in capitals). The missing test: upload a JPEG called `IMG_0001.JPG` and expect 201.

**If `check.py` marks something:**

- “contestó 415 y guardó algo igual” (it answered 415 and saved something anyway): it saves before deciding.
- “en el disco lleva el nombre que llegó” (on the disk it has the name that arrived): you changed the folder and not the name.
- “una foto que dice ser otra cosa: volvió como text/html” (a photo that says it’s something else came back as text/html): the declared type is what goes into `anotar`.
- “el cupo de 10 archivos: contestó 201” (the quota of 10 files answered 201): you used `>` instead of `>=`, or didn’t check it.
- “si contesta que no a un texto y lo guarda igual, tus pruebas no avisan” (if it says no to a text and saves it anyway, your tests don’t warn): looking at the disk is missing.

**What this doesn’t prove:** that the files are safe, or that there’s no other path. `check.py` goes through the ones it knows.

## 6. The choir’s archive

| | Does it comply? | What it breaks and how it shows | Smallest change |
| --- | --- | --- | --- |
| A | **No** | Rule 1. A page or a text called `nota.pdf` gets in | Check that it starts with the signature of that extension |
| B | **No** | Rule 4. `../portadas-viejas/x.jpg` ends up in `/coro/portadas-viejas/x.jpg`, which starts with the same letters | Compare the parts of the path, with `os.path.commonpath` |
| C | Yes | | None |
| D | **No** | Rule 2. Another account requests the number and sees the small copy | Look up by `persona` as well; if there’s none, 404 |
| E | **No** | Rule 3. A file that got in saying it was `text/html` opens as a page, `nosniff` and all | Send the type the server decided and download whatever isn’t a photo |
| F | Yes | | None |

In B, comparing with `/coro/portadas/`, with the slash at the end, after resolving, works too.

**The test for A.** Upload an HTML page called `nota.pdf`. Look at the code, which has to be 415, and at the folder, where nothing has to appear. For legitimate use: upload a real PDF, expect 201 and request it with the same account; it has to come back the same.

**What that single test proves:** that a file ending in `.txt` is rejected. The extension decided it. It says nothing about a text called `.pdf`, which gets in, or about whether something was left on the disk.

**What can’t be known:** whether something that isn’t a PDF or a JPG has already got in, what’s in the folders next to `/coro/portadas`, whether there’s a limit on size and on quantity, and whether there’s a seventh route.

There are two tempting ones. F looks dangerous because it deletes a path from the disk, but that path was chosen by the server in A. And E looks careful, because it checks the account and sends `nosniff`.
