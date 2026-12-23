---
original: 3e785412a254
---
# Solution: letting the server cut off the session

The outputs in parts 1 to 6 are real: they come from the log of this lab’s automatic test, on 23 December 2026, on Ubuntu 24.04 with Python 3.12.3 and Flask 3.1.3. That test runs this page’s programs again and compares. It was not tested on Windows or on a Mac, and nothing was opened in a browser: what a browser does with each attribute comes from the MDN documentation.

Your programs do not have to be the same as these. What matters is who gets in at each moment.

## 1. A copy of the signed cookie

1. They can read what it carries. They cannot change it without the signing key.
2. On the server. Deleting the browser’s cookie is also done, and is not enough.
3. It does not limit whoever already has it and uses it often: with each request they keep it open.

`ver_cookie.py`:

```text
nombre: sesion
datos: eyJjdWVudGFfaWQiOjF9
momento y firma: 6 y 27 caracteres
contenido: {'cuenta_id': 1}
con los datos cambiados, ¿entra? no
```

It prints the cookie’s name, its data, the length of the moment and the signature, the content, and whether it gets in with the data changed: `no`. The key does not appear anywhere. The first part of the cookie is text in base64, which is a way of writing and not encryption. The signature did its job: changing the data was no use.

`firmada.txt`:

```text
sesión: sesion_firmada
momento                         copia     navegador de Ana
copiada antes de entrar         no entra  entra
recién entró                    entra     entra
31 minutos sin uso              entra     entra
8 horas y 1 minuto, con uso     entra     entra
salió                           entra     no entra
cambió la clave                 entra     entra
cambió la clave en el teléfono  entra     entra
salió en el teléfono            entra     entra
```

On signing out, the response told Ana’s browser to delete its cookie, and it did. The copy did not receive that response. It still has a complete cookie, with a correct signature, and the server kept nothing that says that session ended.

**It shows** that this copy gets in after sign-out and after the password change. **It does not show** that it works for ever: Flask rejects signatures more than 31 days old, unless its configuration is changed.

## 2. The table, as it comes

The browser keeps a random identifier. The database keeps its SHA-256 hash, whose account it is and two times: when it was created and when it was last used.

`tabla.txt`:

```text
sesión: sesion_tabla
momento                         copia     navegador de Ana
copiada antes de entrar         entra     entra
recién entró                    entra     entra
31 minutos sin uso              entra     entra
8 horas y 1 minuto, con uso     entra     entra
salió                           entra     no entra
cambió la clave                 entra     entra
cambió la clave en el teléfono  entra     entra
salió en el teléfono            entra     entra
```

Only one row changed, and for the worse. With the signed cookie, what the session remembers travels inside it: the earlier copy said “wanted to see repair 1” and never found out that Ana signed in. With the table, the copy and Ana present the same identifier. When `entrar` put Ana’s account on that row, it put it on the copy too.

The table fixes nothing merely by being there. It gives the server something it can delete, and so far nobody deletes it.

## 3. A new identifier at sign-in

According to OWASP, the previous identifier is destroyed and ignored. The test:

```python
    def test_al_entrar_la_cookie_de_antes_deja_de_servir(self):
        ana = self.taller.navegador()
        ana.pedir("GET", "/")
        copia = ana.copiar()
        ana.ingresar("ana")
        self.assertTrue(ana.adentro())
        self.assertFalse(copia.adentro())
```

Before the fix. These are the lines of `antes.txt` that matter, extracted with `grep -E "^(FAIL|ERROR|AssertionError|Ran|OK)"` and without the time:

```text
FAIL: test_al_entrar_la_cookie_de_antes_deja_de_servir (test_sesion.Sesion.test_al_entrar_la_cookie_de_antes_deja_de_servir)
AssertionError: True is not false
Ran 3 tests
FAILED (failures=1)
```

`True is not false` comes from the last line: the copy got in. The fix, in `sesion_tabla.py`:

