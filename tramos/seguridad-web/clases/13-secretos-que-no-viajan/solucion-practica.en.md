---
original: 5ffc421c4726
---
# Solution: four leaked keys

The outputs on this page are real: they come from the log of this lab’s automated test, on December 26, 2026, on Ubuntu 24.04 with Python 3.12.3, Git 2.56.1 and Flask 3.1.3. That test runs the programs again and compares. It has not been tried on Windows or Mac, and the workshop’s pages were not opened in a browser.

The keys and the commit numbers change in each copy. Here each key appears as `tlr_…`, the other random texts end in `…` and each commit number was replaced with `#######`.

Your programs do not have to be the same as these. What matters is which keys stopped working, what comes out in the responses and in the log, and with what configuration the application starts.

## 1. Find all four

In today’s files:

```text
apoyo.py:15:CLAVE = re.compile("tlr_[A-Za-z0-9]{32}")  # la forma de una clave del servicio
apoyo.py:16:EJEMPLO = "tlr_CAMBIAR_ESTA_CLAVE"
claves.ejemplo.env:2:AVISOS=tlr_CAMBIAR_ESTA_CLAVE
claves.ejemplo.env:3:TURNOS=tlr_CAMBIAR_ESTA_CLAVE
claves.ejemplo.env:4:REPUESTOS=tlr_CAMBIAR_ESTA_CLAVE
taller/servicios.py:12:AVISOS = "tlr_…"
taller/static/turnos.js:2:const CLAVE = "tlr_…";
```

The last two are keys. `apoyo.py` has the shape of a key and the example text; `claves.ejemplo.env`, the same filler three times.

In the history:

```text
####### Leer la clave de repuestos de claves.env
A	claves.ejemplo.env
####### Mostrar los horarios libres
A	taller/static/turnos.js
####### Sacar la clave del repositorio
D	respaldo.env
####### Avisar a los clientes
A	taller/servicios.py
####### Sumar la copia de todas las noches
A	respaldo.env
####### Empezar el taller
A	apoyo.py
```

`respaldo.env` was added in one commit and deleted in another, with the message «Sacar la clave del repositorio» (“Take the key out of the repository”). `git show` with that commit’s number shows the line that was removed, with the whole key. The other commits add what you had already seen in today’s files.

In what Git ignores, two more files:

```text
claves.env:1:REPUESTOS=tlr_…
registro/taller.log:1:2027-03-08 10:12:40 pedido al servicio: repuestos tipo=pantalla clave=tlr_…
registro/taller.log:2:2027-03-09 15:31:07 pedido al servicio: repuestos tipo=bateria clave=tlr_…
```

The `repuestos` key is in two places. In `claves.env` it is fine: that is the configuration file, Git ignores it and your account reads it. It should not have been in `registro/taller.log`.

`tlr_CAMBIAR_ESTA_CLAVE` is not a key: the service answers that it never issued it. It does not have the shape of one either, because it has underscores and is shorter.

**It demonstrates** that in those places there are four keys the service accepts. **It does not demonstrate** that there are no others without that prefix, or on another machine.

## 2. Who could have seen them

```text
avisos       vale      permite mandar mensajes a los clientes
respaldo     vale      permite bajar la copia completa de la base
turnos       vale      permite ver los horarios libres
repuestos    vale      permite consultar precios y encargar
```

| Key | Where it was | Who could have seen it | What whoever has it can do |
| --- | --- | --- | --- |
| `avisos` | `taller/servicios.py`, in today’s code | The four people and whoever has a copy or may have been able to read one | Send messages to customers in the workshop’s name |
| `respaldo` | `respaldo.env`, deleted in an earlier commit | The same people: the history goes with every copy | Download the full copy of the database |
| `turnos` | `taller/static/turnos.js` | The same people, and anyone who can open that file on the site | See the free times |
| `repuestos` | `registro/taller.log` | Whoever can read the log or the places it is copied to | Check prices and order parts |

