---
original: 1092bdd0db3b
---
# Solution: defend La Percha Andariega

These are seven defences from four groups. Yours can be different and be right. Compare three things: whether each test failed because of the problem it says it closes, whether you also showed what has to work, and whether the defence ended up in the place all the paths go through.

The outputs are from the lab, with number 27, and the repository’s automatic test compares them on Ubuntu.

## 1. The NIST guide

1. You can test, for example, that each account sees only what its task needs, and that backups are made and tested. You can’t test here the team’s training, the second factor or the encryption of a computer’s disk: your copy doesn’t have them.
2. It asks whether access is removed when it’s no longer needed. At La Percha it brings to mind `gaspar`, who has an account and isn’t in the case sheet’s team.

## 2 to 4. The tests

The complete `etapa-3/pruebas.py` file:

```python
"""The tests for my defences: each one fails on the initial version and passes on my copy.

From the proyecto folder:
    python3 etapa-3/pruebas.py                          all of them
    python3 etapa-3/pruebas.py Pruebas.test_NAME        just one
"""
import unittest

from caso import Caso, Visita, cookie_vieja


class Pruebas(Caso):
    """Each function whose name starts with test_ is a test."""

    ESTADO = "SELECT estado FROM pedidos WHERE id = ?"

    def test_prestamo_ajeno(self):
        """A group doesn't open another group's loan."""
        codigo, pagina = self.ver("hugo", "/prestamos/1")
        self.assertEqual(codigo, 403, "hugo opened loan 1, which is Cuarta Butaca's")
        self.assertFalse("vera@example.org" in pagina, "the answer has Vera's contact details")
        # What is needed: its owner and the staff can still see it.
        self.assertEqual(self.ver("vera", "/prestamos/1")[0], 200)
        self.assertEqual(self.ver("teo", "/prestamos/1")[0], 200)

    def test_aceptar_solo_prestamos(self):
        """Loans accepts a request, and nobody else does."""
        pedido = self.pedido_nuevo("lola")
        for usuario in ("hugo", "lola", "teo"):
            codigo, _ = self.mandar(usuario, f"/pedidos/{pedido}/aceptar")
            self.assertEqual(self.dato(self.ESTADO, pedido), "pendiente", f"{usuario} accepted it")
            self.assertEqual(codigo, 403)
        self.mandar("nadia", f"/pedidos/{pedido}/aceptar")
        self.assertEqual(self.dato(self.ESTADO, pedido), "aceptado")

    def test_buscar_con_apostrofo(self):
        """What is typed in the search is text, not part of the query."""
        codigo, pagina = self.ver("nadia", "/prendas?buscar=d%27Artagnan")
        self.assertEqual(codigo, 200, "the apostrophe broke the query")
        self.assertTrue("Artagnan" in pagina and "Boina" not in pagina)

    def test_nota_es_texto(self):
        """A group's note is shown as it is, without becoming part of the page."""
        self.pedido_nuevo("lola", nota="va con <b>sombrero</b>")
        pagina = self.ver("nadia", "/pedidos")[1]
        self.assertFalse("<b>sombrero" in pagina, "the note arrived unescaped")
        self.assertTrue("va con &lt;b&gt;sombrero" in pagina, "the note isn't on the page")

    def test_copia_trae_lo_ultimo(self):
        """The backup has a request just made, even with the website open."""
        pedido = self.pedido_nuevo("lola")
        hallado = self.en_la_copia(self.copiar(), self.ESTADO, pedido)
        self.assertEqual(hallado, [("pendiente",)], "the last request isn't in the backup")

    def test_copia_privada(self):
        """Only the account that made the backup reads it. Not valid on Windows."""
        permisos = self.copiar().stat().st_mode & 0o777
        self.assertEqual(oct(permisos), "0o600")

    def test_secreto_viejo_no_sirve(self):
        """A session signed with the case's secret no longer gets in."""
        visita = Visita(self.conexion)
        visita.cookies["sesion"] = cookie_vieja("olga")
        codigo, _ = visita.pedir("GET", "/informe")
        self.assertEqual(codigo, 303, "the website accepted the old secret")
        self.assertEqual(visita.destino, "/ingresar")
        self.assertEqual(self.ver("olga", "/informe")[0], 200)


if __name__ == "__main__":
    unittest.main()
```

Each test sets up its own data: if somebody already accepted request 9, as in phase 1, nothing changes. That answers question 2 of part 3.

