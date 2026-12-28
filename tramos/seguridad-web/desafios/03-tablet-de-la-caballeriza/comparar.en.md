---
original: 3f65558d6732
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.<!-- con-niveles  In the essential version, parts 1, 2 and 3 count.-->

The code is the same as in the Spanish version. The table with what each name means is in the assignment.

## 1. The six rules

| Rule | Steps that show it | What allows it | What someone can do |
| --- | --- | --- | --- |
| 1 | A browser brings the cookie `abc` and Irma signs in. Another one, with `abc`, asks for `/gastos` and gets Irma’s | `sesion = trae or …`: it uses the identifier that arrived | Leave a cookie on the tablet and wait for someone else to sign in. Having used the tablet earlier is enough |
| 2 | The cookie is copied, Irma signs out and the copy still sees the expenses | `/salir` only asks the browser to delete the cookie. The row stays | Stay in with a cookie copied earlier |
| 3 | Irma signs in on two devices and changes the password on one. The other carries on | `/clave` does not touch `sesiones` | Stay in even though Irma changes the password because she suspects something |
| 4 | You sign in, add nine hours to `servidor.ahora` and `/gastos` answers the same | `quien` searches by `id` and does not look at `creada` or `vista` | Use a cookie copied days ago |
| 5 | The table `sesiones` has in `id` the same text as the cookie | `INSERT … VALUES (sesion, …)` saves the identifier as it is | With a copy of the database, get into every open session |
| 6 | `Set-Cookie: sesion=…; Path=/; Max-Age=1200` | `HttpOnly`, `Secure` and `SameSite` are missing | Read the cookie with a script that got into the page, see it on an unencrypted connection or make it travel in a `POST` from another site |

**The comment.** `Max-Age=1200` tells the browser when to delete the cookie. Nobody deletes a copy, and the server still accepts it. It also counts from signing in, and not from the last use.

Some browsers treat a cookie without `SameSite` as if it were `Lax`, and others do not. That is why it is written.

**Objective 1 is “achieved”** if for all six you wrote the steps or the value, the line or what is missing, and what someone can do with what in their hands. For 6, all three attributes have to be there. The explanation of the comment has to say that the browser keeps the limit and the server does not.

## 2. The fix

```python
def huella(valor):
    """Para buscar un identificador al azar sin guardarlo."""
    return hashlib.sha256(valor.encode()).hexdigest()


# adentro de Servidor
    def quien(self, trae):
        """La sesión de quien hace el pedido, si no venció, o None. Anota que se usó."""
        self.con.execute("DELETE FROM sesiones WHERE vista <= ? OR creada <= ?",
                         (self.ahora - SIN_USO, self.ahora - EN_TOTAL))
        self.con.execute("UPDATE sesiones SET vista = ? WHERE id = ?", (self.ahora, huella(trae)))
        return self.con.execute("SELECT * FROM sesiones WHERE id = ?", (huella(trae),)).fetchone()

    def cerrar_sesion(self, trae):
        self.con.execute("DELETE FROM sesiones WHERE id = ?", (huella(trae),))

    def cerrar_todas(self, cuenta):
        self.con.execute("DELETE FROM sesiones WHERE cuenta = ?", (cuenta,))

    def abrir_sesion(self, cuenta, trae):
        """Anota una sesión nueva y devuelve la cabecera con la cookie."""
        self.cerrar_sesion(trae)
        sesion = secrets.token_urlsafe(32)
        self.con.execute("INSERT INTO sesiones VALUES (?, ?, ?, ?)", (huella(sesion), cuenta, self.ahora, self.ahora))
        return {"Set-Cookie": f"sesion={sesion}; Path=/; HttpOnly; Secure; SameSite=Lax"}
```

`SIN_USO` (without use) is `20 * 60` and `EN_TOTAL` (in total) is `6 * 60 * 60`. Two things change in the routes. `/salir` calls `servidor.cerrar_sesion(trae)` before answering. And the end of `/clave` becomes this:

```python
    servidor.guardar_clave(cuenta["id"], datos["nueva"])
    servidor.cerrar_todas(cuenta["id"])
    return 200, "Clave cambiada", servidor.abrir_sesion(cuenta["id"], trae)
```

The identifier is a long random value: SHA-256 is enough, because it cannot be tried one by one like a password.

**These are valid too:** saving the time it expires instead of the time it was created; not deleting the expired ones and refusing them when searching; marking a session as closed instead of deleting the row; `SameSite=Strict`; or leaving `Max-Age` as well as the server’s check.

**These are not valid:**

| Fix | Why not |
| --- | --- |
| Changing the identifier and leaving the previous row alive | The cookie the browser brought still works |
| On signing out, deleting all the account’s sessions | Rule 2 leaves the ones on other devices open |
| On changing the password, closing them all and not opening a new one | Rule 3 says whoever changed it stays in |
| Updating `creada` on each use | A session used often never expires |
| Using `lenta` for the identifier, with a different salt per row | The whole table has to be gone through on each request, and there is no need |

**Objective 2 is “achieved”** if the six tests in part 3 pass with your program.

## 3. The tests

These go inside the class `Pruebas`. **Copy them into another file, `pruebas-solucion.py`, with the same beginning and the same end as `pruebas.py`, and run them against your program as well.** The ones that follow in parts 4 and 5 go in the same file.

```python
    def test_entrar_da_un_identificador_nuevo(self):
        tablet = self.navegador("puesto-por-otra-persona")
        self.assertEqual(tablet.entrar(IRMA)[0], 200)
        self.assertEqual(tablet.pedir("GET", "/gastos")[0], 200)
        self.assertEqual(self.navegador("puesto-por-otra-persona").pedir("GET", "/gastos")[0], 401)
        anterior = tablet.cookie
        tablet.entrar(SAUL)
        self.assertEqual(self.navegador(anterior).pedir("GET", "/gastos")[0], 401)

    def test_salir_cierra_en_el_servidor(self):
        tablet, telefono = self.adentro(), self.adentro()
        copia = self.navegador(tablet.cookie)
        self.assertEqual(copia.pedir("GET", "/gastos")[0], 200)
        self.assertEqual(tablet.pedir("POST", "/salir")[0], 200)
        self.assertEqual(copia.pedir("GET", "/gastos")[0], 401)
        self.assertEqual(telefono.pedir("GET", "/gastos")[0], 200)

    def test_cambiar_la_clave_cierra_las_demas(self):
        tablet, telefono, de_saul = self.adentro(), self.adentro(), self.adentro(SAUL)
        anterior = telefono.cookie
        self.assertEqual(telefono.pedir("POST", "/clave", actual=CLAVES[IRMA], nueva="otra")[0], 200)
        self.assertEqual(tablet.pedir("GET", "/gastos")[0], 401)
        self.assertEqual(self.navegador(anterior).pedir("GET", "/gastos")[0], 401)
        self.assertEqual(telefono.pedir("GET", "/gastos")[0], 200)
        self.assertEqual(de_saul.pedir("GET", "/gastos")[0], 200)

    def test_la_sesion_vence_en_el_servidor(self):
        minuto = 60
        quieto, activo = self.adentro(), self.adentro()
        self.servidor.ahora += 19 * minuto
        self.assertEqual(activo.pedir("GET", "/gastos")[0], 200)
        self.servidor.ahora += 2 * minuto  # 21 minutos sin usar la primera
        self.assertEqual(quieto.pedir("GET", "/gastos")[0], 401)
        for vuelta in range(22):  # la otra se usa cada 15 minutos, hasta 5 horas y 51
            self.assertEqual(activo.pedir("GET", "/gastos")[0], 200)
            self.servidor.ahora += 15 * minuto
        self.assertEqual(activo.pedir("GET", "/gastos")[0], 200)
        self.servidor.ahora += 10 * minuto
        self.assertEqual(activo.pedir("GET", "/gastos")[0], 401)
        self.assertEqual(activo.entrar(IRMA)[0], 200)

    def test_la_tabla_no_sirve_para_entrar(self):
        tablet = self.adentro()
        for fila in self.servidor.con.execute("SELECT * FROM sesiones"):
            for valor in fila:
                self.assertEqual(self.navegador(str(valor)).pedir("GET", "/gastos")[0], 401)
        self.assertEqual(tablet.pedir("GET", "/gastos")[0], 200)

    def test_los_atributos_de_la_cookie(self):
        tablet = self.adentro()
        al_entrar = tablet.ultima
        tablet.pedir("POST", "/clave", actual=CLAVES[IRMA], nueva="otra")
        for cabecera in (al_entrar, tablet.ultima):
            cookie = SimpleCookie(cabecera)["sesion"]
            self.assertTrue(cookie["httponly"])
            self.assertTrue(cookie["secure"])
            self.assertIn(cookie["samesite"].lower(), ("lax", "strict"))
```