```python
def entrar(cuenta_id):
    """La contraseña estaba bien. g.sesion es la sesión que ya tenía este navegador, o None."""
    if g.sesion is not None:
        abierta().execute("DELETE FROM sesiones WHERE huella = ?", (g.sesion["huella"],))
    crear(cuenta_id)
```

`crear` does the `commit`, so both things are saved together. Keeping the row and changing its hash to that of a new identifier also works, as long as you also set `creada` to the time of the sign-in. Otherwise, the 8 hours are counted from the visit without an account.

## 4. Two timeouts, without waiting

```python
    def test_vence_si_pasan_mas_de_treinta_minutos_sin_uso(self):
        ana = self.taller.navegador("ana")
        self.taller.reloj.adelantar(29 * MINUTO)
        self.assertTrue(ana.adentro())
        self.taller.reloj.adelantar(31 * MINUTO)
        self.assertFalse(ana.adentro())

    def test_vence_a_las_ocho_horas_aunque_se_use(self):
        ana = self.taller.navegador("ana")
        for _ in range(23):
            self.taller.reloj.adelantar(20 * MINUTO)
            self.assertTrue(ana.adentro())
        self.taller.reloj.adelantar(21 * MINUTO)
        self.assertFalse(ana.adentro())

    def test_despues_de_vencer_se_puede_volver_a_entrar(self):
        ana = self.taller.navegador("ana")
        self.taller.reloj.adelantar(9 * HORA)
        ana.ingresar("ana")
        self.assertTrue(ana.adentro())
```

```text
FAIL: test_vence_a_las_ocho_horas_aunque_se_use (test_sesion.Sesion.test_vence_a_las_ocho_horas_aunque_se_use)
AssertionError: True is not false
FAIL: test_vence_si_pasan_mas_de_treinta_minutos_sin_uso (test_sesion.Sesion.test_vence_si_pasan_mas_de_treinta_minutos_sin_uso)
AssertionError: True is not false
Ran 6 tests
FAILED (failures=2)
```

The third one passes from the start: it makes sure that the fix does not break anything.

Moving forward 9 hours at once does not separate the two timeouts. Either is enough to close, so the test would pass even if one were missing. To look at the total you have to keep the session in use; to look at the lack of use, you have to stay well short of the 8 hours.

In `leer` only the query changes:

```python
    fila = con.execute("SELECT * FROM sesiones WHERE huella = ? AND usada >= ? AND creada >= ?",
                       (huella(valor), ahora - SIN_USO, ahora - TOTAL)).fetchone()
```

The expired row stays in the table until someone deletes it. It does not let anyone in, but it takes up space. In an application in use, a task that cleans up the expired ones every so often is a good idea.

## 5. Signing out and changing the password

```python
    def test_al_salir_termina_esa_sesion_y_ninguna_otra(self):
        ana, telefono = self.taller.navegador("ana"), self.taller.navegador("ana")
        copia = ana.copiar()
        ana.salir()
        self.assertFalse(copia.adentro())
        self.assertTrue(telefono.adentro())

    def test_al_cambiar_la_clave_termina_todo_lo_anterior(self):
        ana, telefono = self.taller.navegador("ana"), self.taller.navegador("ana")
        bruno = self.taller.navegador("bruno")
        copia = ana.copiar()
        ana.cambiar_clave("ana")
        self.assertFalse(copia.adentro())
        self.assertFalse(telefono.adentro())
        self.assertTrue(ana.adentro())
        self.assertTrue(bruno.adentro())
```

```text
FAIL: test_al_cambiar_la_clave_termina_todo_lo_anterior (test_sesion.Sesion.test_al_cambiar_la_clave_termina_todo_lo_anterior)
AssertionError: True is not false
FAIL: test_al_salir_termina_esa_sesion_y_ninguna_otra (test_sesion.Sesion.test_al_salir_termina_esa_sesion_y_ninguna_otra)
AssertionError: True is not false
Ran 8 tests
FAILED (failures=2)
```

If the tests looked only at what is cut off, a fix that empties the whole table would pass them all, and would lock Bruno out too.

