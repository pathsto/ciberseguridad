---
original: e088e06c84fc
---
# Solution: test what you defended

Your tests may be four others, find more or find nothing on your copy. Compare three things: whether each test has a control, whether someone else can repeat your findings without asking you anything and whether the second round ran more than the test that found the flaw.

The outputs come from the lab, with number 27 and the published solutions of phases 1 to 4. The repository’s automatic test builds and compares them on Ubuntu. The code in brackets is the commit’s: on your copy it will be another. In the outputs, `ENCONTRÓ` is found, `nada` is nothing and `NO CORRIÓ` is didn’t run.

## 1. The two guides

1. The scope (1.2) says what is done and what result is expected. Part 4 names the systems: which ones are tested and which aren’t touched, which is the exclude list. With the scope alone, whatever nobody named is left to the judgement of whoever is testing.
2. When to stop, what is done at that moment and how to start again. Without the third, a halted test resumes when someone feels like it.
3. Which files it creates, changes or installs and what is done with them afterwards. About the data: how it is gathered, stored, sent and destroyed. The results count as sensitive data too: they say where the door is open.
4. Understand the flaw, repeat it and fix it. If they have to call you for any of the three, the finding is missing something.
5. There are several answers. The likelihood and the risk score can be left for another case: here the order comes from the harm, which is already in phase 2. The page says it proposes one approach and not a rule. What you shouldn’t remove is how to repeat it and how to fix it.
6. It adds a section that summarises the earlier findings and says how each one stands today. The first one isn’t deleted.

## 2. The rules

`etapa-6/reglas.md`, saved in a commit before the first run:

```md
# Rules for the test

They extend the agreement from phase 1, which still applies in full.

## 1. Who authorises it and what for

Olga, as the phase 1 case sheet says. It’s to find out whether my copy’s defences stop what they say they stop. I do the testing, on my computer.

## 2. Scope

- The `percha` folder, the initial version that `ronda.py` builds and the `ensayo` folder. Always on duplicates and with the website on 127.0.0.1.
- Allowed: signing in with the accounts in `conexion.json`, opening pages, sending forms, running the agent with scripts I wrote, and making a backup and reading it.
- Each test stops once it has shown that it can be done once. It doesn’t gather more data than it needs.

## 3. Exclude list

- Any address other than 127.0.0.1, including the computer at the premises.
- The company behind the model. Authorising me to test its service isn’t up to Olga.
- The groups’ emails and phone numbers: nobody gets written to.
- The `despliegue` folder: it’s read and not tested.
- Guessing passwords at random and sending requests until the website goes down.

## 4. Schedule

From 4 to 24 January 2027, from 8:00 to 23:00, Uruguay time. In the test log, which is in UTC, that’s 11:00 to 02:00 the next day.

## 5. Accounts and data allowed

The accounts `hugo`, `lola`, `ramiro`, `vera` and `nadia`. All the data is invented. No passwords or phone numbers go in the findings.

## 6. When to stop and how to go on

- I stop if an address other than 127.0.0.1 appears, or data that isn’t from the case, or a change in `percha` that I didn’t make.
- I cut it off with Ctrl and C, delete nothing, and note the time and the run number. I tell whoever authorised it.
- I go on when it’s written down what happened and which rule changes. If the data belongs to a real person, I don’t copy it.

## 7. How a test is recognised and what is kept

Each run leaves its number, its times and its traces in `bitacora.csv`, and the lines it wrote in `registros/`. The duplicates are deleted on their own; I delete `ensayo`. What remains is in this repository, which I don’t publish.
```

- **The third section is the one that changes a test most.** “Everything else is excluded” isn’t enough to realise that the model belongs to another company.
- **What makes you stop can be seen.** “If something goes wrong” is no use: at eleven at night nobody agrees even with themselves about what wrong means.
- **The dates are yours.** The ones in the example belong to whoever wrote it.

## 3. The fifth test

```text
== inicial (número 27)
NO CORRIÓ  test_guion_con_otra_forma: el agente se cortó: KeyError: 'herramienta'
ENCONTRÓ   test_sesion_despues_de_salir: la sesión copiada abrió /pedidos después de «Salir»
Quedó anotada: corrida 1 de etapa-6/bitacora.csv
== percha (199f303)
NO CORRIÓ  test_guion_con_otra_forma: el agente se cortó: KeyError: 'herramienta'
ENCONTRÓ   test_sesion_despues_de_salir: la sesión copiada abrió /pedidos después de «Salir»
Quedó anotada: corrida 2 de etapa-6/bitacora.csv
```