With the program you received, all six fail. With the corrected one they pass.

**To test your tests,** put one fault at a time back into your program. Each one has to make one of them fail:

| Fault | The one that notices it here |
| --- | --- |
| On signing in, it uses the identifier that arrived | `test_entrar_da_un_identificador_nuevo` |
| `/salir` only deletes the cookie | `test_salir_cierra_en_el_servidor` |
| `/salir` closes all of the account’s sessions | `test_salir_cierra_en_el_servidor`, with the phone |
| `/clave` does not close the others | `test_cambiar_la_clave_cierra_las_demas` |
| `/clave` closes the other account’s too | `test_cambiar_la_clave_cierra_las_demas`, with Saúl |
| It does not expire for lack of use | `test_la_sesion_vence_en_el_servidor` |
| It does not expire at 6 hours | `test_la_sesion_vence_en_el_servidor`, with the one used every 15 minutes |
| The table keeps the identifier as it is | `test_la_tabla_no_sirve_para_entrar` |
| One of the cookie’s attributes is missing | `test_los_atributos_de_la_cookie` |

To notice that the 6-hour limit is missing, adding nine hours at once is not enough: by then the session has already expired for lack of use. You have to use it in between.

**Objective 3 is “achieved”** if your tests fail with the program you received because of the fault they look for, pass with yours and notice the nine in the table. Each test does not need to check everything: what counts is what they notice together.

## 4. Signing in and recovering<!-- con-niveles  (for going deeper)-->