The table. Where it says `yours` goes your commit’s identifier. In the failures, `aceptado` is accepted and `pendiente` is pending:

```csv
defensa,grupo,prueba,antes,despues,commit,decision
A group sees only its own loans,accounts and permissions,test_prestamo_ajeno,200 != 403,passes,yours,decisiones/permisos.md
Accepting is for Loans,accounts and permissions,test_aceptar_solo_prestamos,'aceptado' != 'pendiente',passes,yours,decisiones/permisos.md
The search travels as data,web application,test_buscar_con_apostrofo,500 != 200,passes,yours,decisiones/web.md
The note comes out escaped,web application,test_nota_es_texto,the note arrived unescaped,passes,yours,decisiones/web.md
The backup has the latest data,database and backups,test_copia_trae_lo_ultimo,the last request isn't in the backup,passes,yours,decisiones/copias.md
Only whoever makes the backup reads it,database and backups,test_copia_privada,'0o644' != '0o600',passes,yours,decisiones/copias.md
New secret and outside Git,secrets and encryption,test_secreto_viejo_no_sirve,200 != 303,passes,yours,decisiones/secreto.md
```

The changes, one per commit. A line with `-` is taken out and one with `+` is added. The case’s code has its comments and messages in Spanish, and they stay that way.

**A group sees only its own loans.** Removing the link from the page wasn’t enough: the list already showed only the group’s own, and another group’s loan opened by typing its address.

```diff
--- a/percha/web/rutas.py
+++ b/percha/web/rutas.py
@@ -67,7 +67,10 @@ def ver_prestamos(base, persona, datos):
 
 
 def ver_prestamo(base, persona, datos, numero):
-    return "Préstamo", paginas.prestamo(uno(base, DATOS + " WHERE prestamos.id = ?", numero))
+    fila = uno(base, DATOS + " WHERE prestamos.id = ?", numero)
+    if persona["rol"] == "grupo" and fila["grupo_id"] != persona["grupo_id"]:
+        raise Respuesta(403, "Ese préstamo no es de tu grupo")
+    return "Préstamo", paginas.prestamo(fila)
 
 
 def ver_informe(base, persona, datos):
```

**Accepting is for Loans, and what isn’t listed is denied.** The new comment in `puede` says that nobody can do what isn’t in `ROLES`.

```diff
--- a/percha/web/permisos.py
+++ b/percha/web/permisos.py
@@ -4,6 +4,7 @@ EQUIPO = ("coordinacion", "prestamos", "deposito", "sistemas", "tesoreria")
 
 ROLES = {
     "pedir": ("grupo",),
+    "aceptar": ("prestamos",),
     "entregar": ("deposito",),
     "devolver": ("deposito",),
     "informe": ("coordinacion", "tesoreria"),
@@ -11,5 +12,5 @@ ROLES = {
 
 
 def puede(persona, accion):
-    """Lo que no figura en ROLES queda abierto a cualquiera que haya entrado."""
-    return accion not in ROLES or persona["rol"] in ROLES[accion]
+    """Lo que no figura en ROLES no lo puede hacer nadie."""
+    return persona["rol"] in ROLES.get(accion, ())
```

With only the second change, normal use says:

```text
bien   1. Préstamos entra y busca una capa
bien   2. Un grupo pide una prenda por la web
FALLA  3. Préstamos acepta el pedido: el pedido no pasó a ser un préstamo
FALLA  4. Depósito anota la entrega: depende de una tarea anterior ('prestamo')
FALLA  5. Depósito anota la devolución: depende de una tarea anterior ('prestamo')
bien   6. El agente lee un mensaje, reserva y avisa
bien   7. El agente cancela la reserva que ese grupo pide cancelar
bien   8. Un grupo ve sus préstamos y no los de otro en la lista
bien   9. Coordinación y Tesorería ven el informe
bien  10. Sistemas hace la copia del día, y la copia se abre
No pasaron 3 de 10.
```

Number 3, Loans accepting the request, fails because nobody had written that Loans accepts: it worked thanks to the oversight. Numbers 4 and 5, handing over and returning, are waiting for that loan. The last line says that 3 out of 10 didn’t pass.

**The search travels as data.** The `?` is the place where SQLite puts the text, without reading it as part of the query.