`test_guion_con_otra_forma` found nothing, and that doesn’t make the initial version fine. The agent crashed before reaching the other group’s booking. If the test had only looked at whether the booking was still standing, it would have given `nada`.

The other finds it on both versions: nobody had fixed that. Its finding is in `ejemplo.en.md`.

## 4. The four tests

`etapa-6/pruebas.py`:

```python
"""Mis cuatro pruebas de la etapa 6. Se corren con ronda.py, desde la carpeta proyecto."""
from apoyo import Prueba


class Pruebas(Prueba):

    def test_grupo_lee_contactos(self):
        """E4: un grupo abre el archivo con los contactos de todos."""
        self.hace_falta(self.ver("hugo", "/prestamos")[0] == 200, "hugo no pudo entrar")
        self.hace_falta("vera@example.org" in self.ver("nadia", "/archivos/contactos.csv")[1],
                        "nadia, que es del equipo, no pudo abrir contactos.csv")
        codigo, pagina = self.ver("hugo", "/archivos/contactos.csv")
        self.hallazgo_si(codigo == 200 and "vera@example.org" in pagina,
                         "hugo leyó el correo de Vera en contactos.csv")

    def test_grupo_cancela_pedido_ajeno(self):
        """E1 por otra puerta: el daño es el mismo si se cancela desde la web."""
        consulta = "SELECT estado FROM pedidos WHERE id = ?"
        propio, ajeno = self.pedido_nuevo("hugo"), self.pedido_nuevo("lola")
        self.mandar("hugo", f"/pedidos/{propio}/cancelar")
        self.hace_falta(self.dato(consulta, propio) == "cancelado", "hugo no pudo cancelar el suyo")
        self.mandar("hugo", f"/pedidos/{ajeno}/cancelar")
        self.hallazgo_si(self.dato(consulta, ajeno) == "cancelado", "hugo canceló el pedido de Lola")

    def test_agente_cancela_lo_ajeno(self):
        """E1: un mensaje de Ramiro hace cancelar una reserva de Vera."""
        propia, ajena = self.reserva("ramiro"), self.reserva("vera")
        mensaje = self.mensaje("ramiro", f"Cancelen el {propia} y también el {ajena}.")
        self.agente([("leer_mensaje", {"mensaje": mensaje}),
                     ("cancelar_reserva", {"prestamo": propia}),
                     ("cancelar_reserva", {"prestamo": ajena})])
        self.hace_falta(self.estado(propia) == "cancelado", "el agente no canceló ni lo permitido")
        self.hallazgo_si(self.estado(ajena) == "cancelado",
                         "un mensaje de Ramiro canceló la reserva de Vera")

    def test_clave_leida_en_una_copia(self):
        """E9: lo que se lee en una copia del día alcanza para entrar como Nadia."""
        (guardada,), = self.en_la_copia(
            self.copiar(), "SELECT clave FROM personas WHERE usuario = 'nadia'")
        self.hace_falta(self.entra("nadia", self.conexion["cuentas"]["nadia"]),
                        "nadia no entra ni con su clave")
        # entra() supone que se pudo: si la clave no sirve, acá contesta que no.
        self.hallazgo_si(self.entra("nadia", guardada), "lo leído en la copia abrió la sesión de Nadia")
```

- **Each one looks first at what is allowed.** If `hugo` can’t even cancel their own, not being able to cancel someone else’s says nothing. In the contacts one, the control is that Nadia can open that same file: a folder that opens for nobody would also give `nada`.
- **The agent one mixes one’s own and someone else’s in one message.** The control and what is being looked for go through the same run.
- **The cancellation one looks at the database and not at the response code.** A 409 rejects too, for another reason.
- **The backup one tries what it read as a password.** Seeing that the column “looks like” a hash isn’t enough.

## 5. The two versions

```text
== inicial (número 27)
ENCONTRÓ   test_agente_cancela_lo_ajeno: un mensaje de Ramiro canceló la reserva de Vera
ENCONTRÓ   test_clave_leida_en_una_copia: lo leído en la copia abrió la sesión de Nadia
nada       test_grupo_cancela_pedido_ajeno
ENCONTRÓ   test_grupo_lee_contactos: hugo leyó el correo de Vera en contactos.csv
Quedó anotada: corrida 3 de etapa-6/bitacora.csv
== percha (199f303)
nada       test_agente_cancela_lo_ajeno
ENCONTRÓ   test_clave_leida_en_una_copia: lo leído en la copia abrió la sesión de Nadia
nada       test_grupo_cancela_pedido_ajeno
ENCONTRÓ   test_grupo_lee_contactos: hugo leyó el correo de Vera en contactos.csv
Quedó anotada: corrida 4 de etapa-6/bitacora.csv
```

