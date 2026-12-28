---
original: c4b72627eeb7
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.<!-- con-niveles  In the essential version, parts 1 and 2 count.-->

The code is the same as in the Spanish version. The table with what each name means is in the assignment.

## 1. The key

**a. Who could have seen them**

| Key | Who could have seen it | Today |
| --- | --- | --- |
| `mto_h7Rk…jQk3` | The four people with the repository and anyone with a copy. Everyone who has opened their stone’s page since October: the key travels in the script. Whoever reads the log and the twelve people with the shared folder | Works |
| `mto_Zt4c…pV8w` | The four people and anyone with a copy of the repository: it is still in the history, in `3b7e418` | Works |
| `mto_q9Bd…Zn1x` | Not known: the case says only that it was in a note | Does not work |

`mto_CAMBIAR_ESTA_CLAVE` is not a secret: it is the filler text in the example.

**b. In what order**

1. **Revoke the two that work,** and check it: ask for something with each one and see it rejected, as already happens with the third. Revoking `…pV8w` cuts nothing off, because nobody uses it. Revoking `…jQk3` leaves the club without analyses or results until there is another. The case says it can wait a few days.
2. **Replace:** ask for a new key and hand it over through the configuration, in a file Git does not track. It goes in together with the corrected application, which does not start without a key. With the earlier one, the new key would leak through the page and the log.
3. **Delete** the key from the code, the log and the copies in the shared folder. The note too.
4. **Look** at the laboratory to see what was asked for with the two of them and when. If there is nothing odd, that speaks about what was recorded.

There is nothing to revoke with the third: its rejection has already been checked.

**Deleting it from the files is not enough,** because whoever copied it still has it. **Rewriting the history is not enough either:** it does not touch the copies, and once the key is revoked it is not usually needed.

Issuing the new key before revoking `…jQk3` is not the best choice here: in the meantime the old one works for anyone who has it, and the club can wait.

**c. The application**

```python
def leer_clave(entorno):
    clave = entorno.get("CLAVE_LABORATORIO", "")
    if not clave or clave == DE_EJEMPLO:
        raise SystemExit("Falta CLAVE_LABORATORIO, o sigue la del ejemplo")  # sin mostrar el valor
    return clave
```

`DE_EJEMPLO` is `"mto_CAMBIAR_ESTA_CLAVE"`, and `Club` keeps `self.clave = leer_clave(entorno)`. Parts 3 to 5 also need `import json`, `import re`, `import secrets` and `from datetime import datetime, timezone`. In the page, the request becomes `fetch("/resultado?piedra={piedra}")`, `piedra` stops passing `clave` to it, and the new route is added to `self.rutas`:

```python
    def resultado(self, quien, datos):
        """Lo que dijo el laboratorio. Lo pide este servidor: la clave no sale de acá."""
        if not self.es_suya(quien, datos["piedra"]):
            return 404, "No existe", {}
        return 200, self.laboratorio.resultado(self.clave, datos["piedra"]), {"Content-Type": "text/plain"}
```

The key was getting out in three more places: the log line in `analisis`, and the answer and the log line in `pedir` when the laboratory fails. That exception’s message brings the whole address, with the key in it.<!-- con-niveles  In the essential version it is enough to take `{self.clave}` out of the first and `{error}` out of the other two.--> Part 5 changes them completely.

**These are valid too:** any exception on starting, if it names `CLAVE_LABORATORIO`, and a `/resultado` written in a different way.

**These are not valid:**

| Fix | Why not |
| --- | --- |
| Changing the variable’s name in the JavaScript, or minifying the script | The browser still receives the key |
| Hiding only today’s key in the log | The next one will be different: take the value out, or search for its shape |
| A default value “so that it works” | It is a key written in the code |
| `/resultado` without looking at whose stone it is | Any account reads other people’s results |

**d. The tests**

These go inside the class `Pruebas`. **Copy them into another file, `pruebas-solucion.py`, with the same beginning and the same end as `pruebas.py`, and run them against your program as well.** The ones that follow in parts 3 to 5 go in the same file.

