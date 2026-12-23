---
original: 278a540fb1be
---
# Solution: from the flaw to the test, at both doors

The outputs in parts 1 to 5 are real: they come from the log of this lab’s automatic test, on 23 December 2026, on Ubuntu 24.04 with Python 3.12.3 and Flask 3.1.3. That test runs the programs on this page again and compares. It was not tried on Windows or on a Mac, and the pages were not opened in a browser.

The programs and their messages are in Spanish. The first time a message matters, its meaning is given next to it.

Your program does not have to be the same as this one. What matters is what can be seen from outside, what gets stored and what stops working.

## 1. What someone trying sees

1. Because if the account does not exist it finishes earlier, without calculating the hash: the delay is different even though the message is the same.
2. With the account. An attacker can send the attempts from many IP addresses.
3. Written in the configuration, or checked against a list of trusted domains. Not with the `Host` header just as it arrives.

The output of `explorar.py`:

```text
1. Entrar con una clave equivocada
   ana    código 401, 1 hash, «La clave no es correcta.»
   nadie  código 404, 0 hash, «Esa cuenta no existe.»
2. Ocho claves equivocadas seguidas, y al final la buena
   ana    401 401 401 401 401 401 401 401 303
   nadie  404 404 404 404 404 404 404 404 404
3. Pedir el enlace
   ana    código 200, 0 hash, «Te mandamos un enlace.»
   nadie  código 404, 0 hash, «Esa cuenta no existe.»
   mensaje para ana@correo.example: Para elegir otra clave: http://127.0.0.1:8018/restablecer?token=1-1804680000
4. Usar el enlace de ana, con el nombre de bruno en el campo oculto
   código 303
   ¿ana entra con la clave nueva? no
   ¿bruno entra con la clave nueva? sí
```

«La clave no es correcta» means the password is not right; «Esa cuenta no existe», that account does not exist; «Te mandamos un enlace», we sent you a link. The message says “To choose another password”. At the end, it asks whether each of them gets in with the new password.

- **On signing in** they can be told apart by all three things: code, text and work. **On requesting the link**, by the code and the text. No hash is calculated there in either case.
- **There is no limit:** eight wrong passwords, and the ninth, which is the right one, gets in.
- **The link was `ana`’s and it changed `bruno`’s password.** `cambiar_clave` checks that the link exists and then looks up the account with `request.form.get("nombre", "")`, which comes from the form.
- **The token** is the account number, a hyphen and the time in seconds. Someone who knows the time to within a minute either way has 121 to try.

**It demonstrates** that someone with no account can find out who has one, and that with a link of one’s own it is possible to change someone else’s password. **It does not demonstrate** that anyone has done so.

## 2. Making sign-in the same

In `taller/cuenta.py`, at the top:

```python
import secrets
```

And below `rutas = …`:

```python
# El hash de una clave que nadie conoce, para hacer el mismo trabajo cuando la cuenta no existe.
CLAVE_DE_NADIE = generate_password_hash(secrets.token_urlsafe())
```

The comment says that it is the hash of a password nobody knows, to do the same work when the account does not exist. The function `entrar`, with only what belongs to this part:

```python
@rutas.post("/ingresar")
def entrar():
    nombre = request.form.get("nombre", "")
    clave = request.form.get("clave", "")
    cuenta = buscar_cuenta(nombre)
    guardada = cuenta["clave"] if cuenta else CLAVE_DE_NADIE
    coincide = check_password_hash(guardada, clave)
    if cuenta is None or not coincide:
        return render_template("ingresar.html", aviso="El nombre o la clave no coinciden."), 401
    return dar_sesion(cuenta["id"])
```

The new notice says that the name or the password do not match. The test from the reading stops further and further down: first on the line for the code, then on the one for the page and then on the one for the hashes. These are the three reasons:

```text
AssertionError: 401 != 404
- <p role="alert">La clave no es correcta.</p>
+ <p role="alert">Esa cuenta no existe.</p>
AssertionError: 1 != 0
```

In the middle one, `assertEqual` shows both whole pages; only the lines that change were kept here.

**`CLAVE_DE_NADIE` is calculated once** because making it also costs a hash. Inside the function, it depends on where you put it. If you move the whole line, it is always calculated: the test counts 2 with `ana` and 2 with `nadie`, and it passes, but every sign-in costs twice as much. If you calculate it only when the account does not exist, it counts 1 with `ana` and 2 with `nadie`: the difference is still there, the other way round.