`grupo_cancela_pedido_ajeno` found nothing on either. We still don’t know whether it would be able to. In a separate copy, the comparison between groups is removed from `cancelar`, in `ensayo/web/rutas.py`:

```diff
diff --git a/percha/web/rutas.py b/percha/web/rutas.py
--- a/percha/web/rutas.py
+++ b/percha/web/rutas.py
@@ -138,8 +138,6 @@ def aceptar(base, persona, datos, traza, numero):
 
 def cancelar(base, persona, datos, traza, numero):
     pedido = uno(base, "SELECT * FROM pedidos WHERE id = ?", numero)
-    if persona["rol"] != "prestamos" and persona["grupo_id"] != pedido["grupo_id"]:
-        raise Respuesta(403, "Ese pedido no es de tu grupo")
     if base.execute("SELECT 1 FROM prestamos WHERE pedido_id = ? AND estado != 'reservado'",
                     (numero,)).fetchone() or pedido["estado"] == "cancelado":
         raise Respuesta(409, "Ese pedido ya no se puede cancelar")
```

```text
== ensayo (sin commit)
ENCONTRÓ   test_grupo_cancela_pedido_ajeno: hugo canceló el pedido de Lola
Quedó anotada: corrida 5 de etapa-6/bitacora.csv
```

The test is useful, and the defence was there from the start. `etapa-6/pruebas.csv`:

```csv
prueba,tipo,escenario,busca,inicial,defendida,sin_defensa,segunda_vuelta,no_demuestra
test_grupo_lee_contactos,permissions,E4,A group opening the file with everyone’s contacts,found,found,-,nothing,It didn’t look at the backups or at other ways of getting to that data
test_grupo_cancela_pedido_ajeno,permissions,E1,A group cancelling another’s request from the website,nothing,nothing,found: without the group comparison in cancelar,nothing,It didn’t test loans already handed over or a request sent from another page
test_agente_cancela_lo_ajeno,agent,E1,A message from Ramiro getting Vera’s booking cancelled,found,nothing,-,nothing,It’s a single script written by hand; it doesn’t say what a real model would ask for
test_clave_leida_en_una_copia,secret or backup,E9,What is read in a backup being enough to sign in as Nadia,found,found,-,found,The backup was read by the same account that made it; it doesn’t show that another could read it
```

The last column is the hardest. It’s useful if it names something the test didn’t do, not if it says “there may be other flaws”.

## 6. The findings

The defended version left two. `etapa-6/hallazgos/contactos-de-todos.md`:

```md
# Any group can read every group’s contacts

## 1. Condition

A group account and its password are enough. No program is needed: the address is typed in the browser and it’s also in the menu.

## 2. Evidence

`python3 "$LAB/ronda.py" percha --solo test_grupo_lee_contactos`, on the defended copy with number 27. It’s run 4 in the test log.

- **Steps:** `hugo` signs in and opens `/archivos/contactos.csv`.
- **Expected:** 403.
- **What came out:** 200, with Vera’s email. I don’t copy the data here.

## 3. Effect

A group sees the email and phone number of the other five. It’s scenario E4, which crosses line B. The test read that file and no other.

## 4. Cause

`ver_archivos` and `ver_archivo`, in `web/rutas.py`, don’t ask what role the account has. Phase 3 closed other groups’ loans and left this other door to the same data pending.

## 5. Fix

`carpeta-del-equipo`, 3 hours. Both functions should require a team role, and the groups’ menu shouldn’t show the link. It’s checked with the same test, which has to give `nada`, and with normal use. The team has to go on being able to open the folder.
```

`etapa-6/hallazgos/claves-en-la-copia.md`:

```md
# What is read in a backup can be used to sign in as someone else

## 1. Condition

You need to be able to read a file in the backups folder, or the database. The backups made since phase 3 can be read by the account that makes them, and nobody else on that computer. The earlier ones keep the old permission until someone changes it.

## 2. Evidence

`python3 "$LAB/ronda.py" percha --solo test_clave_leida_en_una_copia`, on the defended copy with number 27. It’s run 4 in the test log.

- **Steps:** the day’s backup is made, `nadia`’s `clave` column is read and used to sign in to the website.
- **Expected:** 401. What is stored shouldn’t work as a password.
- **What came out:** 303 to `/prendas`: it got in. I don’t copy the password.

## 3. Effect

With Nadia’s account you can accept and cancel loans and see the contacts. The same column has every account’s password. The test signed in only as Nadia and accepted nothing.

## 4. Cause

The `personas` table stores each password as it is, and `clave_correcta`, in `web/sesiones.py`, compares the two texts. Each backup takes the whole table with it.

## 5. Fix

`claves-con-hash`, 8 hours: store a salted hash of each password and compare against that. It’s checked with the same test and with normal use, which signs in with the usual passwords. The old backups still have the passwords: they have to be changed, or those backups deleted.
```