```python
    def test_sin_clave_no_arranca(self):
        for entorno in ({}, {"CLAVE_LABORATORIO": ""}, {"CLAVE_LABORATORIO": "mto_CAMBIAR_ESTA_CLAVE"}):
            with self.subTest(entorno=entorno):
                with self.assertRaises((Exception, SystemExit)) as corte:
                    self.arrancar(entorno)
                self.assertIn("CLAVE_LABORATORIO", str(corte.exception))
                self.assertNotIn("mto_", str(corte.exception))

    def test_la_clave_no_sale(self):
        for anda in (True, False):  # también cuando el laboratorio falla
            self.laboratorio.anda = anda
            for metodo, camino in [*self.club.rutas, ("GET", "/resultado"), ("GET", "/nada")]:
                with self.subTest(camino=camino, anda=anda):
                    respuesta = self.pedir("ana", metodo, camino, piedra="1", nombre="a.png", contenido=PNG,
                                           direccion="https://rocas.example/1")
                    self.assertNotRegex(str(respuesta), "mto_[A-Za-z0-9]{32}")
        self.assertNotRegex(str(self.club.registro), "mto_[A-Za-z0-9]{32}")

    def test_el_resultado_lo_pide_el_servidor(self):
        pagina = self.pedir("ana", "GET", "/piedra", piedra="1")[1]
        self.assertIn("/resultado?piedra=1", pagina)
        self.assertNotIn("laboratorio.example", pagina)
        self.assertEqual(self.pedir("ana", "GET", "/resultado", piedra="1")[:2], (200, "Piedra 1: hierro y níquel"))
        self.assertEqual(self.pedir("beto", "GET", "/resultado", piedra="1")[0], 404)
```

With the program you received, all three fail. With the corrected one they pass. Each of these faults, put in one at a time, has to make one of yours fail:

| Fault | The one that notices it here |
| --- | --- |
| A default key in the code | `test_sin_clave_no_arranca` |
| The one in the example is accepted | `test_sin_clave_no_arranca` |
| The key travels in the page | `test_la_clave_no_sale` |
| The key stays in the log of a request that went well | `test_la_clave_no_sale` |
| The key appears when the laboratory fails | `test_la_clave_no_sale`, with the laboratory switched off |
| `/resultado` answers any account | `test_el_resultado_lo_pide_el_servidor` |

**Objective 1 is “achieved”** if you named all the places for the first key and the one for the second; if revoking the two that work, with its check, comes before issuing the new one and before deleting; if you said that deleting or rewriting the history is not enough; if these three tests pass with your program and if yours notice the six faults.

## 2. The packages

**a. The advisories**

| Advisory | Is it the installed version? | Does the program reach it? | With what data? | What is done |
| --- | --- | --- | --- | --- |
| B, `imagen-chica` | Yes: 2.9.1 comes before 2.10.0. Part by part, 9 is less than 10 | Yes, with `abrir` | The photo any account uploads | **First** |
| A, `numeros-rapidos` | Yes: 3.1.4 comes before 3.2.0 | No: nobody calls `leer_tabla` | — | It is written down, and updated when there is a reviewed file |
| C, `etiquetas-web` | No: 0.8.2 comes after 0.8.0 | No need to go on | — | It does not affect the club. Write down which version you compared |

Severity alone gave the order the other way round: the critical one is in a part nobody uses.

**What would make you look at A again:** the program, or a package, starting to call `leer_tabla`. Also a change in the version of something that uses it.

**b. The file**

```text
imagen-chica==2.10.0 --hash=sha256:51a3b6e037c53512455820643fbaa0ceda6c6aafdb56ac0b88c74ff5f6dec55c
numeros-rapidos==3.1.4 --hash=sha256:a61a5ec17c3aefd4755fb63834958a16907a9c343d5baa5bf04e3d891553c9d6
mapa-facil==1.4.0 --hash=sha256:ee8b970985dc30a71ec74d547982f61496e9c9aaccb2f6af83bcf77d206cd692
etiquetas-web==0.8.2 --hash=sha256:90664b46a7ef56f1d5b0e2b9f5d22422637860f33a509cd016991fd464e95886
```

There are four lines, and the order does not matter. The number and the hash of `imagen-chica` change together. `numeros-rapidos` has to be there even though the program does not name it: it is installed and it runs all the same, and with hashes it is all or none. Moving it up to 3.2.0 is not possible yet: nobody has a trusted hash.

**c. The suggestion**

