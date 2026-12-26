# Una resolución de referencia

Tus funciones pueden estar escritas de otra manera. Lo que tiene que coincidir es qué entra, dónde queda y cómo vuelve.

## 1. Los programas

`foto.png` se ve. `texto.png` no se puede mostrar: el programa lo abre como imagen por el nombre, y adentro hay letras.

En `subir`, quien manda el pedido elige el número de reparación, el nombre, el tipo y el contenido. La cuenta sale de la sesión. En `devolver`, `fila["tipo"]` y `fila["guardado"]` parecen datos del taller porque vienen de la base, pero los escribió quien subió el archivo.

## 2. Las lecturas

**File Upload Protection.**

- No alcanza: «no one technique is enough to secure the service».
- Para avisar rápido a quien se equivoca de archivo sin querer.
- Que no se use sola, porque es fácil y común saltearla: «This should not be used on its own, as bypassing it is pretty common and easy».
- El taller guarda dentro de lo público, la tercera opción. Vas a usar la segunda, fuera de lo público. La primera es otro equipo.

**Validate the Resolved Path.**

- La ruta resuelta.
- Empieza con las mismas letras que `/srv/uploads` y es otra carpeta.
- Dos de estos: puede quedar un `../` si se borra una sola vez; hay sistemas donde `\` también separa carpetas; el texto puede decodificarse después de la comprobación; no hace nada con una ruta que empieza en `/`.

## 3. Sin el arreglo

| Archivo | ¿Dónde queda? | ¿Con qué tipo vuelve? | ¿Quién más lo recibe? |
| --- | --- | --- | --- |
| foto | `publica/fotos/radio.png` | `image/png` | Bruno, y cualquiera sin entrar |
| texto | `publica/fotos/notas.png` | `image/png` | Igual |
| puntos | **Reemplaza `publica/logo.png`** | `image/png` | Todas las personas que ven el logo |
| pagina | `publica/fotos/frente.png` | **`text/html`** | Bruno. Por `/archivos/` se abre como página |
| igual-1 | `publica/fotos/pantalla.png` | `image/png`, y **es la foto de Bruno** | Bruno, y cualquiera |
| igual-2 | **Reemplaza la anterior** | `image/png` | Alma, y cualquiera |
| grande | `publica/fotos/enorme.png` | `image/png` | Bruno, y cualquiera |
| presupuesto | `publica/fotos/presupuesto.pdf` | `application/pdf`, se muestra | Bruno, y cualquiera |
| ajena | `publica/fotos/otra.png`, en la reparación 2 | `image/png` | Bruno, y cualquiera |
| mezcla | `publica/fotos/tapa.png` | `image/png` | Bruno, y cualquiera |

**Las rutas.** Se contradicen en `../fotos-viejas/radio.png`: mismas letras sí, adentro no. El último renglón muestra que `....//logo.png`, después de borrar `../` una vez, cae en `publica/logo.png`.

**En el navegador.** El logo cambió. `texto` da una imagen rota. `pagina` se abre como página, y el título pasa a «cambiado»: para el navegador, es una página del taller.

**Lo que esto no demuestra:** qué hace cualquier navegador. Se miró en Chrome y en Firefox, en Linux.

## 4. Recibir y guardar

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

Y en `create_app`:

```python
    app.config.update(SECRET_KEY=secrets.token_hex(32), CARPETA="trabajo/taller", SESSION_COOKIE_SAMESITE="Lax",
                      MAX_CONTENT_LENGTH=MAXIMO_POR_PEDIDO, TRUSTED_HOSTS=["localhost", "127.0.0.1"])
```

En el cupo, se corta con 10 ya subidos: `>=`. Con `>` entraría el once.

**Las cinco pruebas.** Una forma de escribirlas:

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
        # El cupo es de cada cuenta: Bruno todavía puede.
        self.assertEqual(self.subir(BRUNO, 2, "radio.png", FOTO).status_code, 201)
```

**`../logo.png`.** La solución lo acepta: el nombre queda anotado como texto y no participa del lugar. Rechazar los nombres con `/` también vale. Suma una regla que explicar, y avisa de algo raro.

**Lo que esto no demuestra:** que el cupo aguante dos pedidos en el mismo instante. Se mira antes de guardar, y las pruebas suben de a uno.

## 5. Devolver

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
        # Una foto de verdad que dice ser una página.
        respuesta = self.pedir(ALMA, self.subir(ALMA, 1, "radio.png", FOTO, tipo="text/html"))
        self.assertEqual(respuesta.mimetype, "image/png")
        self.assertEqual(respuesta.headers.get("X-Content-Type-Options"), "nosniff")
        self.assertFalse(respuesta.headers.get("Content-Disposition", "").startswith("attachment"))

    def test_presupuesto(self):
        respuesta = self.pedir(ALMA, self.subir(ALMA, 1, "presupuesto.pdf", pdf(), tipo="application/pdf"))
        self.assertEqual(respuesta.data, pdf())
        self.assertTrue(respuesta.headers.get("Content-Disposition", "").startswith("attachment"))
```