## 3. The limit, with a simulated clock

The tests, inside `Entrar`:

```python
    def test_despues_de_tres_fallos_espera_hasta_la_clave_buena(self):
        for _ in range(3):
            self.assertEqual(self.taller.entrar("ana", "no es esta").codigo, 401)
        self.assertEqual(self.taller.entrar("ana", CLAVES["ana"]).codigo, 429)

    def test_despues_de_varios_fallos_se_sigue_viendo_igual(self):
        for intento in range(1, 7):
            with self.subTest(intento=intento):
                ana = self.taller.entrar("ana", "no es esta")
                nadie = self.taller.entrar("nadie", "no es esta")
                self.assertEqual(ana.codigo, nadie.codigo)
                self.assertEqual(ana, nadie)

    def test_la_espera_crece_y_se_termina(self):
        for _ in range(3):
            self.taller.entrar("ana", "no es esta")
        self.taller.reloj.avanzar(30)
        self.assertEqual(self.taller.entrar("ana", "no es esta").codigo, 401)
        self.taller.reloj.avanzar(30)
        self.assertEqual(self.taller.entrar("ana", CLAVES["ana"]).codigo, 429)
        self.taller.reloj.avanzar(30)
        self.assertEqual(self.taller.entrar("ana", CLAVES["ana"]).codigo, 303)

    def test_mientras_ana_espera_bruno_entra(self):
        for _ in range(3):
            self.taller.entrar("ana", "no es esta")
        self.assertEqual(self.taller.entrar("bruno", CLAVES["bruno"]).codigo, 303)
```

`subTest` marks each pass of the loop as one case: if one fails, it says which and carries on with the rest.

The lines that matter from `antes-limite.txt`, without the time:

```text
FAIL: test_despues_de_tres_fallos_espera_hasta_la_clave_buena (test_cuenta.Entrar.test_despues_de_tres_fallos_espera_hasta_la_clave_buena)
AssertionError: 303 != 429
FAIL: test_la_espera_crece_y_se_termina (test_cuenta.Entrar.test_la_espera_crece_y_se_termina)
AssertionError: 303 != 429
Ran 7 tests
FAILED (failures=2)
```

**Two pass without there being a limit.** The one with `bruno`, because nobody waits, and the one that compares `ana` with `nadie`, because both always give 401. They do not show that the limit is missing: they make sure that adding it does not break something else.

The limit, above `entrar`:

```python
def fallos():
    """Por nombre escrito, exista o no: cuántos fallos seguidos van y hasta cuándo hay que esperar."""
    return current_app.extensions.setdefault("fallos", {})


def espera(cantidad):
    """Los segundos que hay que esperar después de esa cantidad de fallos seguidos."""
    if cantidad < 3:
        return 0
    return min(30 * 2 ** (cantidad - 3), 15 * 60)
```

`fallos` keeps, for each name typed, how many failures in a row there have been and until when to wait. `espera` gives the seconds to wait after that many failures. And `entrar`, complete:

```python
@rutas.post("/ingresar")
def entrar():
    nombre = request.form.get("nombre", "")
    clave = request.form.get("clave", "")
    cantidad, hasta = fallos().get(nombre, (0, 0))
    if ahora() < hasta:
        return render_template("ingresar.html", aviso="Hubo varios intentos. Esperá y probá de nuevo."), 429
    # Se anota como fallo antes de calcular el hash, que es lento. Si sale bien, se borra.
    fallos()[nombre] = (cantidad + 1, ahora() + espera(cantidad + 1))
    cuenta = buscar_cuenta(nombre)
    guardada = cuenta["clave"] if cuenta else CLAVE_DE_NADIE
    coincide = check_password_hash(guardada, clave)
    if cuenta is None or not coincide:
        return render_template("ingresar.html", aviso="El nombre o la clave no coinciden."), 401
    fallos().pop(nombre, None)
    return dar_sesion(cuenta["id"])
```

The new notice asks the person to wait and try again. The comment says that the attempt is recorded as a failure before calculating the hash, which is slow, and deleted if it turns out well. Recording the failure after comparing also meets the rules. Recording it before helps if many attempts arrive at once: while the first hash is being calculated, the others already find the failure recorded.