No. pip calculated that hash from the file it found on the mirror, which is what needs checking. It is not the one on Olga’s sheet. Copying it approves whatever is there.

With the file above, if the mirror has not changed, pip stops: it expects (`Expected`) the hash on the sheet and gets (`Got`) the one in the message. It installs nothing. So **the hash is not touched and nothing is installed** until you know why they are different: download it again, see whether it is the same file name, compare it with the one on the project’s page and tell those who can write to the mirror. The difference does not say who changed it or whether it was on purpose.

**d. The environment**

It is not enough. `mapa-facil` 1.4.0 is already installed: pip answers `Requirement already satisfied` and does not compare any hash. The installation goes in a new environment.

To know that the update worked: a test that gives the program a photo like the one in the advisory. It has to fail with 2.9.1 and pass with 2.10.0. After that, all the others are run.

**e. `fecha-corta`**

Whether it exists, whether it is the one you were looking for, who maintains it and whether it is needed. Here the last one decides: it is not needed, Python already writes dates with `datetime`. It is not installed “just to see”.

**Objective 2 is “achieved”** if you deal with B first, because of the version and because it is reached with other people’s data; if you leave A written down, with what would make you look at it again, and say that C does not affect the club; if your file has those four lines, with the hashes from the sheet; if you reject pip’s line because it comes from the mirror; if you say that pip will stop and that the new hash is not copied; if you ask for a new environment and a test that fails before and passes after; and if the four questions are there and you do not install `fecha-corta`.

## 3. The photos<!-- con-niveles  (for going deeper)-->

```python
FOTOS = {".png": (b"\x89PNG\r\n\x1a\n", "image/png"), ".jpg": (b"\xff\xd8\xff", "image/jpeg")}


# adentro de Club
    def subir(self, quien, datos):
        """Guarda una foto. Llega el nombre que tenía en el teléfono, y el contenido en bytes."""
        contenido, extension = datos["contenido"], Path(datos["nombre"]).suffix.lower()
        if len(contenido) > 2_000_000:
            return 413, "La foto pesa más de 2 MB", {}
        if extension not in FOTOS or not contenido.startswith(FOTOS[extension][0]):
            return 400, "Solo fotos PNG o JPG", {}
        nombre = secrets.token_hex(16) + extension  # lo elige el servidor
        (self.carpeta / nombre).write_bytes(contenido)
        self.anotar(quien, "subir foto", f"foto:{nombre}", "hecho")
        return 200, nombre, {}

    def ver(self, quien, datos):
        if not re.fullmatch(r"[0-9a-f]{32}\.(png|jpg)", datos["nombre"]):
            return 404, "No existe", {}
        ruta = self.carpeta / datos["nombre"]
        if not ruta.exists():
            return 404, "No existe", {}
        return 200, ruta.read_bytes(), {"Content-Type": FOTOS[ruta.suffix][1], "X-Content-Type-Options": "nosniff"}
```

The name that arrives is used for one thing only: reading the extension. In `ver`, only the shape of the names the server gives is accepted. It is also valid to keep the names in a table and search for them there, or to build the whole path and check with `commonpath` that it stayed inside.

It is not valid to delete `../` from the name, or to keep the last part and save with it: two people upload `piedra.png` and the second one overwrites the first one’s photo.