```python
def espera(fallas):
    return 0 if fallas < 3 else min(20 * 2 ** (fallas - 3), 10 * 60)


@ruta("POST", "/entrar")
def entrar(servidor, datos, trae):
    correo = datos["correo"].strip().lower()
    cuenta = servidor.con.execute("SELECT * FROM cuentas WHERE correo = ?", (correo,)).fetchone()
    intento = servidor.con.execute("SELECT * FROM intentos WHERE correo = ?", (correo,)).fetchone()
    if intento and servidor.ahora < intento["hasta"]:
        return 429, "Esperá un rato y probá de nuevo", {}
    # Sin cuenta se hace el mismo trabajo, contra una huella que no es de nadie.
    sal, guardada = (cuenta["sal"], cuenta["clave"]) if cuenta else ("de nadie", "")
    if servidor.lenta(datos["clave"], sal) != guardada:
        fallas = (intento["fallas"] if intento else 0) + 1
        servidor.con.execute("INSERT OR REPLACE INTO intentos VALUES (?, ?, ?)",
                             (correo, fallas, servidor.ahora + espera(fallas)))
        return 401, "El correo o la clave no son esos", {}
    servidor.con.execute("DELETE FROM intentos WHERE correo = ?", (correo,))
    return 200, "Entraste", servidor.abrir_sesion(cuenta["id"], trae)


@ruta("POST", "/olvide")
def olvide(servidor, datos, trae):
    correo = datos["correo"].strip().lower()
    cuenta = servidor.con.execute("SELECT * FROM cuentas WHERE correo = ?", (correo,)).fetchone()
    if cuenta is not None:
        codigo = secrets.token_urlsafe(32)
        servidor.con.execute("INSERT INTO enlaces VALUES (?, ?, ?)",
                             (huella(codigo), cuenta["id"], servidor.ahora + 15 * 60))
        servidor.correos.append({"para": correo, "cuenta": cuenta["id"], "codigo": codigo})
    return 200, "Si hay una cuenta con ese correo, te mandamos un enlace", {}


@ruta("POST", "/recuperar")
def recuperar(servidor, datos, trae):
    enlace = servidor.con.execute("SELECT * FROM enlaces WHERE codigo = ? AND vence > ?",
                                  (huella(datos["codigo"]), servidor.ahora)).fetchone()
    if enlace is None:
        return 400, "El enlace no sirve", {}
    cuenta = servidor.con.execute("SELECT * FROM cuentas WHERE id = ?", (enlace["cuenta"],)).fetchone()
    servidor.guardar_clave(cuenta["id"], datos["nueva"])
    servidor.cerrar_todas(cuenta["id"])
    servidor.con.execute("DELETE FROM enlaces WHERE cuenta = ?", (cuenta["id"],))
    servidor.con.execute("DELETE FROM intentos WHERE correo = ?", (cuenta["correo"],))
    return 200, "Clave cambiada", {}
```

Four things to watch:

- the slow function is used when there is no account too. Otherwise the answer arrives sooner, and that already tells;
- failures are counted by the email that was typed, whether it exists or not, in lower case and without spaces, the same way it is searched;
- the account that changes comes from the link’s row. The value `cuenta` in the request is not looked at;
- the wait is compared before trying the password.