With this, all seven tests pass.

**Break it.** If it is recorded only when the account exists, the comparison fails, and not until the fourth attempt:

```text
FAIL: test_despues_de_varios_fallos_se_sigue_viendo_igual (test_cuenta.Entrar.test_despues_de_varios_fallos_se_sigue_viendo_igual) (intento=4)
AssertionError: 429 != 401
FAIL: test_despues_de_varios_fallos_se_sigue_viendo_igual (test_cuenta.Entrar.test_despues_de_varios_fallos_se_sigue_viendo_igual) (intento=5)
AssertionError: 429 != 401
FAIL: test_despues_de_varios_fallos_se_sigue_viendo_igual (test_cuenta.Entrar.test_despues_de_varios_fallos_se_sigue_viendo_igual) (intento=6)
AssertionError: 429 != 401
Ran 7 tests
FAILED (failures=3)
```

**`taller2027` against 500 accounts:** not once. Each name adds one failure and it takes three. Two possible measures: rejecting very common passwords when they are chosen, which lets through the ones that are not on the list and the ones already in place; and asking for a second factor, which protects only the accounts that have one. Counting the failures of the whole site and raising an alert also helps: it does not stop the first correct guess, but it lets you find out.

**It demonstrates** that the limit is met with one name at a time and that it does not single out `nadie`. **It does not demonstrate** that it works with several processes: the dictionary lives in the memory of a single one, is lost on restarting and grows with every name somebody makes up. On a real site it goes in a shared place, and old names are deleted.

## 4. The link

The tests, inside `Recuperar`:

```python
    def test_pedir_el_enlace_se_ve_igual_y_solo_escribe_a_ana(self):
        ana = self.taller.pedir_enlace("ana")
        nadie = self.taller.pedir_enlace("nadie")
        self.assertEqual(ana.codigo, nadie.codigo)
        self.assertEqual(ana, nadie)
        self.assertEqual([m["para"] for m in self.taller.mensajes()], ["ana@correo.example"])

    def test_la_direccion_no_sale_de_la_cabecera_host(self):
        self.taller.pedir_enlace("ana", {"Host": "otro.example"})
        self.assertTrue(self.taller.enlace().startswith("http://127.0.0.1:8018/"), self.taller.enlace())

    def test_el_token_no_esta_a_la_vista_en_la_base(self):
        self.taller.pedir_enlace("ana")
        token = self.taller.enlace().partition("token=")[2]
        self.assertNotIn(token, [fila["huella"] for fila in self.taller.restablecimientos()])

    def test_un_enlace_usado_no_cambia_la_clave(self):
        self.taller.pedir_enlace("ana")
        self.taller.restablecer(self.taller.enlace(), "ana", NUEVA)
        segunda = self.taller.restablecer(self.taller.enlace(), "ana", "una tercera clave larga")
        self.assertEqual(self.taller.entrar("ana", NUEVA).codigo, 303)
        self.assertEqual(segunda.codigo, 400)

    def test_un_enlace_vencido_no_cambia_la_clave(self):
        self.taller.pedir_enlace("ana")
        self.taller.reloj.avanzar(31 * 60)
        tarde = self.taller.restablecer(self.taller.enlace(), "ana", NUEVA)
        self.assertEqual(self.taller.entrar("ana", CLAVES["ana"]).codigo, 303)
        self.assertEqual(tarde.codigo, 400)

    def test_el_enlace_de_ana_no_cambia_la_clave_de_bruno(self):
        self.taller.pedir_enlace("ana")
        self.taller.restablecer(self.taller.enlace(), "bruno", NUEVA)
        self.assertEqual(self.taller.entrar("bruno", CLAVES["bruno"]).codigo, 303)
```

The lines that matter from `antes-enlace.txt`: the six new ones fail and the seven from before pass.