Si tu taller rechaza una foto cuyo tipo declarado no coincide, también vale. En ese caso `test_tipo` comprueba el 415, y `nosniff` se mira con una foto común.

**La tabla completa, con el arreglo:**

| Archivo | Después | La regla que decidió |
| --- | --- | --- |
| foto | 201. Vuelve igual y se muestra | Cumple todas |
| texto | 415 | Los primeros bytes |
| puntos | 201. El logo queda igual | El servidor elige el nombre |
| pagina | 415 | Los primeros bytes |
| igual-1, igual-2 | 201 las dos. Cada cuenta recibe la suya | El servidor elige el nombre |
| grande | 413 | El máximo por pedido |
| presupuesto | 201. Se descarga | Está permitido y no es una foto |
| ajena | 404 | El permiso sobre la reparación |
| mezcla | 201. Vuelve con el texto pegado | Ninguna lo frena |

**`mezcla`.** La regla miró la extensión y los primeros 8 bytes. No miró el resto. Se puede afirmar que empieza como un PNG, que solo la recibe Alma por esta ruta y que Chrome y Firefox la mostraron como imagen. No, que no traiga nada más. Volver a escribir la foto con un programa de imágenes suele dejar afuera lo pegado detrás. No garantiza que saque todo, y ese programa también trabaja con datos ajenos. Un antivirus busca lo que conoce.

**Los archivos de antes.** Un orden posible: primero cerrar `publica/fotos`, para que dejen de entregarse sin entrar. Después pasar cada archivo por `tipo_permitido`: los que cumplen se guardan con nombre nuevo en `archivos/`, y se corrige su fila, con el lugar y el tipo de la lista. Los que no cumplen se apartan para que alguien los mire, sin borrarlos. Las fotos que ya se taparon por tener el mismo nombre no se recuperan así: hay que buscarlas en una copia de respaldo.

**Sacar `.lower()`** (optativo). Las diez pruebas siguen pasando, porque ninguna sube un `.JPG`. `check.py` marca «una foto .JPG, en mayúsculas». La prueba que falta: subir un JPEG llamado `IMG_0001.JPG` y esperar 201.

**Si `check.py` te marca algo:**

- «contestó 415 y guardó algo igual»: se guarda antes de decidir.
- «en el disco lleva el nombre que llegó»: cambiaste la carpeta y no el nombre.
- «una foto que dice ser otra cosa: volvió como text/html»: en `anotar` va el tipo declarado.
- «el cupo de 10 archivos: contestó 201»: usaste `>` en lugar de `>=`, o no lo miraste.
- «si contesta que no a un texto y lo guarda igual, tus pruebas no avisan»: falta mirar el disco.

**Lo que esto no demuestra:** que los archivos sean sanos ni que no haya otro camino. `check.py` recorre los que conoce.

## 6. El archivo del coro

| | ¿Cumple? | Qué rompe y cómo se nota | Cambio más chico |
| --- | --- | --- | --- |
| A | **No** | La 1. Una página o un texto llamado `nota.pdf` entra | Comprobar que empiece con la firma de esa extensión |
| B | **No** | La 4. `../portadas-viejas/x.jpg` queda en `/coro/portadas-viejas/x.jpg`, que empieza con las mismas letras | Comparar las partes de la ruta, con `os.path.commonpath` |
| C | Sí | | Ninguno |
| D | **No** | La 2. Otra cuenta pide el número y ve la copia chica | Buscar también por `persona`; si no hay, 404 |
| E | **No** | La 3. Un archivo que entró diciendo ser `text/html` se abre como página, con `nosniff` y todo | Mandar el tipo que decidió el servidor y descargar lo que no sea una foto |
| F | Sí | | Ninguno |

En B también sirve comparar con `/coro/portadas/`, con la barra al final, después de resolver.

**La prueba de A.** Subir una página HTML llamada `nota.pdf`. Mirar el código, que tiene que ser 415, y la carpeta, donde no tiene que aparecer nada. Para el uso legítimo: subir un PDF verdadero, esperar 201 y pedirlo con la misma cuenta; tiene que volver igual.

**Lo que demuestra esa única prueba:** que un archivo terminado en `.txt` se rechaza. Lo decidió la extensión. No dice nada de un texto llamado `.pdf`, que entra, ni de si algo quedó en el disco.

**Lo que no se puede saber:** si ya entró algo que no es PDF ni JPG, qué hay en las carpetas vecinas de `/coro/portadas`, si hay límite de tamaño y de cantidad, y si hay una séptima ruta.

Las más tentadoras son dos. F parece peligrosa porque borra del disco una ruta, pero esa ruta la eligió el servidor en A. Y E parece cuidada, porque mira la cuenta y manda `nosniff`.