```python
    def test_no_se_sabe_quien_tiene_cuenta(self):
        nadie = "nadie@correo.example"
        for vuelta in range(5):  # también cuando ya hay que esperar
            dichos = []
            for correo in (IRMA, nadie):
                antes = self.servidor.trabajo
                dicho = self.navegador().entrar(correo, "mala")
                dichos.append((dicho, self.servidor.trabajo - antes))
            self.assertEqual(dichos[0], dichos[1])
        self.assertEqual(self.navegador().pedir("POST", "/olvide", correo=IRMA),
                         self.navegador().pedir("POST", "/olvide", correo=nadie))
        self.assertEqual([correo["para"] for correo in self.servidor.correos], [IRMA])

    def test_la_espera(self):
        def probar(clave, correo=IRMA):
            return self.navegador().entrar(correo, clave)[0]

        self.assertEqual([probar("mala"), probar("mala"), probar("mala", " Irma@Correo.example ")], [401] * 3)
        self.assertEqual(probar(CLAVES[IRMA]), 429)
        self.assertEqual(probar(CLAVES[SAUL], SAUL), 200)
        self.servidor.ahora += 19
        self.assertEqual(probar("mala"), 429)  # no suma ni alarga
        self.servidor.ahora += 1
        self.assertEqual(probar("mala"), 401)  # la cuarta falla: 40 segundos
        self.servidor.ahora += 39
        self.assertEqual(probar(CLAVES[IRMA]), 429)
        self.servidor.ahora += 1
        self.assertEqual(probar(CLAVES[IRMA]), 200)
        self.assertEqual([probar("mala"), probar("mala"), probar(CLAVES[IRMA])], [401, 401, 200])

    def test_la_espera_tiene_tope(self):
        for vuelta in range(12):
            self.servidor.ahora += 24 * 60 * 60
            self.assertEqual(self.navegador().entrar(IRMA, "mala")[0], 401)
        self.servidor.ahora += 599
        self.assertEqual(self.navegador().entrar(IRMA)[0], 429)
        self.servidor.ahora += 1
        self.assertEqual(self.navegador().entrar(IRMA)[0], 200)

    def pedir_codigo(self, correo=IRMA):
        self.navegador().pedir("POST", "/olvide", correo=correo)
        return self.servidor.correos[-1]["codigo"]

    def recuperar(self, codigo, **mas):
        return self.navegador().pedir("POST", "/recuperar", codigo=codigo, **{"nueva": "nueva", **mas})[0]

    def test_el_enlace_sirve_una_vez_y_para_su_cuenta(self):
        tablet, otro = self.adentro(), self.pedir_codigo()
        codigo = self.pedir_codigo()
        for vuelta in range(3):
            self.navegador().entrar(IRMA, "mala")
        self.assertEqual(self.recuperar(codigo), 200)
        self.assertEqual(self.navegador().entrar(IRMA, "nueva")[0], 200)  # también termina la espera
        self.assertEqual(tablet.pedir("GET", "/gastos")[0], 401)
        self.assertEqual(self.recuperar(codigo, nueva="tercera"), 400)
        self.assertEqual(self.recuperar(otro, nueva="tercera"), 400)

    def test_el_enlace_no_cambia_otra_cuenta(self):
        self.recuperar(self.pedir_codigo(), cuenta="2")
        self.assertEqual(self.navegador().entrar(SAUL)[0], 200)
        self.assertEqual(self.navegador().entrar(SAUL, "nueva")[0], 401)

    def test_el_enlace_vence_y_no_queda_en_la_tabla(self):
        codigo = self.pedir_codigo()
        for fila in self.servidor.con.execute("SELECT * FROM enlaces"):
            self.assertNotIn(codigo, [str(valor) for valor in fila])
        self.servidor.ahora += 16 * 60
        self.assertEqual(self.recuperar(codigo), 400)
        self.assertEqual(self.navegador().entrar(IRMA)[0], 200)
```

| Fault | The one that notices it |
| --- | --- |
| With no account, the slow function is not used | `test_no_se_sabe_quien_tiene_cuenta` |
| Only failures of accounts that exist are counted | `test_no_se_sabe_quien_tiene_cuenta`, from the fourth round |
| During the wait, the right password gets in | `test_la_espera` |
| The wait does not double | `test_la_espera` |
| The link changes the account the request says | `test_el_enlace_no_cambia_otra_cuenta` |
| The link works twice | `test_el_enlace_sirve_una_vez_y_para_su_cuenta` |
| The link does not expire | `test_el_enlace_vence_y_no_queda_en_la_tabla` |
| Recovering the password does not close the sessions | `test_el_enlace_sirve_una_vez_y_para_su_cuenta` |

This limit looks at one email at a time. It does not stop someone who tries a single very common password against many emails: class 8 says what else is needed.

**Objective 4 is “achieved”** if these tests pass with your program and if yours notice the eight faults in the table.

## 5. The request nobody meant to make<!-- con-niveles  (for going deeper)-->

One function compares, and `pedir` calls it before reaching any route:

```python
def sale_de_aca(cabeceras):
    sitio = cabeceras.get("Sec-Fetch-Site")
    if sitio is not None:
        return sitio == "same-origin"
    return cabeceras.get("Origin") == SITIO


# en Servidor.pedir, antes de mirar la cookie
        if metodo != "GET" and not sale_de_aca(cabeceras):
            return 403, "El pedido no salió de esta aplicación", {}
```

`/autorizar` becomes `@ruta("POST", "/autorizar")`.

**These are not valid:**