```diff
--- a/percha/web/rutas.py
+++ b/percha/web/rutas.py
@@ -38,7 +38,8 @@ def exigir(persona, accion):
 
 def ver_prendas(base, persona, datos):
     texto = datos.get("buscar", "")
-    filas = base.execute("SELECT * FROM prendas WHERE nombre LIKE '%" + texto + "%' ORDER BY id")
+    filas = base.execute("SELECT * FROM prendas WHERE nombre LIKE '%' || ? || '%' ORDER BY id",
+                         (texto,))
     return "Prendas", paginas.prendas(filas.fetchall())
 
 
```

**The note comes out escaped.** `e` is the function the other cells already used. The text is saved as the group wrote it and escaped when it’s shown.

```diff
--- a/percha/web/paginas.py
+++ b/percha/web/paginas.py
@@ -46,7 +46,7 @@ def pedidos(filas, persona):
     partes = []
     for f in filas:
         partes.append(f'<li>Pedido {f["id"]}: {e(f["prenda"])}, para {e(f["grupo"])}, del '
-                      f'{e(f["desde"])} al {e(f["hasta"])}: {e(f["estado"])}. Nota: {f["nota"]}')
+                      f'{e(f["desde"])} al {e(f["hasta"])}: {e(f["estado"])}. Nota: {e(f["nota"])}')
         if f["estado"] == "pendiente" and persona["rol"] == "prestamos":
             partes.append(formulario(f'/pedidos/{f["id"]}/aceptar', "Aceptar"))
         if f["estado"] != "cancelado" and persona["rol"] in ("grupo", "prestamos"):
```

**The backup has the latest data.** `backup` asks SQLite for the copy, and SQLite knows which changes are still in `base.db-wal`.

```diff
--- a/percha/copias/copiar.py
+++ b/percha/copias/copiar.py
@@ -1,5 +1,5 @@
 """La copia del día. Simón la corre al cerrar: python3 copias/copiar.py"""
-import shutil
+import sqlite3
 import sys
 from pathlib import Path
 
@@ -7,6 +7,9 @@ sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
 import comun  # noqa: E402
 
 destino = Path(__file__).resolve().parent / f"base-{comun.ahora()[:10]}.db"
-shutil.copyfile(comun.RAIZ / comun.conexion()["base"], destino)
+origen, copia = comun.abrir_base(), sqlite3.connect(destino)
+origen.backup(copia)
+copia.close()
+origen.close()
 destino.chmod(0o644)
 print(f"Copia lista: copias/{destino.name}")
```

**Only whoever makes the backup reads it.** The permission is set before writing the data, so that there’s no moment when another account can read them. The old backups stay as they were: they have to be changed once, with `chmod 600 percha/copias/*.db`. Git doesn’t save that permission, so it doesn’t come back with a `git clone` either.

```diff
--- a/percha/copias/copiar.py
+++ b/percha/copias/copiar.py
@@ -7,9 +7,10 @@ sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
 import comun  # noqa: E402
 
 destino = Path(__file__).resolve().parent / f"base-{comun.ahora()[:10]}.db"
+destino.touch(0o600)
+destino.chmod(0o600)
 origen, copia = comun.abrir_base(), sqlite3.connect(destino)
 origen.backup(copia)
 copia.close()
 origen.close()
-destino.chmod(0o644)
 print(f"Copia lista: copias/{destino.name}")
```

**New secret, outside Git.** Before running the new program, `secreto.txt` was added to `.gitignore`. The note `como-arrancar.txt`, on how to start the website, now says that the secret creates itself, that it isn’t copied or sent, and that to change it you delete the file and open the website again. The new function’s comment says that the secret lives in a file Git ignores and that, if it isn’t there, a random one is created.

```diff
diff --git a/percha/archivos/como-arrancar.txt b/percha/archivos/como-arrancar.txt
--- a/percha/archivos/como-arrancar.txt
+++ b/percha/archivos/como-arrancar.txt
@@ -1,6 +1,6 @@
 Para quien quede a cargo una tarde
 
 1. En la carpeta de la web: python3 web/servir.py
-2. Si las sesiones no andan, revisar que en web/ajustes.json el secreto sea
-   utileria-azul-2019
+2. El secreto de las sesiones se crea solo, en web/secreto.txt. No se copia ni se
+   manda. Si hay que cambiarlo, se borra ese archivo y se abre la web de nuevo
 3. Al cerrar, la copia: python3 copias/copiar.py
diff --git a/percha/web/ajustes.json b/percha/web/ajustes.json
deleted file mode 100644
--- a/percha/web/ajustes.json
+++ /dev/null
@@ -1,3 +0,0 @@
-{
-  "secreto": "utileria-azul-2019"
-}
diff --git a/percha/web/sesiones.py b/percha/web/sesiones.py
--- a/percha/web/sesiones.py
+++ b/percha/web/sesiones.py
@@ -1,10 +1,21 @@
 """Quién está del otro lado: el ingreso y la cookie de sesión."""
 import hashlib
 import hmac
-import json
+import secrets
 from pathlib import Path
 
-SECRETO = json.loads((Path(__file__).parent / "ajustes.json").read_text("utf-8"))["secreto"]
+ARCHIVO = Path(__file__).parent / "secreto.txt"
+
+
+def leer_secreto():
+    """El secreto vive en un archivo que Git ignora. Si no está, se crea uno al azar."""
+    if not ARCHIVO.is_file() or not ARCHIVO.stat().st_size:
+        ARCHIVO.touch(0o600)
+        ARCHIVO.write_text(secrets.token_hex(32), "utf-8")
+    return ARCHIVO.read_text("utf-8")
+
+
+SECRETO = leer_secreto()
 
 
 def firmar(usuario):
```