```text
FAIL: test_el_enlace_de_ana_no_cambia_la_clave_de_bruno (test_cuenta.Recuperar.test_el_enlace_de_ana_no_cambia_la_clave_de_bruno)
AssertionError: 401 != 303
FAIL: test_el_token_no_esta_a_la_vista_en_la_base (test_cuenta.Recuperar.test_el_token_no_esta_a_la_vista_en_la_base)
AssertionError: '1-1804680000' unexpectedly found in ['1-1804680000']
FAIL: test_la_direccion_no_sale_de_la_cabecera_host (test_cuenta.Recuperar.test_la_direccion_no_sale_de_la_cabecera_host)
AssertionError: False is not true : http://otro.example/restablecer?token=1-1804680000
FAIL: test_pedir_el_enlace_se_ve_igual_y_solo_escribe_a_ana (test_cuenta.Recuperar.test_pedir_el_enlace_se_ve_igual_y_solo_escribe_a_ana)
AssertionError: 200 != 404
FAIL: test_un_enlace_usado_no_cambia_la_clave (test_cuenta.Recuperar.test_un_enlace_usado_no_cambia_la_clave)
AssertionError: 401 != 303
FAIL: test_un_enlace_vencido_no_cambia_la_clave (test_cuenta.Recuperar.test_un_enlace_vencido_no_cambia_la_clave)
AssertionError: 401 != 303
Ran 13 tests
FAILED (failures=6)
```

The fix. At the top, `huella` is added to what is already imported from `ingreso`:

```python
from .ingreso import ahora, cortar_sesiones, dar_sesion, huella
```

Then the three functions. The notice in the first one says “If that account exists, we are sending it a link”:

```python
@rutas.post("/recuperar")
def pedir_enlace():
    cuenta = buscar_cuenta(request.form.get("nombre", ""))
    if cuenta is not None:
        token = secrets.token_urlsafe(32)
        con = abierta()
        con.execute("INSERT INTO restablecimientos (huella, cuenta_id, vence) VALUES (?, ?, ?)",
                    (huella(token), cuenta["id"], ahora() + 30 * 60))
        con.commit()
        escribir(cuenta["correo"],
                 f"Para elegir otra clave: {current_app.config['DIRECCION']}/restablecer?token={token}")
    return render_template("recuperar.html", aviso="Si esa cuenta existe, le mandamos un enlace.")
```

`buscar_enlace` returns which account the link belongs to, or `None` if it does not work:

```python
def buscar_enlace(token):
    """A qué cuenta pertenece ese enlace, o None si no sirve."""
    return abierta().execute(
        "SELECT huella, cuenta_id, nombre, vence FROM restablecimientos"
        " JOIN cuentas ON cuentas.id = cuenta_id WHERE huella = ? AND vence > ?",
        (huella(token), ahora())).fetchone()
```

```python
@rutas.post("/restablecer")
def cambiar_clave():
    enlace = buscar_enlace(request.args.get("token", ""))
    if enlace is None:
        return enlace_malo()
    clave = request.form.get("clave", "")
    if not 15 <= len(clave) <= 200:
        return render_template("restablecer.html", enlace=enlace,
                               aviso="La clave lleva entre 15 y 200 caracteres."), 400
    nueva = generate_password_hash(clave)
    con = abierta()
    gastado = con.execute("DELETE FROM restablecimientos WHERE huella = ?", (enlace["huella"],))
    if gastado.rowcount != 1:
        return enlace_malo()
    con.execute("DELETE FROM restablecimientos WHERE cuenta_id = ?", (enlace["cuenta_id"],))
    con.execute("UPDATE cuentas SET clave = ? WHERE id = ?", (nueva, enlace["cuenta_id"]))
    cortar_sesiones(enlace["cuenta_id"])
    con.commit()
    fallos().pop(enlace["nombre"], None)
    return redirect(url_for("cuenta.ingresar"), 303)
```

- **The account** always comes from `enlace`. The hidden field is no longer used: you can take it out of `restablecer.html`. If you preferred to reject the request when it does not match, that is fine too.
- **The link is used up** in the same operation that changes the password. If two requests arrive together, only one deletes the row; the other gets `rowcount` 0.
- **The short password** is rejected before touching the database.

The output of `despues-enlace.txt`, without the time:

```text
.............
----------------------------------------------------------------------
Ran 13 tests

OK
```

And `explorar.py`, with the token cut short because it changes every time:

```text
1. Entrar con una clave equivocada
   ana    código 401, 1 hash, «El nombre o la clave no coinciden.»
   nadie  código 401, 1 hash, «El nombre o la clave no coinciden.»
2. Ocho claves equivocadas seguidas, y al final la buena
   ana    401 401 401 429 429 429 429 429 429
   nadie  401 401 401 429 429 429 429 429 429
3. Pedir el enlace
   ana    código 200, 0 hash, «Si esa cuenta existe, le mandamos un enlace.»
   nadie  código 200, 0 hash, «Si esa cuenta existe, le mandamos un enlace.»
   mensaje para ana@correo.example: Para elegir otra clave: http://127.0.0.1:8018/restablecer?token=Ab3xYz…
4. Usar el enlace de ana, con el nombre de bruno en el campo oculto
   código 303
   ¿ana entra con la clave nueva? sí
   ¿bruno entra con la clave nueva? no
```

In point 2, `ana` and `nadie` give the same codes, also with the right password. In point 4, `ana`’s link changes `ana`’s password, even though the form says `bruno`.

## 5. The checker and what is missing

From «Tus pruebas» (your tests) onwards. Each line names a change made to the application and says that at least one test fails:

```text
== Tus pruebas
bien  con tu aplicación pasan las 13
bien  si la aplicación contesta otro código si la cuenta no existe, falla al menos una
bien  si la aplicación calcula un hash de más si la cuenta existe, falla al menos una
bien  si la aplicación no pone ningún límite, falla al menos una
bien  si la aplicación solo hace esperar a las cuentas que existen, falla al menos una
bien  si la aplicación deja entrar con la clave buena durante la espera, falla al menos una
bien  si la aplicación espera siempre 30 segundos, falla al menos una
bien  si la aplicación bloquea para siempre, falla al menos una
bien  si la aplicación hace esperar también a las demás cuentas, falla al menos una
bien  si la aplicación contesta otro código al pedir el enlace de una cuenta que no existe, falla al menos una
bien  si la aplicación escribe un mensaje aunque la cuenta no exista, falla al menos una
bien  si la aplicación arma el enlace con la cabecera Host, falla al menos una
bien  si la aplicación guarda el token a la vista, falla al menos una
bien  si la aplicación acepta un enlace usado, falla al menos una
bien  si la aplicación acepta un enlace vencido, falla al menos una
bien  si la aplicación cambia la clave de la cuenta que dice el formulario, falla al menos una
Todo bien.
```

Some things these tests do not show:

- **Time.** They count hashes. When a link is requested, if the account exists a row and a message are written, and if it does not, nothing is: that is different work and the tests do not see it.
- **What happens when `ana` signs in.** On signing in properly, her failure count goes back to zero; the count for a made-up name never does. Someone who triggers the wait and tries again a while later may notice that difference. It is small, and the limit does not close it.
- **Link requests in bulk.** Someone can fill `ana`’s inbox by requesting one after another. OWASP recommends limiting them per account, and that is not done here.
- **Many accounts with one same password,** as in part 3.
- **Email.** The message goes to a file. Who else can read `ana`’s email is not tested here.

## 6. No help: the chess club

We ran both functions with those requests:

```text
A -> 401, 401, 401, 429
B -> 401, 401, 401, 429
C -> 401, 401, 401, 401
D -> 400, 400
E -> 200, 200
```

**The verdict.**

1. “They get the same codes, also after several failures”: **it holds** with A and B, on all four attempts. It counts by what was typed and always calls `comprobar`. If you noted that, when Irene signs in properly, her failure count goes back to zero and the one for `nadie` does not, that is true too: it is the difference from part 5, and none of these rows tests it.
2. “Nobody can try four passwords in a row against a member”: **false**, because of C. The four spellings reach the same record, because `buscar` receives the name already tidied up, and they add to four different counts. With one more space each time, there is no limit.
3. “Each link works only once, because it is deleted”: **false**, because of E. It is deleted, but in the wrong place: only when the password is rejected for being short. D shows the other side of the same mistake: Irene slips up once and is left without a link.

**The changes.** In `entrar`, tidy up the name only once, at the start, and use it both to count and to look up: `escrito = escrito.strip().lower()`. In `cambiar_clave`, move the `del` to the end, just before `return 200`.

**The tests.** Repeat C and expect 401, 401, 401, 429. Repeat E and expect 200, 400, and check that the first password still works. Repeat D and expect 400, 200.

**What cannot be known:** what the page answers when a link is requested with a name that does not exist, where the address comes from, how long the link lasts and whether the sessions are closed when the password changes. The code that would do it is not there.