1. For `turnos` and `repuestos`. The `turnos` file is sent to the browser, and `/static/` also answers people who have not signed in. The `repuestos` key never got into Git: whoever can read the log could have seen it, with or without access to the repository.
2. `respaldo`. It is the only one that is not in today’s files and the one that allows most: it opens every customer’s data. The one most people could have seen, `turnos`, is the one that allows least. Where it was and what it allows are two different questions, and you need both.
3. `registro.info("pedido al servicio: repuestos tipo=%s clave=%s", tipo, clave)`. It had read it from `claves.env`: it was stored properly and leaked by another route.

## 3. A small detector

There is a secret in lines 1, 3, 5, 7 and 10. Line 10 is easy to miss: what follows `Basic` is a username and a password written in base64, which can be read without any key. Lines 4 and 8 are long random texts and are not secrets: a file’s hash and a commit’s number.

The first rule:

```python
DEL_SERVICIO = re.compile("tlr_[A-Za-z0-9]{32}")


def sospechosa(renglon):
    """¿Puede haber un secreto en este renglón?"""
    return bool(DEL_SERVICIO.search(renglon))
```

The last line of `medir.py` with the lines you had seen:

```text
De más: 0. Se escapan: 4. Secretos: 5 de 10 renglones.
```

With the second rule:

```python
DEL_SERVICIO = re.compile("tlr_[A-Za-z0-9]{32}")
ASIGNADA = re.compile(r"""(clave|llave|token|contraseña)\w*["']?\s*[=:]\s*["']?[^\s"'(]{8,}""", re.IGNORECASE)


def sospechosa(renglon):
    """La forma de una clave del servicio, o algo de 8 caracteres o más al lado de una palabra."""
    return bool(DEL_SERVICIO.search(renglon) or ASIGNADA.search(renglon))
```

```text
 1 bien      CLAVE = "tlr_…"
 2 bien      AVISOS=tlr_CAMBIAR_ESTA_CLAVE
 3 bien      clave_panel = "Zumbido-Lunes-44"
 4 bien      huella = "…"
 5 se escapa clave = "tlr_" + "…"
 6 de más    clave = request.form.get("clave", "")
 7 bien      PAGOS_LLAVE=pg-…
 8 bien      commit …
 9 bien      <input name="clave" type="password" autocomplete="current-password">
10 se escapa Authorization: Basic dGFsbGVyOk1hdGUtQW1hcmdvLTcx
De más: 1. Se escapan: 2. Secretos: 5 de 10 renglones.
```

It brings the misses down from four to two and adds one false alarm: line 6 reads a value from the form. It is worth it if someone looks at it and dismisses it. With the new lines:

```text
 1 bien        "avisos": "tlr_…",
 2 se escapa # la contraseña del router es girasol 1987
 3 se escapa https://deposito:Tornillo-88@repuestos.invalid/lista
 4 de más    clave = leer_clave("avisos")
 5 bien      sha256 = "…"
 6 bien      self.assertNotRegex(texto, "tlr_[A-Za-z0-9]{32}")
 7 bien      token = "…"
 8 bien      mensaje = "La clave no coincide. Probá de nuevo."
De más: 1. Se escapan: 2. Secretos: 4 de 8 renglones.
```

It misses the password inside a sentence and the one inside an address. Your rule may give other numbers. If it got everything right on the lines you had seen and not on the new ones, you had fitted it to those ten lines.

In the repository:

```text
apoyo.py:15
apoyo.py:27
taller/__init__.py:13
taller/ingreso.py:75
taller/servicios.py:12
taller/servicios.py:27
taller/static/turnos.js:2
Renglones sospechosos: 7.
```

It flags `avisos` and `turnos`, plus five false alarms on lines that name or read a key without carrying it. `respaldo`, which is in the history, and `repuestos`, which is in an ignored file, do not appear: the detector looks only at the files Git tracks today.

## 4. Make them stop working

1. That it accepts it. Deleting it from a file tells the service nothing.
2. Before and after revoking `respaldo`, with the same key:

   ```text
   Aceptada: es «respaldo».
   Rechazada, está revocada: es «respaldo».
   ```