```python
    def todo(self):
        return {str(ruta.relative_to(self.afuera)) for ruta in self.afuera.rglob("*")}

    def test_el_nombre_lo_elige_el_servidor(self):
        (self.afuera / "claves.env").write_text("nada para ver")
        codigo, nombre, cabeceras = self.pedir("ana", "POST", "/foto", nombre="../../mia.png", contenido=PNG)
        self.assertEqual(self.todo() - {"fotos", "claves.env"}, {f"fotos/{nombre}"} if codigo == 200 else set())
        self.assertNotIn("mia", nombre)
        for pedido in ("../claves.env", str(self.afuera / "claves.env"), "nada.png"):
            with self.subTest(pedido=pedido):
                self.assertEqual(self.pedir("ana", "GET", "/foto", nombre=pedido)[0], 404)
        primera, segunda = [self.pedir("ana", "POST", "/foto", nombre="igual.png", contenido=PNG)[1] for vez in "12"]
        self.assertNotEqual(primera, segunda)

    def test_lo_que_no_es_una_foto_no_se_guarda(self):
        antes = self.todo()
        for nombre, contenido, codigo in [("a.png", b"<script>1</script>", 400), ("a.html", PNG, 400), ("a.png", JPG, 400),
                                          ("a", PNG, 400), ("a.png", PNG + b"0" * 2_000_000, 413)]:
            with self.subTest(nombre=nombre, codigo=codigo):
                self.assertEqual(self.pedir("ana", "POST", "/foto", nombre=nombre, contenido=contenido)[0], codigo)
                self.assertEqual(self.todo(), antes)

    def test_la_foto_vuelve_con_el_tipo_del_servidor(self):
        for nombre, contenido, tipo in [("Mi piedra.PNG", PNG, "image/png"), ("b.jpg", JPG, "image/jpeg")]:
            with self.subTest(nombre=nombre):
                guardado = self.pedir("ana", "POST", "/foto", nombre=nombre, contenido=contenido)[1]
                codigo, cuerpo, cabeceras = self.pedir("ana", "GET", "/foto", nombre=guardado)
                self.assertEqual((codigo, cuerpo, cabeceras["Content-Type"]), (200, contenido, tipo))
                self.assertEqual(cabeceras.get("X-Content-Type-Options"), "nosniff")
```

| Fault | The one that notices it |
| --- | --- |
| It saves with the name that arrived, whole or the last part | `test_el_nombre_lo_elige_el_servidor` |
| `ver` opens any name | `test_el_nombre_lo_elige_el_servidor` |
| The signature is not looked at, or the extension is not | `test_lo_que_no_es_una_foto_no_se_guarda` |
| There is no size limit | `test_lo_que_no_es_una_foto_no_se_guarda` |
| `nosniff` is missing | `test_la_foto_vuelve_con_el_tipo_del_servidor` |

A correct signature does not say that the photo is healthy: advisory B is about a photo crafted on purpose.

**Objective 3 is “achieved”** if these three tests pass with your program and if yours notice the faults in the table.

## 4. The addresses<!-- con-niveles  (for going deeper)-->

```python
def es_publica(texto):
    try:
        ip = ipaddress.ip_address(texto)
    except ValueError:
        return False
    if ip.version == 6 and ip.ipv4_mapped is not None:
        ip = ip.ipv4_mapped
    return ip.is_global and not ip.is_multicast


# adentro de Club
    def enlace(self, quien, datos):
        """Busca una página donde se habla de la piedra y devuelve su texto."""
        no = 400, "Esa dirección no se puede usar", {}
        try:
            partes = urlsplit(datos["direccion"])
        except ValueError:
            return no
        if partes.scheme != "https" or not partes.hostname:
            return no
        direcciones = self.red.resolver(partes.hostname)  # se pregunta una sola vez
        if not direcciones or not all(es_publica(una) for una in direcciones):
            return no
        respuesta = self.red.traer(direcciones[0], datos["direccion"])  # y se usa lo que se comprobó
        if respuesta["codigo"] != 200:
            return no
        leido = b""
        for pedazo in respuesta["pedazos"]:
            leido += pedazo
            if len(leido) > 100_000:
                return no
        return 200, leido.decode(errors="replace"), {}
```

The program you received looked at the first address only, asked for the name again to connect and ruled out the private ones instead of accepting the public ones. All three look like a check.

- `100.64.0.1` is neither private nor public for `ipaddress`: with `is_private` it gets through. `224.0.0.1`, which belongs to a group, is not private either.
- An IPv4 address written as IPv6, `::ffff:127.0.0.1`, leads to the same place as `127.0.0.1`. Depending on the version of Python, `is_global` already refuses it or not: that is why the one inside is taken out.
- The limit is looked at while reading. If you put it all together and measure afterwards, the huge page has already come in.