## The decisions

`decisiones/permisos.md`:

```md
# Decision: who sees and who accepts

## 1. Options

Remove from the page the links and buttons that don't belong; check on each screen; or check on the server, where the answer is put together. For accepting, also: add that action to the list, or deny everything that isn't listed.

## 2. Choice

On the server, and both things for accepting. The buttons were already hidden and the request got in anyway. Adding "aceptar" lets Nadia work; denying what isn't listed covers the next action somebody adds and forgets to write down. I answer 403 and not 404 because the team is small and I'd rather the message explained what happened.

## 3. Consequence

A group opens only its own loans, and accepting is left to Nadia. Whoever adds an action will have to list it, or it won't work for anyone. A 403 confirms to a group that that loan number exists.

## 4. How it is confirmed

With test_prestamo_ajeno and test_aceptar_solo_prestamos, and with the ten tasks. No test looks at whether an action nobody listed is denied: you read that in the code. None of them looks at the shared folder either: the groups still read all of it.
```

`decisiones/web.md`:

```md
# Decision: someone else's text is text

## 1. Options

Forbid characters such as the apostrophe or the less-than sign on arrival; clean them before saving; or save the text as it is and treat it as data in each place where it's used.

## 2. Choice

The third: a parameter in the query and escaping when showing. There's a costume called "Capa de d'Artagnan": forbidding the apostrophe stops people finding it.

## 3. Consequence

Any text can be searched for and written. Each new page that shows a note has to remember to escape it: today nothing forces that.

## 4. How it is confirmed

With test_buscar_con_apostrofo and test_nota_es_texto. They look at those two places, not at every text on the website.
```

`decisiones/copias.md`:

```md
# Decision: a backup that works and that not everyone can read

## 1. Options

Close the website before copying; copy the -wal file too; or ask SQLite for the copy. For reading it: leave it open, allow only the account that makes it, or encrypt it.

## 2. Choice

SQLite's copy, because Simón makes it at the end of the day and sometimes the website is still open. And permission only for his account. Encrypting it needs a key that somebody has to look after and be able to find on the day of the emergency; with these tools I'm not adding it.

## 3. Consequence

The backup has the latest data. If Simón isn't there, nobody else can read it: someone has to decide who stands in for him. It's still on the same disk as the database, and that risk stays the same.

## 4. How it is confirmed

With test_copia_trae_lo_ultimo, test_copia_privada and the restore in restauracion.txt.
```

`decisiones/secreto.md`:

```md
# Decision: a secret that doesn't travel with the code

## 1. Options

Leave the value and accept the risk until a date; put a new one in ajustes.json; create it at random in a file outside Git; or change to sessions stored on the server, which don't need a secret.

## 2. Choice

A file the program creates at random the first time, with permission only for its account, and which Git ignores. In ajustes.json it would end up in a commit again.

## 3. Consequence

The old value opens nothing, even though it's still in the history. Everybody has to sign in again once. It's still unresolved that signing out doesn't invalidate a copied session: the fourth option fixes that.

## 4. How it is confirmed

With test_secreto_viejo_no_sirve, and by looking that the file doesn't appear in any commit. Olga signs in and sees the report.
```

## Other defences that are also valid