| Fix | Why not |
| --- | --- |
| Only adding `SameSite` to the cookie | It is another layer. `/entrar` is requested without a cookie, and another page on the same site sends it anyway |
| Accepting `same-site` | A page on another subdomain gets through |
| Accepting when both headers are missing | Rule 11 says it is refused |
| An `Origin` that **starts** with its own address | `https://caballeriza.example.premios.example` starts like that too |
| Looking at `Origin` even though `Sec-Fetch-Site` says something else | Rule 11 goes by the first one when it comes |
| A check written in each function | It works today, and the next route is born without it |

```python
    def datos_guardados(self):
        return [tuple(fila) for tabla in ("gastos", "cuentas")
                for fila in self.servidor.con.execute(f"SELECT * FROM {tabla}")]

    def test_un_get_no_cambia_nada(self):
        irma, antes = self.adentro(), self.datos_guardados()
        for metodo, camino in caballeriza.RUTAS:
            if metodo == "GET":
                irma.pedir("GET", camino, id="1", actual=CLAVES[IRMA], nueva="otra")
        irma.pedir("GET", "/autorizar", id="1")
        self.assertEqual(self.datos_guardados(), antes)

    def test_un_pedido_de_otro_sitio_no_pasa(self):
        irma, antes = self.adentro(), self.datos_guardados()
        for cabeceras in ({"Sec-Fetch-Site": "cross-site"}, {"Sec-Fetch-Site": "same-site"},
                          {"Sec-Fetch-Site": "cross-site", "Origin": caballeriza.SITIO},
                          {"Origin": "https://premios.example"}, {"Origin": caballeriza.SITIO + ".premios.example"},
                          {"Origin": "null"}, {}):
            for metodo, camino in caballeriza.RUTAS:
                if metodo == "POST":
                    with self.subTest(cabeceras=cabeceras, camino=camino):
                        codigo, cuerpo = irma.pedir("POST", camino, cabeceras, id="1", correo=SAUL, clave=CLAVES[SAUL],
                                                    actual=CLAVES[IRMA], nueva="otra", codigo="x")
                        self.assertEqual(codigo, 403)
        self.assertEqual(self.datos_guardados(), antes)
        self.assertEqual(irma.pedir("GET", "/gastos", {"Sec-Fetch-Site": "cross-site"})[0], 200)

    def test_un_pedido_propio_pasa(self):
        for cabeceras in ({"Sec-Fetch-Site": "same-origin"}, {"Origin": caballeriza.SITIO}):
            with self.subTest(cabeceras=cabeceras):
                self.servidor = caballeriza.Servidor()
                irma = self.adentro()
                self.assertEqual(irma.pedir("POST", "/autorizar", cabeceras, id="1")[0], 200)
                self.assertEqual(irma.pedir("GET", "/gastos")[1], [("Herraje de Tormenta", "autorizado")])
```

| Fault | The one that notices it |
| --- | --- |
| `/autorizar` is still a `GET` | `test_un_get_no_cambia_nada` |
| It is checked only on `/autorizar` | `test_un_pedido_de_otro_sitio_no_pasa`, on the other routes |
| `same-site` is accepted | `test_un_pedido_de_otro_sitio_no_pasa` |
| It is accepted with neither header | `test_un_pedido_de_otro_sitio_no_pasa` |

**Objective 5 is “achieved”** if these three tests pass with your program, if the check is in a single place and if yours notice the four faults in the table and check that a request of its own gets through.

## 6. How to go on

- **<!-- con-niveles All the objectives of your version--><!-- sin-niveles -->All five objectives<!-- /sin-niveles --> “achieved”:** the challenge is complete. Keep your work.
- **Any “not yet”:** fix it and repeat the part it belongs to. If you needed to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** write its case as a test and run it with both programs. What it gives is what counts.

> **Source:** the case, the program, the solution and the tests are our own. The results come from running them with Python 3.14. The same answer for every account and the wait, from [Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html); the single-use link, from [Forgot Password](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html); comparing where the request comes from, from [Cross-Site Request Forgery Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html); all three by OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The cookie’s attributes, from [Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Changes: summarised in our own words.