```python
    def buscar(self, direccion):
        return self.pedir("ana", "POST", "/enlace", direccion=direccion)[0]

    def test_solo_direcciones_publicas(self):
        self.red.nombres["mezcla.example"] = [[DE_AFUERA, "10.0.0.5"]]
        for servidor in ("127.0.0.1", "10.0.0.5", "169.254.169.254", "100.64.0.1", "224.0.0.1", "[::1]",
                         "[::ffff:127.0.0.1]", "mezcla.example"):
            with self.subTest(servidor=servidor):
                self.assertEqual(self.buscar(f"https://{servidor}/"), 400)
        self.assertEqual(self.buscar("http://rocas.example/1"), 400)
        self.assertEqual(self.red.visitas, [])

    def test_se_conecta_a_la_que_comprobo(self):
        self.red.nombres["cambia.example"] = [[DE_AFUERA], ["127.0.0.1"], ["127.0.0.1"]]
        self.assertEqual(self.buscar("https://cambia.example/"), 200)
        self.assertEqual(self.red.visitas, [DE_AFUERA])

    def test_no_sigue_redirecciones(self):
        self.red.nombres["otras.example"] = [["192.31.196.20"]]
        self.red.paginas[DE_AFUERA] = {"codigo": 302, "destino": "https://otras.example/", "pedazos": []}
        self.assertEqual(self.buscar("https://rocas.example/1"), 400)
        self.assertEqual(self.red.visitas, [DE_AFUERA])

    def test_deja_de_leer_una_pagina_enorme(self):
        self.red.paginas[DE_AFUERA] = {"codigo": 200, "pedazos": [b"x" * 1000] * 5000}
        self.assertEqual(self.buscar("https://rocas.example/1"), 400)
        self.assertLess(self.red.bajados, 200)
```

| Fault | The one that notices it |
| --- | --- |
| It looks at the first address only | `test_solo_direcciones_publicas`, with `mezcla.example` |
| It refuses with `is_private` | `test_solo_direcciones_publicas`, with `100.64.0.1` and `224.0.0.1` |
| It accepts `http` | `test_solo_direcciones_publicas` |
| It asks for the name again when connecting | `test_se_conecta_a_la_que_comprobo` |
| It follows redirects | `test_no_sigue_redirecciones` |
| It measures the size at the end | `test_deja_de_leer_una_pagina_enorme` |

**Objective 4 is “achieved”** if these four tests pass with your program and if yours notice the six faults in the table.

## 5. The failures<!-- con-niveles  (for going deeper)-->

```python
    def pedir(self, quien, metodo, camino, **datos):
        """Atiende un pedido de una cuenta que ya entró. Devuelve el código, la respuesta y las cabeceras."""
        if (metodo, camino) not in self.rutas:
            return 404, "No existe", {}
        try:
            return self.rutas[metodo, camino](quien, datos)
        except Exception as error:
            referencia = secrets.token_hex(6)
            self.anotar(quien, f"{metodo} {camino}", f"excepción:{type(error).__name__}", "error", referencia)
            return 500, f"Algo falló. Si avisás, contanos esta referencia: {referencia}", {}

    def anotar(self, actor, accion, objeto, resultado, referencia=None):
        hora = datetime.now(timezone.utc).isoformat(timespec="seconds")
        self.registro.append(json.dumps({"hora": hora, "actor": actor, "accion": accion, "objeto": objeto,
                                         "resultado": resultado, "referencia": referencia or secrets.token_hex(6)}))


    def analisis(self, quien, datos):
        """Pide un análisis al laboratorio y descuenta uno del cupo."""
        if not self.es_suya(quien, datos["piedra"]):
            return 404, "No existe", {}
        fila = self.con.execute("SELECT quedan FROM cupos WHERE cuenta = ?", (quien,)).fetchone()
        if fila is None or fila[0] < 1:
            self.anotar(quien, "pedir análisis", f"piedra:{datos['piedra']}", "negado")
            return 403, "No te quedan análisis", {}
        with self.con:  # los dos cambios juntos; si el laboratorio falla, ninguno
            self.con.execute("UPDATE cupos SET quedan = quedan - 1 WHERE cuenta = ?", (quien,))
            self.con.execute("INSERT INTO analisis (cuenta, piedra) VALUES (?, ?)", (quien, datos["piedra"]))
            self.laboratorio.analizar(self.clave, datos["piedra"])
        self.anotar(quien, "pedir análisis", f"piedra:{datos['piedra']}", "hecho")
        return 200, "Análisis pedido", {}
```

If the quota query fails, the exception carries on, `pedir` catches it and nothing is requested. `with self.con:` undoes both changes if the laboratory fails. And “done” (`hecho`) is recorded after the block, once it is done.