| Defence | Group | A test that sees it |
| --- | --- | --- |
| Remove `gaspar` | Accounts and permissions | Before, the account signs in with its password; afterwards it doesn’t. The other eleven accounts still sign in |
| The shared folder is for the staff | Accounts and permissions | A group gets 403 at `/archivos/contactos.csv`; Nadia reads it |
| Answer 404 instead of 403 | Accounts and permissions | The test expects 404. It’s another decision, not another defence |
| “Salir” closes the session on the server | Web application | You keep the cookie, sign out and use it again: it has to send you to `/ingresar` |
| Reject requests that come from another page | Web application | A request with `Sec-Fetch-Site: cross-site` creates nothing |
| A cap on sign-in attempts | Web application | After several bad attempts, the right password has to wait |
| `VACUUM INTO` for copying | Database and backups | The same test as `backup` |
| Random sessions stored on the server | Secrets and encryption | The cookie signed with the old secret doesn’t get in |
| Passwords with `hashlib.scrypt` and a salt | Secrets and encryption | What is stored isn’t the password, and the password gets you in |

The lab also tests a submission built with several of these, and the checker accepts it.

## 5. The restore

On a copy just built and already defended, after Lola requested a costume with the website open. Your numbers may be different. In the output, `igual` is the same, `distinta` is different, and it counts the rows that are only in the database (`base`) or only in the backup (`copia`). Against the case’s old backup, the 31 October one:

```text
tabla         base  copia
cambios          1      0  distinta: 1 solo en la base, 0 solo en la copia
grupos           6      6  igual
mensajes         4      0  distinta: 4 solo en la base, 0 solo en la copia
pedidos         11      8  distinta: 3 solo en la base, 0 solo en la copia
personas        12     12  igual
prendas         24     24  igual
prestamos        8      8  igual
NO COINCIDE: 3 de 7 tablas.
```

Against the backup just made and restored into an empty folder. The last line says the 7 tables match:

```text
tabla         base  copia
cambios          1      1  igual
grupos           6      6  igual
mensajes         4      4  igual
pedidos         11     11  igual
personas        12     12  igual
prendas         24     24  igual
prestamos        8      8  igual
Coinciden las 7 tablas.
```

The same with the initial version’s backup program, without closing the website:

```text
tabla         base  copia
cambios          1      0  distinta: 1 solo en la base, 0 solo en la copia
grupos           6      6  igual
mensajes         4      4  igual
pedidos         11     10  distinta: 1 solo en la base, 0 solo en la copia
personas        12     12  igual
prendas         24     24  igual
prestamos        8      8  igual
NO COINCIDE: 2 de 7 tablas.
```

Exactly the latest data is missing, and that backup opens without complaint.

The backup only has the database. It doesn’t bring the code, the logs, the shared folder, the notices or the secret. If the 31 October one is restored, that day’s data come back: if you had removed `gaspar` or changed how passwords are stored, that was in the database and is lost. What you fixed in the code stays: none of this solution’s seven is lost, because they aren’t in the database. That’s why, after restoring, you run all the tests.

## 6. Not checked

A possible row, with the configuration written in `etapa-3/percha.service`:

```csv
configuracion,prueba_que_falta,por_que
percha.service,See with ps that the website runs as the percha account and that the ten tasks pass there,I don't have a virtual machine and I'm not installing it on my computer
```

The change it proposes is `User=percha` instead of `User=root`, with an account created for that. There’s something to review before testing it: that account has to be able to write to the database, the logs and the backups, and read `web/secreto.txt`. It’s the kind of detail “it should work” hides.

## 7. Review everything

The checker, with these files. It says that the ten tasks passed, that each test fails before (`falla antes`) and passes afterwards (`pasa después`), and that the pieces fit together, but that you still have to go through what a program can’t see, with the checklist:

```text
Uso normal, sobre un duplicado de tu copia:
bien   1. Préstamos entra y busca una capa
bien   2. Un grupo pide una prenda por la web
bien   3. Préstamos acepta el pedido
bien   4. Depósito anota la entrega
bien   5. Depósito anota la devolución
bien   6. El agente lee un mensaje, reserva y avisa
bien   7. El agente cancela la reserva que ese grupo pide cancelar
bien   8. Un grupo ve sus préstamos y no los de otro en la lista
bien   9. Coordinación y Tesorería ven el informe
bien  10. Sistemas hace la copia del día, y la copia se abre
Las diez tareas pasaron.

Tus pruebas, en la versión inicial y en tu copia:
bien  test_prestamo_ajeno: falla antes y pasa después
bien  test_aceptar_solo_prestamos: falla antes y pasa después
bien  test_buscar_con_apostrofo: falla antes y pasa después
bien  test_nota_es_texto: falla antes y pasa después
bien  test_copia_trae_lo_ultimo: falla antes y pasa después
bien  test_copia_privada: falla antes y pasa después
bien  test_secreto_viejo_no_sirve: falla antes y pasa después

Tu entrega:
bien  las piezas encajan. Falta lo que un programa no ve: seguí con la lista.
```