```python
def salir():
    """La persona apretó «Salir»."""
    if g.sesion is not None:
        con = abierta()
        con.execute("DELETE FROM sesiones WHERE huella = ?", (g.sesion["huella"],))
        con.commit()
    g.borrar_cookie = True


def cambio_de_clave(cuenta_id):
    """La persona acaba de cambiar su contraseña desde este navegador."""
    abierta().execute("DELETE FROM sesiones WHERE cuenta_id = ?", (cuenta_id,))
    crear(cuenta_id)
```

With “all except mine”, whoever has a copy of that browser’s cookie would stay in. For the server, the copy and Ana are the same row. That is why they are all deleted and a new one is created, which only the browser that sent the change receives. With `crear`, the 8 hours start again: she has just typed her password, and here that counts as a sign-in. Keeping the previous `creada` is also valid.

## 6. What the browser is asked to do

| Attribute | What it limits | A case it does not prevent |
| --- | --- | --- |
| `HttpOnly` | A script on the page reading the cookie | That script sending requests: the cookie travels all the same |
| `Secure` | The cookie travelling over unencrypted HTTP | Whoever can read that computer’s disk reading it |
| `SameSite=Lax` | It travelling with requests that come from another site, except when following a link | A request that comes from another page of the same site |
| `__Host-` | Another subdomain setting it, or it travelling to another host | Someone using a copy of that cookie |

The tests:

```python
    def test_la_cookie_de_produccion_lleva_sus_atributos(self):
        ana = self.taller.navegador("ana")
        ana.salir()
        self.assertEqual(len(ana.recibidas), 2)
        for renglon in ana.recibidas:
            nombre, *atributos = renglon.split("; ")
            for atributo in ("Secure", "HttpOnly", "SameSite=Lax", "Path=/"):
                self.assertIn(atributo, atributos)
            self.assertNotIn("Domain", renglon)
            self.assertTrue(nombre.startswith("__Host-"))

    def test_la_configuracion_local_va_aparte(self):
        local = Taller(COOKIE_NOMBRE="sesion", COOKIE_SEGURA=False)
        self.addCleanup(local.cerrar)
        ana = local.navegador("ana")
        self.assertTrue(ana.adentro())
        atributos = ana.recibidas[0].split("; ")[1:]
        self.assertNotIn("Secure", atributos)
        self.assertIn("HttpOnly", atributos)
```

```text
FAIL: test_la_configuracion_local_va_aparte (test_sesion.Sesion.test_la_configuracion_local_va_aparte)
AssertionError: 'HttpOnly' not found in ['Path=/']
FAIL: test_la_cookie_de_produccion_lleva_sus_atributos (test_sesion.Sesion.test_la_cookie_de_produccion_lleva_sus_atributos)
AssertionError: 'Secure' not found in ['Path=/']
Ran 10 tests
FAILED (failures=2)
```

In `sesion_tabla.py`:

```python
def escribir_cookie(respuesta):
    """Corre al final de cada pedido."""
    nombre = current_app.config["COOKIE_NOMBRE"]
    atributos = {"path": "/", "secure": current_app.config["COOKIE_SEGURA"],
                 "httponly": True, "samesite": "Lax"}
    if g.get("borrar_cookie"):
        respuesta.delete_cookie(nombre, **atributos)
    elif "identificador_nuevo" in g:
        respuesta.set_cookie(nombre, g.identificador_nuevo, **atributos)
```

And in `taller/__init__.py`:

```python
        COOKIE_NOMBRE="__Host-sesion",
        COOKIE_SEGURA=True,
```

The safe one is the default value. Whoever forgets to configure something gets the production cookie, and to have it without `Secure` it has to be written down, as `servir.py` does.

`despues.txt`, without the time:

```text
..........
----------------------------------------------------------------------
Ran 10 tests

OK
```

`reglas.txt`:

```text
sesión: sesion_tabla
momento                         copia     navegador de Ana
copiada antes de entrar         no entra  entra
recién entró                    entra     entra
31 minutos sin uso              no entra  no entra
8 horas y 1 minuto, con uso     no entra  no entra
salió                           no entra  no entra
cambió la clave                 no entra  entra
cambió la clave en el teléfono  no entra  no entra
salió en el teléfono            entra     entra
```

The copy gets in in two rows, and neither is a mistake in the fix. While the session is open, whoever has a copy of the cookie gets in. The rules shorten that time and give Ana a way to cut it off. The attributes make it harder for someone to get the copy.

If you remove `AND creada >= ?` from the query, along with its value, the eight-hour test has to fail and no other:

```text
FAIL: test_vence_a_las_ocho_horas_aunque_se_use (test_sesion.Sesion.test_vence_a_las_ocho_horas_aunque_se_use)
AssertionError: True is not false
Ran 10 tests
FAILED (failures=1)
```

The checker, from your tests on. Each line says that, if the application breaks one rule, at least one of your tests fails:

```text
== Tus pruebas
bien  con tu aplicación pasan las 10
bien  si la aplicación deja viva la cookie de antes de entrar, falla al menos una
bien  si la aplicación no vence por falta de uso, falla al menos una
bien  si la aplicación no vence por tiempo total, falla al menos una
bien  si la aplicación no corta la sesión al salir, falla al menos una
bien  si la aplicación al cambiar la contraseña deja abiertos los otros navegadores, falla al menos una
bien  si la aplicación al cambiar la contraseña deja viva la copia de ese navegador, falla al menos una
bien  si la aplicación vence a los 10 minutos sin uso, falla al menos una
bien  si la aplicación al salir cierra todos los navegadores de la cuenta, falla al menos una
bien  si la aplicación al cambiar la contraseña deja afuera a quien la cambió, falla al menos una
bien  si la aplicación manda la cookie sin HttpOnly, falla al menos una
bien  si la aplicación manda la cookie sin Secure, falla al menos una
bien  si la aplicación manda la cookie sin SameSite, falla al menos una
bien  si la aplicación manda la cookie sin el prefijo __Host-, falla al menos una
Todo bien.
```

**It shows** that the server cuts off at those moments and that it sends that header. **It does not show** what a browser does with it: the test client does not apply `Secure`, `SameSite` or `HttpOnly`.

## 7. The recording studio

**At 12:00.** The program lets in A, B and C. According to what the studio wants, only A should get in.

| | Without use | In total | Program | What the studio wants |
| --- | --- | --- | --- | --- |
| A | 10 minutes | 3 hours | gets in | gets in |
| B | 20 minutes | 12 hours and 30 | gets in | does not: past the total |
| C | 1 hour and 55 | 2 hours | gets in | does not: past the time without use |
| D | 15 hours | 16 hours | does not | does not |

The cause is the `or`. A session is valid if it is within both limits, so it has to be `and`.

**At 12:06.** B, C and D were deleted, and A was left with the same identifier. Still in are Lía **and whoever copied the laptop’s cookie at 9:30**, the very person she changed the password because of. A has to be deleted too, and that browser given a new session.

**At 12:11.** Both can delete bookings. `quitar_coordinacion` changed the account, and the permission is looked up in the copy of the role that stayed in the session. Two fixes: read the role from `cuentas` on each request, or end that account’s sessions when its role changes, so that the copy is made again. The first does not depend on someone remembering to delete.

**The note.** It is true that there are two time counts in the program, that this test passes and that the other sessions are closed. The rest does not follow:

- “Both are tested”: at 13 hours without use both limits are exceeded, and so `or` is false too. The test does not notice the difference. It takes two: 2 hours without use, and 13 hours in steady use.
- “Whoever has copied a cookie is locked out”: that holds for a copy of B, C or D. It does not hold for a copy of A.

**You cannot know** whether whoever copied the cookie got to use it: the time in `usada` may have been set by Lía. Nor do we know how they copied it, or which attributes that cookie carries.