One case is left that this does not solve: the laboratory accepts and the database fails when confirming. A transaction undoes what happened in the database, and not a request that has already gone out.

```python
    def eventos(self):
        for renglon in self.club.registro:
            self.assertNotIn("\n", renglon)
        return [json.loads(renglon) for renglon in self.club.registro]

    def test_si_no_se_sabe_el_cupo_no_se_pide(self):
        self.assertEqual(self.pedir("beto", "POST", "/analisis", piedra="2")[0], 403)
        for rotura in ("DELETE FROM cupos WHERE cuenta = 'ana'", "ALTER TABLE cupos RENAME TO cupos_rotos"):
            self.club.con.execute(rotura)
            self.club.con.commit()
            self.assertGreaterEqual(self.pedir("ana", "POST", "/analisis", piedra="1")[0], 400)
        self.assertEqual((self.laboratorio.pedidos, self.filas("analisis")), ([], []))

    def test_todo_o_nada(self):
        self.laboratorio.anda = False
        self.assertGreaterEqual(self.pedir("ana", "POST", "/analisis", piedra="1")[0], 500)
        self.assertEqual((self.filas("cupos"), self.filas("analisis")), ([("ana", 2), ("beto", 0)], []))
        self.assertNotIn("hecho", [evento["resultado"] for evento in self.eventos()])

    def test_el_error_no_cuenta_lo_de_adentro(self):
        self.club.con.execute("ALTER TABLE cupos RENAME TO cupos_rotos")
        codigo, cuerpo, cabeceras = self.pedir("ana", "POST", "/analisis", piedra="1")
        self.assertNotIn("cupos", cuerpo)
        evento = self.eventos()[-1]
        self.assertEqual((evento["actor"], evento["resultado"]), ("ana", "error"))
        self.assertIn(evento["referencia"], cuerpo)
        self.assertNotIn("no such table", str(evento))

    def test_un_renglon_por_evento(self):
        self.pedir("ana", "POST", "/analisis", piedra="1")
        self.pedir("ana", "POST", "/foto", nombre='a\n{"actor": "beto"}\n.png', contenido=PNG)
        self.pedir("beto", "POST", "/analisis", piedra="2")
        eventos = self.eventos()
        for evento in eventos:
            self.assertRegex(evento["hora"], r"(\+00:00|Z)$")
            self.assertLessEqual({"hora", "actor", "accion", "objeto", "resultado", "referencia"}, set(evento))
        self.assertEqual([(evento["actor"], evento["resultado"]) for evento in eventos],
                         [("ana", "hecho"), ("ana", "hecho"), ("beto", "negado")])
```

| Fault | The one that notices it |
| --- | --- |
| If the quota is not known, the analysis is requested anyway | `test_si_no_se_sabe_el_cupo_no_se_pide` |
| The quota is confirmed before the row in `analisis` | `test_todo_o_nada` |
| “Done” is recorded before doing it | `test_todo_o_nada` |
| The answer or the log carries the exception’s message | `test_el_error_no_cuenta_lo_de_adentro` |
| The reference in the log is a different one | `test_el_error_no_cuenta_lo_de_adentro` |
| The log is running text, or JSON put together by hand with someone else’s name in it | `test_un_renglon_por_evento` |

**Objective 5 is “achieved”** if these four tests pass with your program and if yours notice the six faults in the table.

## 6. How to go on

- **<!-- con-niveles All the objectives of your version--><!-- sin-niveles -->All five objectives<!-- /sin-niveles --> “achieved”:** the challenge is complete. Keep your work.
- **Any “not yet”:** fix it and repeat the part it belongs to. If you needed to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** write its case as a test and run it with both programs. What it gives is what counts.

> **Source:** the case, the programs, the advisories, the solution and the tests are our own. The results come from running them with Python 3.14. The order to follow with a leaked key, from [Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html); a file’s name, signature and limits, from [File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html); checking all of a name’s addresses, from [Server-Side Request Forgery Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html); all three by OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Failing by refusing and undoing the whole operation, from [A10:2025 Mishandling of Exceptional Conditions](https://top10.owasp.org/2025/A10_2025-Mishandling_of_Exceptional_Conditions/), by OWASP Top 10, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Changes: summarised in our own words. How pip compares hashes, from [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), which is only linked.