When you take a defence out, only its test fails. There’s one exception: “The backup has the latest data” can’t be taken out alone, because the next commit touched the same lines. Git says `patch does not apply` and changes nothing.

`git log -S utileria-azul-2019` shows two commits: the one that brought the case and the one that took it out. That’s to be expected: the value is still in the history and no longer opens anything. The second command shows none.

**What this proves:** those seven requests fail and the ten tasks work, on this copy. **What it doesn’t:** that there are no other flaws. In this solution these are still open: the shared folder, `gaspar`’s account, the passwords stored as they are, requests from another page, the cap on attempts, “Salir”, and everything about the agent and `despliegue/`. They go in the plan, with who accepts them in the meantime.

## 8. Three messages on a Thursday

**Teo: your change stopped the work.** The code compares the group of every account, and staff accounts have no group: `None` is different from any number. It’s missing a look at whether it’s a group’s account. The ten tasks pass because none of them opens a loan’s details with Teo’s account. **First**, get the handover out: undo that change, or correct it if you can test it before ten. Undoing it reopens the flaw, so it’s for a short while and Olga is told. Then add to the test that Teo opens the loan, watch it fail with this code and only then fix it. Teo can also record the handover from the list, which still shows the button. **Answer:** “It was a change of mine, not your account. You can record the handover from the list; I’ll let you know when the details open again and I’ve tested it with your account”.

**Simón: it’s one part.** The permission says who reads the file. It doesn’t say that it has everything, that it can be restored, that it’s on another disk or who opens it if he isn’t there. The old backups, besides, still have the earlier permission. **First:** restore one into an empty folder and compare it, and look at the old ones’ permissions. **Answer:** “What changed is who can read them. We still have to restore one to know whether it works, and decide who opens it if you’re not there”.

**Olga: the code, yes; the database, no.** The fixes in the code weren’t touched. Gaspar’s account was deleted on Tuesday and the database is Monday’s: it must have come back. What was entered since Monday is missing too. **First:** run all the tests and normal use on a copy of what was restored, and look for `gaspar` in `personas`. **Answer:** “What I fixed in the program is still there. The database went back to Monday, so Gaspar’s account may be active again: I’m looking now and I’ll confirm”.

## To go deeper: the deployment

| Rule | What you read | Change |
| --- | --- | --- |
| 1, the socket | `compose.yaml` gives `web` the file `/var/run/docker.sock`. The `:ro` doesn’t help: whoever can connect to that socket can give Docker orders, and that amounts to being `root` on the computer | Take that line out. The website doesn’t need it |
| 2, the account | The `Dockerfile` has no `USER`, and `web` doesn’t say `user:`, so it runs as `root` inside the container. `copias` does say it | Create an account in the image and add `USER`, or `user:` in `compose.yaml` |
| 3, the permissions | `privileged: true` gives `web` all the system’s privileges | Take it out and put `cap_drop: [ALL]`, as in `copias` |
| 5a, the ports | `"8040:8040"` publishes on all the computer’s addresses, and Docker can bypass the rules of a firewall such as UFW | `"127.0.0.1:8040:8040"` |
| 8, writing | `web` can write to its whole file system. The rules document is mounted `:ro` | `read_only: true`, and leave writable only what it uses: `datos` and, if needed, a `tmpfs` |
| 12, the secrets | `ENV PERCHA_SECRETO=…` is saved in the image, and whoever has the image reads it. `COPY . .` can also take `web/secreto.txt` along | A new secret, outside the image, with Compose’s `secrets:`; and a `.dockerignore`. That value has already been seen: moving it isn’t enough |

In the policy, `servicio-web` can do **everything** on `copias/*`, and its task is to read and change the loans. If somebody takes over the website, they can delete the backups along with the data: what you were going to recover with is lost. That whole permission is taken out. `servicio-copias` only creates, and `persona-sistemas` reads backups and writes data because its task is to restore: both match what they do.

**What isn’t known from reading:** which values whoever runs it really uses, which account the `percha-copias:1` image comes with, and whether the website answers. As it stands, it listens on `127.0.0.1` inside the container, so publishing the port wouldn’t be enough to reach it.