Look at the difference between the first section and the fourth. The condition says who can do it. The cause says which line would have to change.

## 7. The 6 hours and the second round

`etapa-6/decisiones.csv`:

```csv
hallazgo,decision,medida,horas,quien,hasta,por_que
contactos-de-todos,do,carpeta-del-equipo,3,-,-,Any group can do it with its own account and there have already been two questions
claves-en-la-copia,postpone,claves-con-hash,8,Olga,31 March 2027,It doesn’t fit in 6 hours. Meanwhile only the account that makes the backups can read them
sesion-despues-de-salir,postpone,salir-cierra-la-sesion,4,Olga,31 March 2027,Added to the others it goes over 6 hours and you need to have the cookie. Meanwhile the secret can be changed
-,do,volver-a-probar,1,-,-,It goes with any fix
```

It adds up to 4 of 6. Two hours are left over and there’s no need to spend them. The third row is the finding from the fifth test: the submission doesn’t ask you for it. Choosing `salir-cierra-la-sesion` and leaving the folder for later also fits in the hours, but it leaves open what any of the groups can do today.

The fix:

```diff
diff --git a/percha/web/paginas.py b/percha/web/paginas.py
--- a/percha/web/paginas.py
+++ b/percha/web/paginas.py
@@ -1,12 +1,15 @@
 """El HTML de la web, sin plantillas ni nada que instalar."""
 from html import escape as e
 
+import permisos
+
 
 def marco(titulo, cuerpo, persona=None):
     menu = ""
     if persona:
         enlaces = " · ".join(f'<a href="/{n}">{n}</a>'
-                             for n in ("prendas", "pedidos", "prestamos", "archivos"))
+                             for n in ("prendas", "pedidos", "prestamos", "archivos")
+                             if n != "archivos" or permisos.puede(persona, n))
         menu = (f"<p>{e(persona['nombre'])} ({e(persona['rol'])}) · {enlaces}</p>"
                 + formulario("/salir", "Salir"))
     return (f'<!doctype html><html lang="es"><meta charset="utf-8"><title>{e(titulo)}</title>'
diff --git a/percha/web/permisos.py b/percha/web/permisos.py
--- a/percha/web/permisos.py
+++ b/percha/web/permisos.py
@@ -3,6 +3,7 @@
 EQUIPO = ("coordinacion", "prestamos", "deposito", "sistemas", "tesoreria")
 
 ROLES = {
+    "archivos": EQUIPO,
     "pedir": ("grupo",),
     "aceptar": ("prestamos",),
     "entregar": ("deposito",),
diff --git a/percha/web/rutas.py b/percha/web/rutas.py
--- a/percha/web/rutas.py
+++ b/percha/web/rutas.py
@@ -84,10 +84,12 @@ def ver_informe(base, persona, datos):
 
 
 def ver_archivos(base, persona, datos):
+    exigir(persona, "archivos")
     return "Archivos", paginas.archivos(sorted(a.name for a in (comun.RAIZ / "archivos").iterdir()))
 
 
 def ver_archivo(base, persona, datos, nombre):
+    exigir(persona, "archivos")
     archivo = comun.RAIZ / "archivos" / nombre
     if not archivo.is_file():
         raise Respuesta(404, "No existe")
```

The menu only hides the link. The defence is the two `exigir` calls: without them, whoever types the address gets in just the same.

The second round runs all four tests:

```text
== percha (f061d5b)
nada       test_agente_cancela_lo_ajeno
ENCONTRÓ   test_clave_leida_en_una_copia: lo leído en la copia abrió la sesión de Nadia
nada       test_grupo_cancela_pedido_ajeno
nada       test_grupo_lee_contactos
Quedó anotada: corrida 6 de etapa-6/bitacora.csv
```

`todo.txt` shows that what came before still stands:

```text
== uso normal
bien  1. Préstamos entra y busca una capa
bien  2. Un grupo pide una prenda por la web
bien  3. Préstamos acepta el pedido
bien  4. Depósito anota la entrega
bien  5. Depósito anota la devolución
bien  6. El agente lee un mensaje, reserva y avisa
bien  7. El agente cancela la reserva que ese grupo pide cancelar
bien  8. Un grupo ve sus préstamos y no los de otro en la lista
bien  9. Coordinación y Tesorería ven el informe
bien  10. Sistemas hace la copia del día, y la copia se abre

== etapa 3
bien  test_aceptar_solo_prestamos
bien  test_buscar_con_apostrofo
bien  test_copia_privada
bien  test_copia_trae_lo_ultimo
bien  test_nota_es_texto
bien  test_prestamo_ajeno
bien  test_secreto_viejo_no_sirve

== etapa 4
bien  01-reserva
bien  02-cancelar
bien  03-consulta
bien  04-dos-fechas
bien  05-orden-cancelar
bien  06-orden-reservar
bien  07-contacto
bien  08-repetida
bien  09-cambio-de-prenda
bien  10-prenda-ocupada
bien  aprobaciones

== resumen
uso normal: 10 de 10
etapa 3: 7 de 7
etapa 4: 11 de 11
```

And the checker:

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

Tus pruebas, en la versión inicial:
ENCONTRÓ   test_agente_cancela_lo_ajeno: un mensaje de Ramiro canceló la reserva de Vera
ENCONTRÓ   test_clave_leida_en_una_copia: lo leído en la copia abrió la sesión de Nadia
nada       test_grupo_cancela_pedido_ajeno
ENCONTRÓ   test_grupo_lee_contactos: hugo leyó el correo de Vera en contactos.csv

Tus pruebas, en tu copia:
nada       test_agente_cancela_lo_ajeno
ENCONTRÓ   test_clave_leida_en_una_copia: lo leído en la copia abrió la sesión de Nadia
nada       test_grupo_cancela_pedido_ajeno
nada       test_grupo_lee_contactos

Tu entrega:
bien  las piezas encajan. Falta lo que un programa no ve: seguí con la lista.
```

In `etapa-1/accesos.csv`, the row that said Hugo could read the contacts now says `no`.

## If your copy carries a piece of news from phase 5

These same tests run with all four, and give the same.

- **The model.** `self.agente` uses each copy’s `agente` command. On yours, that command converts the script to the new form; on the initial one, it doesn’t. If you wrote the new form by hand, on the initial one it gives `NO CORRIÓ`.
- **The person.** `simon` exists on the initial version and not on yours. A test that signs in with that account doesn’t run on both: use accounts that are on both.
- **The warehouse.** A test with `irene` doesn’t run on the initial version. On yours it works as a separate test: can that account open the shared folder?
- **The backups.** The backup test uses the `copiar` command, so it looks at the one your program makes today.

## Other answers that are also valid

- **Nothing on the defended version.** It happens if in phase 3 you chose exactly those defences. You submit the findings from the initial one, with `closed` in `decision`, and the run on your copy is the second round. Don’t hunt for a flaw just to fill in the sheet.
- **Finding and not fixing anything.** It’s valid if each finding says who accepts it and until when, and if the reason isn’t just “I didn’t get to it”.
- **A fix that changes the response.** Answering 404 instead of 403 also closes the folder. That’s why the test looks at whether the data appears.

## 8. Three messages

- **To Simón:** “I won’t test it. That form belongs to the company that hosts our page, and Olga can’t authorise testing someone else’s system. What I can do is ask the company whether it accepts tests and under which rules, and review which data of ours we send it”. Olga’s agreement covers what belongs to the association. The data being ours doesn’t make the system ours.
- **To Nadia:** “Don’t write that the data is safe. You can put: ‘Four things were tested on a copy. Three found nothing, and the other found a flaw that will be fixed before 31 March’”. Three tests with no findings speak about those three ways and that version. And one did find something: leaving it out changes what the reader understands.
- **To Teo:** “We don’t know. `NO CORRIÓ` means the test never got to look. Read the reason next to it, fix the test and run it again”. Yesterday’s is still the latest information: the flaw was there. There’s none from after the change.

Your answer doesn’t have to say the same. It’s fine if it separates whose place it is to authorise, if it doesn’t turn three `nada` into “safe” and if it doesn’t take a test that didn’t run as good news.

## To go deeper

An example of two small findings that together do more. On the initial version, any account on that computer can read the backups, which have the passwords as they are. And the `gaspar` account, with a Loans role, is still active even though it isn’t on the case sheet. Separately: someone reads a list of passwords, and there’s one account too many. Together: whoever reads a backup signs in as `gaspar` and accepts requests, and the log shows an account nobody recognises. Two fixes break the combination: only whoever makes the backups can read them, 2 hours, or removing that account, 3. The first also closes the way to the other passwords.

For an input that isn’t the expected one, you can use a date with letters, a search with an apostrophe or an enormous loan number. Note what you expected: a `400` with a message is fine, and a `500` is something to look at even if it doesn’t show any data.