3. You get the `respaldo` one from the history, with `git show`.
4. With `avisos` and `repuestos` revoked, those two requests fail until there are new keys. The free times were not working anyway: in this copy the service is simulated, and the address `turnos.js` calls does not exist.
5. `respaldo`: no program in this repository uses it. If the nightly copy runs somewhere else, it would need one, and that cannot be known from here. The other three are replaced. Afterwards it looks like this:

   ```text
   avisos       revocada  permite mandar mensajes a los clientes
   respaldo     revocada  permite bajar la copia completa de la base
   turnos       revocada  permite ver los horarios libres
   repuestos    revocada  permite consultar precios y encargar
   avisos-2     vale      permite mandar mensajes a los clientes
   turnos-2     vale      permite ver los horarios libres
   repuestos-2  vale      permite consultar precios y encargar
   ```

6. Because it carries no key: it has the names and a filler the service never issued. It is there to show what has to be filled in.

While `avisos` was revoked and the application did not have the new one, messages were not going out. That is the cost of cutting it off first.

## 5. Stop them leaking in the same place

The complete round of requests and the six tests go inside the `Secretos` class. `respuestas` replaces the one that was there:

```python
    def respuestas(self):
        """El nombre y la respuesta de cada pedido del recorrido."""
        yield "ingresar", self.taller.app.test_client().get("/ingresar")
        yield "la lista", self.ana.get("/")
        yield "una reparación", self.ana.get("/reparaciones/1")
        yield "cargar una reparación", self.ana.get("/reparaciones/nueva")
        yield "turnos.js", self.ana.get("/static/turnos.js", buffered=True)
        yield "los horarios", self.ana.get("/turnos")
        yield "un repuesto", self.tomas.get("/repuestos/pantalla")
        yield "una dirección que no existe", self.ana.get("/no-existe")
        self.taller.servicio.revocar("repuestos")
        yield "una clave rechazada", self.tomas.get("/repuestos/pantalla")

    def test_ninguna_respuesta_trae_una_clave(self):
        for nombre, respuesta in self.respuestas():
            with self.subTest(nombre):
                self.assertEqual(len(CLAVE.findall(f"{respuesta.headers}{respuesta.text}")), 0)

    def test_el_registro_no_trae_la_clave(self):
        with self.assertLogs("taller", level="INFO") as hoja:
            self.tomas.get("/repuestos/pantalla")
        anotado = "\n".join(hoja.output)
        self.assertIn("pantalla", anotado)
        self.assertEqual(len(CLAVE.findall(anotado)), 0)

    def test_sin_una_clave_no_arranca(self):
        for nombre in self.taller.claves:
            with self.subTest(nombre):
                with self.assertRaises(RuntimeError):
                    self.taller.arrancar({**self.taller.claves, nombre: ""})

    def test_con_la_clave_del_ejemplo_no_arranca(self):
        for nombre in self.taller.claves:
            with self.subTest(nombre):
                with self.assertRaises(RuntimeError):
                    self.taller.arrancar({**self.taller.claves, nombre: EJEMPLO})

    def test_avisar_usa_la_clave_de_claves_env(self):
        self.assertEqual(self.tomas.post("/reparaciones/1/avisar").status_code, 303)

    def test_los_horarios_pasan_por_el_taller(self):
        respuesta = self.ana.get("/turnos")
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.json, ["9:00", "11:30", "16:00"])
```

`subTest` carries on with the other cases even if one fails, and says which one it was. `{**claves, nombre: ""}` is a copy of the dictionary with a single value changed.

The lines that matter in `antes.txt`, extracted with `grep -E "^(FAIL|ERROR|AssertionError|Ran|OK)"`:

```text
FAIL: test_avisar_usa_la_clave_de_claves_env (test_secretos.Secretos.test_avisar_usa_la_clave_de_claves_env)
AssertionError: 502 != 303
FAIL: test_con_la_clave_del_ejemplo_no_arranca (test_secretos.Secretos.test_con_la_clave_del_ejemplo_no_arranca) [AVISOS]
AssertionError: RuntimeError not raised
FAIL: test_con_la_clave_del_ejemplo_no_arranca (test_secretos.Secretos.test_con_la_clave_del_ejemplo_no_arranca) [TURNOS]
AssertionError: RuntimeError not raised
FAIL: test_con_la_clave_del_ejemplo_no_arranca (test_secretos.Secretos.test_con_la_clave_del_ejemplo_no_arranca) [REPUESTOS]
AssertionError: RuntimeError not raised
FAIL: test_el_registro_no_trae_la_clave (test_secretos.Secretos.test_el_registro_no_trae_la_clave)
AssertionError: 1 != 0
FAIL: test_los_horarios_pasan_por_el_taller (test_secretos.Secretos.test_los_horarios_pasan_por_el_taller)
AssertionError: 404 != 200
FAIL: test_ninguna_respuesta_trae_una_clave (test_secretos.Secretos.test_ninguna_respuesta_trae_una_clave) [turnos.js]
AssertionError: 1 != 0
FAIL: test_sin_una_clave_no_arranca (test_secretos.Secretos.test_sin_una_clave_no_arranca) [AVISOS]
AssertionError: RuntimeError not raised
FAIL: test_sin_una_clave_no_arranca (test_secretos.Secretos.test_sin_una_clave_no_arranca) [TURNOS]
AssertionError: RuntimeError not raised
FAIL: test_sin_una_clave_no_arranca (test_secretos.Secretos.test_sin_una_clave_no_arranca) [REPUESTOS]
AssertionError: RuntimeError not raised
Ran 9 tests
FAILED (failures=10)
```

All six tests fail; the two about starting count one failure per key. In the round of requests, the only place is `turnos.js`: the key there is not one of the temporary workshop’s, and the test finds it anyway because it looks for the shape. The key written in `servicios.py` does not come out in any response: that one is found by the messages test, because the test service does not know it and answers with a rejection.

In `taller/claves.py`, after `NOMBRES`:

```python
EJEMPLO = "tlr_CAMBIAR_ESTA_CLAVE"


def comprobar(claves):
    """Corta el arranque si falta una clave o si quedó la del ejemplo. No muestra ningún valor."""
    malas = [nombre for nombre in NOMBRES if claves.get(nombre, "") in ("", EJEMPLO)]
    if malas:
        raise RuntimeError(f"Revisá claves.env: falta la clave, o es la del ejemplo, en {', '.join(malas)}.")
    return claves
```

In `taller/__init__.py` one line changes:

```python
    app.extensions["claves"] = claves.comprobar(claves.leer(app.config["CLAVES"]))
```

In `taller/servicios.py` the `AVISOS` line goes, and the functions end up like this:

```python
def clave(nombre):
    return current_app.extensions["claves"][nombre]


@rutas.post("/reparaciones/<int:numero>/avisar")
def avisar(numero):
    reparacion = buscar(pedir_rol("tecnico"), numero)
    current_app.config["SERVICIO"].pedir(
        clave("AVISOS"), "avisos", f"Reparación {numero}: {reparacion['estado']}")
    return redirect(url_for("reparaciones.ver", numero=numero), 303)


@rutas.get("/turnos")
def turnos():
    pedir_rol("cliente")
    return jsonify(current_app.config["SERVICIO"].pedir(clave("TURNOS"), "turnos"))


@rutas.get("/repuestos/<tipo>")
def repuesto(tipo):
    pedir_rol("tecnico")
    if tipo not in COSTOS:
        abort(404)
    registro.info("pedido al servicio: repuestos tipo=%s", tipo)
    precio = current_app.config["SERVICIO"].pedir(clave("REPUESTOS"), "repuestos", tipo)
    return render_template("repuesto.html", tipo=tipo, precio=precio)
```

`turnos.js` loses the `CLAVE` line and the request ends up like this:

```js
    const respuesta = await fetch("/turnos");
```

`pedir_rol("cliente")` is needed: without it, the key would be hidden and anyone could still use it through the workshop. Letting the other roles in as well is another valid answer.

The output in `despues.txt`, minus the time, which changes:

```text
.........
----------------------------------------------------------------------
Ran 9 tests

OK
```

These are your six and the three that were already there.

## 6. Clean up and check

After the commit, `git log` with `-G` still finds commits in `repo`, including yours, which removed two keys:

```text
####### Leer las claves de claves.env y no mostrarlas
####### Mostrar los horarios libres
####### Sacar la clave del repositorio
####### Avisar a los clientes
####### Sumar la copia de todas las noches
```

The `repuestos` key is in none of them: it never got into Git.

`python3 reescribir.py` says:

```text
Claves reemplazadas en la historia: 3.
Commits: 7. Conservan su número: 1.
```

In `limpio`, the command shows nothing. In `copia`, it does:

```text
####### Mostrar los horarios libres
####### Sacar la clave del repositorio
####### Avisar a los clientes
####### Sumar la copia de todas las noches
```

The only one that keeps its number is the first, from before the first key. A commit’s number comes from its content and from the previous commit, so that one and all those after it change.

**Why it was not enough.** Deleting the file leaves the earlier version in `repo` and in `copia`. Rewriting builds a clean history and does not touch `copia`: the three keys are still there. Besides, Tomás’s history no longer matches the new one, and if he joins the two he uploads again what had been taken out. Only part 4 works for every copy, including those nobody knows exist.

With the keys revoked, rewriting this history is optional. It has a cost for the others and adds no protection for those four keys.

| Key | Where it was | Who could have seen it | Revocation | Test |
| --- | --- | --- | --- | --- |
| `avisos` | Today’s code | Whoever reads the repository or a copy | Revoked, and rejected when tried. Replaced | `test_avisar_usa_la_clave_de_claves_env` |
| `respaldo` | Deleted file, in the history | The same people | Revoked, and rejected when tried. Not replaced | No test of the application looks at it: the evidence is the service’s rejection |
| `turnos` | The page’s JavaScript | The same people, and anyone who opens the file on the site | Revoked, and rejected when tried. Replaced | `test_ninguna_respuesta_trae_una_clave` and `test_los_horarios_pasan_por_el_taller` |
| `repuestos` | Log | Whoever reads the log or its copies | Revoked, and rejected when tried. Replaced | `test_el_registro_no_trae_la_clave` |

The two tests about starting look after the three that remain in use. The checker ends with:

```text
Todo bien.
```

**It demonstrates** that the four no longer work and that those routes are closed. **It does not demonstrate** that nobody used them before, or that there is no other secret with another shape.

## 7. No help: the puppet theatre

| | Who could have seen it | Can it be revoked? | What to do |
| --- | --- | --- | --- |
| A | Anyone who opens the page | Yes, and there is no need | Leave it: according to the documentation, that is what it was made for. Check that it allows nothing else |
| B | The four people and whoever may have been able to read a copy | Yes | **Revoke it first**, request something with it and see the rejection. Issue another only if something uses it |
| C | The program’s account and whoever administers the server | Yes, and there is no need | Leave it: it is where it should be |
| D | The same people as B | No: an address cannot be changed | Here rewriting is justified. Each person still has to delete their copy and download the repository again |
| E | Anyone who has seen the photo | Yes: it is a password | Change the wifi password. Taking the photo down helps and is not enough |

**What first.** B: it can be used today, and it allows payments to be refunded. You check it by requesting something from the service with that key: it has to reject it. E comes straight after: the photo is published.

**The verdict.** It may be true that B and D are no longer in the shared repository. It does not follow that there is nothing to do. B’s key **is still valid**, and the copies the other people had already downloaded have it. They also have D’s spreadsheet. The repository being private narrows down who could have seen B and D, and changes nothing for E, which is published. And changing the key in A is the only thing that was not needed: being in plain sight is its job.

**The fact that cannot be true.** That the detector gave zero. A was in `static/pago.js`, a file from today, and has one of the shapes the detector looks for: it had to flag it. Either it was not run on that repository, or the rule does not work. There is no knowing which. And even if it had worked, it does not look at the history, a photo or an address.

**Rewriting.** It is justified for D. For it to be of use, it has to be coordinated with the four people, and if the repository is hosted on a site, you have to find out what that site keeps of the old commits.

**What cannot be known:** whether anyone used B in these three months, which you check in the payment service’s log; who saw the photo; whether anyone made other copies, and whether there are more secrets with shapes nobody looked for.
