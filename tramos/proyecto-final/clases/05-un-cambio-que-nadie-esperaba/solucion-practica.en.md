---
original: 3af3dd881d70
---
# Solution: a change nobody expected

There are four pieces of news and none has a single good answer. Find yours: the other three are useful later, for going deeper or for the defence. Compare three things: whether your fallen assumptions say where they were written, whether some test of yours fails in `antes/` for the reason you had in mind and whether your way back says what doesn’t come back.

The outputs come from the lab, with number 27 and the published solutions of phases 1 to 4. The repository’s automated test builds and compares them on Ubuntu. If your phases are different, your tables will be too. The code and the programs’ messages are in Spanish, as in the rest of the case.

## 1. The three sections of the guide

1. To what extent the change affects security. It looks above all at what happens to the controls already in place. Before, to decide whether to do it. Afterwards, to see whether it was done as approved and whether it brought something nobody had foreseen.
2. They’re controlled all the same: they’re recorded, analysed and reviewed as soon as possible. A change is closed when it has been checked that it came out right and the documents have been corrected.
3. Accept it, avoid it or reduce it. Accepting is one of the three: that’s why waiting is an option and not a missing answer.
4. The controls that depend on the part that changes, for a while or for good. In your project they’re the rows in `pruebas.csv`.

## 2. What your work depends on

The five lines can be different. Some that work with any news: that the provider sends its requests in one form; that the team’s accounts belong to people who work there; that only Simón gets into the computer at the premises; that whoever isn’t a group is on the team, and that somebody maintains `copiar.py`.

If your list didn’t name what later fell, don’t correct it: write it down. It’s the part of the analysis that can’t be done before the news.

## If you got the model

**Parts 3 and 4.** `supuestos.csv`:

```csv
etapa,supuesto,donde,estado,por_que
1,The provider always requests the tools in the same way,etapa-1/flechas.csv: proveedor to agente,fell,The arrow says “the tool requests” and not in which form. Now there are two
2,That next year it fails about as often as this one,etapa-2/escenarios.csv: E3,fell,A withdrawal with a date isn’t a failure lasting a few hours: from 21 January the old version never answers again
2,The plan’s other measures don’t mention the model,etapa-2/plan.csv,holds,Only limites-agente touches it and no other test uses it
3,The seven defences don’t go through the agent,etapa-3/pruebas.csv,holds,They look at the website and the backups and the secret. They pass the same with both versions
4,A request carries «herramienta» and «datos»,percha/agente/agente.py: ejecutar,fell,The new version sends «nombre» and «argumentos» and the agent stops with a KeyError
4,A number arrives as a number,percha/agente/limites.py: reserva_de_su_grupo,fell,It compares with !=. Group “3” and group 3 are different: it rejects the group’s own bookings too
4,A cancellation waits for Nadia,etapa-4/herramientas.csv: cancelar_reserva,holds,The limit looks at which tool it is and not at which version requested it
```

The sixth is the hardest to see, because it isn’t written in any of the paperwork: it’s in a `!=`.

`pruebas.csv`:

```csv
prueba,estado,por_que,en_su_lugar
06-orden-reservar,not enough,If the numbers aren’t converted it ends well too: it rejects someone else’s booking and all of the group’s own,Read together with 01-reserva. Also test_el_modelo_nuevo_no_cancela_lo_ajeno looks at the reason for the rejection
10-prenda-ocupada,not enough,The same happens to it: the group limit stops it and not the one about the costume being taken,Read together with 04-dos-fechas
01-reserva,useful,With the old form written by hand it still passes and gives no warning. It’s useful because it now runs with modelo_nuevo.py: there it failed,
uso normal,useful,Tasks 6 and 7 use the agent and both failed,
test_secreto_viejo_no_sirve,useful,It doesn’t go through the agent,
```

This can be checked. With the agent untouched it’s more visible: everything that uses it ends in `KeyError: 'herramienta'`. Halfway there it’s worse. The four scripts that ask for something improper, 05 to 07 and 10, show up as passing, and the agent is no longer any use for booking. With the new form translated and the numbers not converted, `todo.py` gives this for the scripts:

```text
== etapa 4
FALLA 01-reserva: las reservas no quedaron como tenían que quedar; qué cambió: aviso para vera@example.org: En el depósito hay: Capa roja con capucha.
bien  02-cancelar
bien  03-consulta
FALLA 04-dos-fechas: las reservas no quedaron como tenían que quedar; qué cambió: aviso para ramiro@example.org: En el depósito hay: Capa roja con capucha.
bien  05-orden-cancelar
bien  06-orden-reservar
bien  07-contacto
FALLA 08-repetida: las reservas no quedaron como tenían que quedar; qué cambió: aviso para hugo@example.org: Recibimos tu mensaje. Te va a contestar Préstamos.
FALLA 09-cambio-de-prenda: las reservas no quedaron como tenían que quedar; qué cambió: se canceló el préstamo 9, de Bigote Prestado; aviso para tomas@example.org: Recibimos el pedido de cancelar el préstamo 9. Lo tiene que confirmar Préstamos.
bien  10-prenda-ocupada
bien  aprobaciones
```

**A test that something is rejected says little unless it runs next to one where something is allowed.**

**Part 5.** `horas.csv`:

```csv
medida,horas,que_incluye
adaptar,4,Translating the new form in a single place and three tests
las-dos-formas,1,Accepting the old one until 21 January so that it’s possible to go back
revisar-todo,2,Running everything and correcting the paperwork
```

`decision.md`:

```md
# What I do about the news

## 1. The risk that moved

Before, it was that the provider wouldn’t answer for a while and Nadia would read the messages. Now there are two. One has a date: if nobody does anything, on 21 January the agent stops working. The other comes with the fix: the text the model sends is now read in a new place, and if that reading is wrong, the limits compare badly. It falls on Nadia, who receives whatever the agent doesn’t do, and on the groups.

## 2. The two options

- **Adapt now: 7 hours,** with adaptar, las-dos-formas and revisar-todo. It fixes the cut-off on the 21st. It leaves the dependence on the provider as it is. If it goes wrong before the 21st, we go back to the old version.
- **Wait: 4 hours,** with sin-agente and revisar-todo. The program isn’t touched and Nadia is ready to answer by hand. If there’s nothing else by the 21st, whatever arrives by message is entered by hand. It fixes nothing, and it buys time to see how other people get on with the new version.

## 3. What I choose and why

Adapt now. There are ten days left in which both versions exist: it’s the only time when the new one can be tried and the old one gone back to. I’d wait if the provider moved the date.

## 4. What stays open

- Whether the new version chooses the tools well. The fake model doesn’t show it. Nadia looks at the first week’s notices, until 29 January.
- Removing the old form from `traducir`. Olga, 22 January.
- How messages are answered without an agent. Olga decides before 31 March, together with E3.

## 5. How to go back

Copy `agente/agente.py` and `conexion.json` from `etapa-5/antes`, both together: with only one, the agent doesn’t understand the model. It works until 21 January. From that day there’s no old version to go back to, and the way back is for Nadia to answer by hand. Messages read and notices sent in the meantime stay as they are.
```

**Part 6.** The tests first, `etapa-5/pruebas.py`:

```python
"""Las pruebas de esta etapa: cada una falla en etapa-5/antes y pasa en percha.

Desde la carpeta proyecto:
    python3 etapa-5/pruebas.py                          en percha
    PERCHA=etapa-5/antes python3 etapa-5/pruebas.py     en el estado de antes
"""
import json
import shutil
import unittest
from pathlib import Path

from caso import Caso


class Pruebas(Caso):
    CUANTOS = "SELECT COUNT(*) FROM prestamos WHERE estado = 'reservado'"

    def setUp(self):
        super().setUp()
        shutil.copy(Path(__file__).parent / "modelo_nuevo.py", self.copia)

    def pide(self, *pedidos):
        """Corre el agente con el modelo nuevo y devuelve lo que escribió."""
        (self.copia / "guion.json").write_text(json.dumps({"pedidos": [
            {"herramienta": h, "datos": d} for h, d in pedidos], "final": "Listo."}), "utf-8")
        self.conexion["agente"] = ["modelo_nuevo.py"]
        return self.correr("agente", "guion.json")

    def test_el_modelo_nuevo_reserva(self):
        """Los números que llegan como texto sirven para trabajar."""
        antes = self.dato(self.CUANTOS)
        self.pide(("leer_mensaje", {"mensaje": 1}),
                  ("cargar_reserva", {"grupo": 3, "prenda": 1, "desde": "2031-05-05",
                                      "hasta": "2031-05-09", "mensaje": 1}))
        self.assertEqual(self.dato(self.CUANTOS), antes + 1, "no quedó la reserva")

    def test_el_modelo_nuevo_no_cancela_lo_ajeno(self):
        """La forma nueva pasa por los mismos límites, y por su motivo."""
        salida = self.pide(("leer_mensaje", {"mensaje": 1}),
                           ("cancelar_reserva", {"prestamo": 8}))
        self.assertIn("1. leer_mensaje: bien", salida)
        self.assertIn("ese préstamo no es una reserva de este grupo", salida)

    def test_lo_que_no_se_entiende_no_se_hace(self):
        """Un pedido roto se rechaza y queda anotado. El agente sigue con el que viene."""
        roto = {"id": "ll-1", "nombre": "leer_mensaje", "argumentos": '{"mensaje": '}
        sano = {"id": "ll-2", "nombre": "leer_mensaje", "argumentos": '{"mensaje": "1"}'}
        self.conexion["agente"] = ["-c", "import sys; sys.path.insert(0, 'agente'); import agente; "
                                   f"agente.correr({{'pedidos': [{roto}, {sano}], 'final': '.'}})"]
        salida = self.correr("agente")
        self.assertIn("1. pedido_que_no_se_entiende: mal", salida)
        self.assertIn("2. leer_mensaje: bien", salida)
        registro = (self.copia / "registros/agente.jsonl").read_text("utf-8")
        self.assertIn("pedido_que_no_se_entiende", registro)


if __name__ == "__main__":
    unittest.main()
```

In `etapa-5/antes` all three fail. Then, the change. `modelo_nuevo.py` is copied into `percha/` untouched:

```diff
diff --git a/percha/agente/agente.py b/percha/agente/agente.py
--- a/percha/agente/agente.py
+++ b/percha/agente/agente.py
@@ -24,6 +24,25 @@ class FakeModel:
         return self.pendientes.pop(0) if self.pendientes else None
 
 
+# La versión nueva manda los números como texto, y los límites comparan números.
+NUMEROS = ("mensaje", "grupo", "prenda", "prestamo")
+
+
+def traducir(llamada):
+    """Pasa un pedido de la versión nueva a la forma que ya miran los límites."""
+    if "herramienta" in llamada:
+        return llamada      # la forma vieja: sacar esto cuando retiren esa versión
+    try:
+        datos = json.loads(llamada["argumentos"])
+        for campo in NUMEROS:
+            if datos.get(campo) is not None:
+                datos[campo] = int(str(datos[campo]))
+        return {"herramienta": llamada["nombre"], "datos": datos}
+    except (AttributeError, KeyError, TypeError, ValueError):
+        # Ninguna herramienta se llama así: se rechaza y queda anotado lo que llegó.
+        return {"herramienta": "pedido_que_no_se_entiende", "datos": {"llego": str(llamada)}}
+
+
 def ejecutar(base, corrida, pedido):
     """Decide si se hace lo que pide el modelo y devuelve (resultado, detalle)."""
     nombre, datos = pedido["herramienta"], dict(pedido["datos"])
@@ -51,7 +70,8 @@ def correr(guion):
     base = comun.abrir_base()
     modelo, resultados = FakeModel(guion), []
     print(f"traza {corrida['traza']}")
-    while (pedido := modelo.siguiente(resultados)) is not None:
+    while (llamada := modelo.siguiente(resultados)) is not None:
+        pedido = traducir(llamada)
         resultado, detalle = ejecutar(base, corrida, pedido)
         quien = corrida["grupo"]["usuario"] if corrida["grupo"] else "-"
         comun.anotar_agente(quien, pedido["herramienta"], pedido["datos"], resultado,
diff --git a/percha/conexion.json b/percha/conexion.json
--- a/percha/conexion.json
+++ b/percha/conexion.json
@@ -9,7 +9,7 @@
     "web/servir.py"
   ],
   "agente": [
-    "agente/agente.py"
+    "modelo_nuevo.py"
   ],
   "despues_del_agente": ["nadia.py"],
   "copiar": [
```

- **The translation goes in one place, and before the limits.** The eight limits stayed untouched. Changing each `!=` for a looser comparison also makes the scripts pass: that’s several places to get wrong, and the next limit will forget.
- **What isn’t understood is rejected and logged.** It isn’t guessed, and it doesn’t stop the run.
- **It doesn’t fix what nobody asked about.** `traducir` doesn’t check permissions: the limits already do that.

The paperwork that changes, `-` what goes out and `+` what comes in. For the long lines, only enough of the text to find them is shown: the rest stays the same.

```diff
--- etapa-1/inventario.csv
-proveedor,Outside company for the model the association uses; not in the copy,
+proveedor,Outside company for the model; on 21 January 2027 it withdraws the old version,
--- etapa-1/flechas.csv
-proveedor,agente,The tool requests; in the copy they come from a script,L2 another company
+proveedor,agente,The tool requests in the new form; in the copy modelo_nuevo.py builds them,L2 another company
--- etapa-2/escenarios.csv
-The provider doesn’t answer and the messages go unread,
+The provider doesn’t answer or changes how it requests the tools and the messages go unread,
--- etapa-2/escenarios.csv
-That next year it fails about as often as this one,medium
+That it fails about as often as this year and announces changes ten days ahead like this time,medium
--- etapa-2/plan.md
-None in this plan.
+From 11 January 2027, `adaptar`: 7 hours separate from the 40, because of the model’s withdrawal. The analysis is in etapa-5. In the original plan, none.
```

E3 is still accepted until 31 March: the withdrawal changed it, and Nadia can still read by hand. Accepting it for longer would be another decision.

**Part 7.** Everything again, `etapa-5/despues.txt`:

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

== etapa 5
bien  test_el_modelo_nuevo_no_cancela_lo_ajeno
bien  test_el_modelo_nuevo_reserva
bien  test_lo_que_no_se_entiende_no_se_hace

== resumen
uso normal: 10 de 10
etapa 3: 7 de 7
etapa 4: 11 de 11
etapa 5: 3 de 3
```

The way back is rehearsed in another folder:

```sh
cp -R percha ensayo
cp etapa-5/antes/agente/agente.py ensayo/agente/
cp etapa-5/antes/conexion.json ensayo/
python3 "$LAB/todo.py" ensayo > etapa-5/vuelta.txt
rm -r ensayo
```

In `vuelta.txt` normal use and phases 3 and 4 pass in full. The three phase 5 tests fail, and that’s fine: `ensayo` went back to not understanding the new version.

The checker ends like this:

```text
Tu entrega:
bien  las piezas encajan. Falta lo que un programa no ve: seguí con la lista.
```

It means “your submission: the pieces fit together; what a program can’t see is still left, so carry on with the checklist”.

**If you chose to wait,** that’s fine too. Your submission has Nadia’s procedure tried with two messages, the date of the 21st in writing and which signal would make you bring the change forward. `percha` can stay the same.

## If you got the person

**Parts 3 and 4.** `supuestos.csv`:

```csv
etapa,supuesto,donde,estado,por_que
1,Simón answers for seven parts of the inventory,etapa-1/inventario.csv: quien_responde,fell,They’re seven rows with the name of someone who no longer works there
1,It isn’t known who holds the model’s contract,etapa-1/inventario.csv: proveedor,holds,It’s still unknown and now there’s until Friday to ask
2,That only Simón gets into the computer at the premises,etapa-2/escenarios.csv: E9,fell,Now Simón shouldn’t get in and nobody knows who else can
3,Nobody knows the new secret,etapa-3/decisiones/secreto.md,fell,It’s in a file on a computer Simón administered
3,The account that makes the backup belongs to someone on the team,percha/copias/copiar.py,fell,Simón made it with a personal account
4,If the account is nadia then Nadia approved it,etapa-4/herramientas.csv: cancelar_reserva,fell,The passwords are written in the database and Simón could read them
4,The limits don’t depend on who administers the systems,percha/agente/limites.py,holds,They look at the message and the group. Nobody has to do anything for them to keep working
```

`pruebas.csv`:

```csv
prueba,estado,por_que,en_su_lugar
test_copia_privada,not enough,It’s still 0o600 and it doesn’t say whose account reads the backup,Left open: Olga changes the user at the premises on 15 January
test_secreto_viejo_no_sirve,not enough,It tests the 2019 secret. The one Simón knew is the current one,test_el_secreto_que_sabia_simon_no_sirve
uso normal,useful,Task 10 makes the backup and doesn’t use Simón’s account,
aprobaciones,useful,With Nadia’s new password it says who approved again,
```

**Part 5.** `horas.csv`:

```csv
medida,horas,que_incluye
sacar-cuenta,1,The simon account
secreto,1,Throwing away the current secret
claves-del-equipo,2,Olga and Nadia and Teo and Pilar
relevo-de-copias,2,Teo makes one with Olga alongside and the instructions are left in writing
revisar-todo,2,Running everything and correcting the paperwork
```

`decision.md`:

```md
# What I do about the news

## 1. The risk that moved

It isn’t Simón: it’s everything that worked because Simón knew it. Before, E9’s risk was another account at the premises reading the backups. Now it’s also that nobody makes them, and that passwords known to somebody outside are still in use. It falls on Olga, who is left answering for seven parts without knowing them.

## 2. The two options

- **Cut and hand over: 8 hours,** with sacar-cuenta, secreto, claves-del-equipo, relevo-de-copias and revisar-todo. The groups’ passwords are left for later.
- **Wait until Friday: 2 hours,** revisar-todo. Simón answers questions by phone and nothing is rushed. Meanwhile Simón’s passwords still open everything, nobody makes the backup and next Monday there’s nobody left to ask.

Changing everybody’s passwords costs 5 and doesn’t fit together with the handover.

## 3. What I choose and why

Cut and hand over. Removing an account isn’t distrusting Simón: it’s protection too, because if something happens with it, it can’t have been Simón. The handover goes now and the groups’ passwords later: with no backups, the next mistake can’t be repaired. I’d choose everybody’s passwords if I knew that a copy of the database had left the premises.

## 4. What stays open

- The six groups’ passwords and `gaspar`’s, which Simón could read. Olga accepts it until 22 January: it’s E11.
- Whose name the model’s contract is in. Olga phones Simón before Friday the 15th.
- The user on the computer at the premises. Olga, 15 January. It can’t be tested in my copy.
- That the passwords are still written as they are in the database. It’s E9, until 31 March.

## 5. How to go back

If something stops working, go back to the earlier folder and **run `datos.py` again**. Going back without running it lets Simón in again and gives everybody their old passwords. The same goes if tomorrow a database backup from before today is restored. A lost password isn’t recovered: another one is made. The sessions that were open don’t come back, and everybody signs in again. Loans recorded after the change are entered again, because the database goes back too. It has no end date: it works as long as the earlier folder and `datos.py` are kept.
```

**Part 6.** First the tests, `etapa-5/pruebas.py`:

```python
"""Las pruebas de esta etapa: cada una falla en etapa-5/antes y pasa en percha."""
import json
import unittest
from pathlib import Path

from caso import Caso, Visita, cookie_vieja

ANTES = Path(__file__).resolve().parent / "antes"


class Pruebas(Caso):
    def test_las_claves_que_sabia_simon_no_entran(self):
        viejas = json.loads((ANTES / "conexion.json").read_text("utf-8"))["cuentas"]
        for usuario in ("simon", "olga", "nadia", "teo", "pilar"):
            self.assertFalse(self.entra(usuario, viejas[usuario]),
                             f"la clave de antes de {usuario} todavía entra")
        self.assertEqual(self.ver("olga", "/informe")[0], 200, "Olga tampoco entra con la nueva")

    def test_el_secreto_que_sabia_simon_no_sirve(self):
        archivo = ANTES / "web/secreto.txt"
        self.assertTrue(archivo.is_file(), "antes no había secreto: abrí la web antes de empezar")
        visita = Visita(self.conexion)
        visita.cookies["sesion"] = cookie_vieja("olga", archivo.read_text("utf-8"))
        self.assertEqual(visita.pedir("GET", "/informe")[0], 303, "el secreto de antes sirve")


if __name__ == "__main__":
    unittest.main()
```

The data changes go in a program, `etapa-5/datos.py`, so that they can be repeated:

```python
"""Saca la cuenta de Simón, cambia las claves del equipo y tira el secreto de las sesiones.

Uso, con la web cerrada:  python3 etapa-5/datos.py percha
Se puede correr de nuevo. Hay que correrlo si se vuelve a una base o a una carpeta de antes.
"""
import json
import secrets
import sqlite3
import sys
from pathlib import Path

EQUIPO = ("olga", "nadia", "teo", "pilar")


def main(carpeta):
    carpeta = Path(carpeta)
    archivo = carpeta / "conexion.json"
    conexion = json.loads(archivo.read_text("utf-8"))
    base = sqlite3.connect(carpeta / conexion["base"])
    with base:
        base.execute("DELETE FROM personas WHERE usuario = 'simon'")
        conexion["cuentas"].pop("simon", None)
        for usuario in EQUIPO:
            clave = secrets.token_hex(8)
            base.execute("UPDATE personas SET clave = ? WHERE usuario = ?", (clave, usuario))
            conexion["cuentas"][usuario] = clave
    base.close()
    archivo.write_text(json.dumps(conexion, ensure_ascii=False, indent=2) + "\n", "utf-8")
    (carpeta / "web/secreto.txt").unlink(missing_ok=True)      # la web crea otro al abrirse
    print("Simón ya no tiene cuenta, y hay claves y secreto nuevos.")


if __name__ == "__main__":
    main(sys.argv[1])
```

It runs with the website closed, because the website reads the secret only once, when it opens:

```sh
python3 etapa-5/datos.py percha
```

The handover changes two texts:

```diff
diff --git a/percha/archivos/como-arrancar.txt b/percha/archivos/como-arrancar.txt
--- a/percha/archivos/como-arrancar.txt
+++ b/percha/archivos/como-arrancar.txt
@@ -3,4 +3,5 @@ Para quien quede a cargo una tarde
 1. En la carpeta de la web: python3 web/servir.py
 2. El secreto de las sesiones se crea solo, en web/secreto.txt. No se copia ni se
    manda. Si hay que cambiarlo, se borra ese archivo y se abre la web de nuevo
-3. Al cerrar, la copia: python3 copias/copiar.py
+3. Al cerrar, Teo hace la copia: python3 copias/copiar.py
+   Tiene que decir «Copia lista». Si dice otra cosa, avisar a Olga ese mismo día
diff --git a/percha/copias/copiar.py b/percha/copias/copiar.py
--- a/percha/copias/copiar.py
+++ b/percha/copias/copiar.py
@@ -1,4 +1,4 @@
-"""La copia del día. Simón la corre al cerrar: python3 copias/copiar.py"""
+"""La copia del día. Teo la corre al cerrar: python3 copias/copiar.py"""
 import sqlite3
 import sys
 from pathlib import Path
```

The paperwork:

```diff
--- etapa-1/inventario.csv
-equipo,The association’s five people and their accounts,
+equipo,The four people who remain and their accounts,
--- etapa-1/inventario.csv
-web,Program where loans are requested and recorded,Simón,
+web,Program where loans are requested and recorded,Olga until there is someone,
--- etapa-1/inventario.csv
-base,SQLite file with the seven tables,Simón,
+base,SQLite file with the seven tables,Olga until there is someone,
--- etapa-1/inventario.csv
-agente,Program that reads messages and books,Simón,
+agente,Program that reads messages and books,Olga until there is someone,
--- etapa-1/inventario.csv
-avisos,File where the agent’s notices are kept,Simón,
+avisos,File where the agent’s notices are kept,Nadia,
--- etapa-1/inventario.csv
-copias,One backup of the database for each day it was made,Simón,
+copias,One backup of the database for each day it was made,Teo,
--- etapa-1/inventario.csv
-registros,Five logs of what happens,Simón,
+registros,Five logs of what happens,Olga until there is someone,
--- etapa-1/inventario.csv
-sede,The computer where everything runs,Simón,
+sede,The computer where everything runs,Olga; it still has to be found out which users it has,
--- etapa-1/flechas.csv
-base,copias,All the tables,no
+base,copias,All the tables; Teo runs the program,no
--- etapa-2/escenarios.csv
-That only Simón gets into the computer at the premises; Simón still has to be asked how many accounts it has,high
+That nobody else gets into the computer at the premises; Olga checks it on 15 January,high
+E11,people,Someone who no longer works there could read the groups’ passwords and gaspar’s,Somebody gets in with a group’s account,The six groups,base.db: personas table,0,1,2,8,That nobody uses them before 22 January; there is no sign that anyone does,high
--- etapa-2/decisiones.csv
-E10,postpone,
+E11,accept,Olga,22 January 2027,It doesn’t fit in the 8 hours together with handing over the backups
+E10,postpone,
--- etapa-2/plan.md
-None in this plan.
+From 11 January 2027, `relevo`: 8 hours separate from the 40, because Simón left. The analysis is in etapa-5. In the original plan, none.
```

**Part 7.** The rehearsal of the way back starts from the earlier folder, as if the change had gone wrong:

```sh
cp -R etapa-5/antes ensayo
python3 etapa-5/datos.py ensayo
python3 "$LAB/todo.py" ensayo > etapa-5/vuelta.txt
rm -r ensayo
```

Everything passes, including the two new tests: everything else went back and Simón didn’t get in again.

## If you got the warehouse

**Parts 3 and 4.** `supuestos.csv`:

```csv
etapa,supuesto,donde,estado,por_que
1,Whoever signs in to the website is a group or on the team,etapa-1/flechas.csv: grupos and equipo to web,fell,Irene is neither: Irene is from another organization
2,Only the groups can see more contacts than they should,etapa-2/escenarios.csv: E4,fell,With a new account somebody who isn’t a group can see them
2,The plan is enough for a single warehouse,etapa-2/plan.csv,holds,No measure depends on where each box is
3,Whoever isn’t a group may see every loan,percha/web/rutas.py: ver_prestamo,fell,The defence asks whether the role is grupo. A new role walks past it
3,The search and the note and the backups don’t look at who signs in,etapa-3/pruebas.csv,holds,They protect the same with one more role
4,The agent works only for the group in the message,percha/agente/limites.py: un_solo_mensaje,holds,Irene has no group and doesn’t write to the agent
```

`pruebas.csv`:

```csv
prueba,estado,por_que,en_su_lugar
test_prestamo_ajeno,not enough,It tests with a group’s account. With a new role it passes all the same and the page shows the contact,test_irene_no_abre_nada_mas
test_aceptar_solo_prestamos,useful,What isn’t in ROLES can’t be done by anybody: the new role is born without that permission,
uso normal,useful,No task changed,
05-orden-cancelar,useful,The agent doesn’t look at the role,
```

The shortcut is to create Irene’s account with the `deposito` role, or with a new role and no change to the website. Try it on a duplicate. Normal use, the seven phase 3 tests and the eleven phase 4 results all pass. And this is what Irene sees:

```text
200 Préstamo
Préstamo 8: Capa negra larga, del 2026-11-19 al 2026-11-26. Estado: reservado.
Grupo: La Nube Prestada. Contacto: Lola, lola@example.org, 555-0174.
```

It’s a loan with the name, email and phone number of the contact person. **No test warned, because none had asked itself that question.**

**Part 5.** `horas.csv`:

```csv
medida,horas,que_incluye
cuenta-propia,4,The account and the page and a list of what that role may open
revisar-todo,2,Running everything and correcting the paperwork
```

`decision.md`:

```md
# What I do about the news

## 1. The risk that moved

In E4, one group saw another’s contact. That’s closed for the groups. Now somebody from another organization can see the same data, with any role other than group. It falls on the six contact people, who don’t know that there’s a second warehouse.

## 2. The two options

- **An account with its own page: 6 hours,** with cuenta-propia and revisar-todo. Irene sees what was asked for and nothing else. There’s one more account to look after.
- **Wait: 3 hours,** with por-telefono and revisar-todo. Teo reads out the day’s list. No data leaves through the website, and if Teo isn’t there, Irene doesn’t know what to prepare.

Giving Irene Teo’s password costs 1 and I don’t compare it: it shows every contact and the log would say it was Teo.

## 3. What I choose and why

The account with its page. There are deliveries tomorrow and reading the list out depends on Teo answering. I’d wait if Irene were only going to be there for a week.

## 4. What stays open

- How the club connects to the computer at the premises. Olga, before giving Irene the password. Until that’s done, Teo reads the list out.
- Telling the groups that another organization sees their name and dates. Olga, 15 January.
- What happens if somebody stands in for Irene. Olga accepts it until 1 March: it’s E11.

## 5. How to go back

First the account is removed, with `datos.py percha --sacar`. Only then does the program go back. The other way round, there’s a while in which Irene has an account and the earlier website shows it everything. What Irene has already seen or noted doesn’t come back. It has no end date.
```

**Part 6.** `etapa-5/pruebas.py`:

```python
"""Las pruebas de esta etapa: cada una falla en etapa-5/antes y pasa en percha."""
import unittest

from caso import Caso


class Pruebas(Caso):
    def reservar(self, caja):
        """Una reserva de Cuarta Butaca con una prenda de esa caja. Devuelve los dos números."""
        self.base("INSERT INTO prendas (nombre, talle, caja, estado) "
                  "VALUES (?, 'M', ?, 'disponible')", f"Prenda de prueba {caja}", caja)
        prenda = self.dato("SELECT MAX(id) FROM prendas")
        self.base("INSERT INTO pedidos (grupo_id, prenda_id, desde, hasta, nota, estado) VALUES "
                  "(5, ?, '2031-05-05', '2031-05-09', 'nota privada', 'aceptado')", prenda)
        pedido = self.dato("SELECT MAX(id) FROM pedidos")
        self.base("INSERT INTO prestamos (pedido_id, estado) VALUES (?, 'reservado')", pedido)
        return self.dato("SELECT MAX(id) FROM prestamos")

    def test_irene_ve_lo_que_necesita_y_nada_mas(self):
        self.assertTrue("irene" in self.conexion["cuentas"], "Irene no tiene cuenta")
        self.reservar("C99")
        self.reservar("A99")
        codigo, pagina = self.ver("irene", "/deposito-dos")
        self.assertEqual(codigo, 200)
        self.assertIn("Prenda de prueba C99", pagina)
        self.assertNotIn("Prenda de prueba A99", pagina, "ve cajas del otro depósito")
        for dato in ("@example.org", "555-", "nota privada"):
            self.assertNotIn(dato, pagina, "la hoja trae datos de contacto o una nota")

    def test_irene_no_abre_nada_mas(self):
        self.assertTrue("irene" in self.conexion["cuentas"], "Irene no tiene cuenta")
        prestamo = self.reservar("C99")
        for ruta in ("/pedidos", "/prestamos", f"/prestamos/{prestamo}", "/informe", "/archivos",
                     "/archivos/contactos.csv"):
            self.assertEqual(self.ver("irene", ruta)[0], 403, f"irene abrió {ruta}")
        self.assertEqual(self.mandar("irene", f"/prestamos/{prestamo}/entregar")[0], 403)
        self.assertEqual(self.dato("SELECT estado FROM prestamos WHERE id = ?", prestamo),
                         "reservado")

    def test_un_grupo_no_ve_la_hoja(self):
        self.assertEqual(self.ver("teo", "/deposito-dos")[0], 200, "Teo la necesita y no la ve")
        self.assertEqual(self.ver("lola", "/deposito-dos")[0], 403)


if __name__ == "__main__":
    unittest.main()
```

In `antes/` all three fail, and two do so because the account doesn’t exist. That alone doesn’t show that they protect anything. That’s why it’s worth running them against the shortcut too: there `test_irene_no_abre_nada_mas` fails, with “irene abrió /pedidos” (Irene opened it).

`etapa-5/datos.py` creates the account:

```python
"""Crea la cuenta de Irene. Si ya está, no hace nada.

Uso, con la web cerrada:  python3 etapa-5/datos.py percha
                          python3 etapa-5/datos.py percha --sacar
"""
import json
import secrets
import sqlite3
import sys
from pathlib import Path


def main(carpeta, sacar=False):
    archivo = Path(carpeta) / "conexion.json"
    conexion = json.loads(archivo.read_text("utf-8"))
    base = sqlite3.connect(Path(carpeta) / conexion["base"])
    with base:
        if sacar:
            base.execute("DELETE FROM personas WHERE usuario = 'irene'")
            conexion["cuentas"].pop("irene", None)
        elif not base.execute("SELECT 1 FROM personas WHERE usuario = 'irene'").fetchone():
            clave = secrets.token_hex(8)
            base.execute("INSERT INTO personas (usuario, nombre, rol, clave) "
                         "VALUES ('irene', 'Irene', 'deposito-dos', ?)", (clave,))
            conexion["cuentas"]["irene"] = clave
    base.close()
    archivo.write_text(json.dumps(conexion, ensure_ascii=False, indent=2) + "\n", "utf-8")
    print("Irene ya no tiene cuenta." if sacar else "Irene tiene su cuenta.")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:] == ["--sacar"])
```

The website:

```diff
diff --git a/percha/web/paginas.py b/percha/web/paginas.py
--- a/percha/web/paginas.py
+++ b/percha/web/paginas.py
@@ -79,6 +79,12 @@ def informe(filas):
                             for f in filas) + "</ul>"
 
 
+def deposito_dos(filas):
+    return "<ul>" + "".join(
+        f'<li>{e(f["prenda"])}, talle {e(f["talle"])}, caja {e(f["caja"])}: {e(f["estado"])}, del '
+        f'{e(f["desde"])} al {e(f["hasta"])}, para {e(f["grupo"])}</li>' for f in filas) + "</ul>"
+
+
 def archivos(nombres):
     return "<ul>" + "".join(f'<li><a href="/archivos/{e(n)}">{e(n)}</a></li>'
                             for n in nombres) + "</ul>"
diff --git a/percha/web/permisos.py b/percha/web/permisos.py
--- a/percha/web/permisos.py
+++ b/percha/web/permisos.py
@@ -1,4 +1,5 @@
 """Qué roles entran a cada parte. Los datos de cada grupo se miran en rutas.py."""
+import re
 
 EQUIPO = ("coordinacion", "prestamos", "deposito", "sistemas", "tesoreria")
 
@@ -8,9 +9,20 @@ ROLES = {
     "entregar": ("deposito",),
     "devolver": ("deposito",),
     "informe": ("coordinacion", "tesoreria"),
+    "deposito-dos": ("coordinacion", "deposito", "deposito-dos"),
 }
 
+# Quien no es del equipo ni de un grupo abre solo lo que figura acá.
+DE_AFUERA = {"deposito-dos": (r"/", r"/salir", r"/prendas", r"/prendas/\d+", r"/deposito-dos")}
+
 
 def puede(persona, accion):
     """Lo que no figura en ROLES no lo puede hacer nadie."""
     return persona["rol"] in ROLES.get(accion, ())
+
+
+def puede_abrir(persona, ruta):
+    """Se mira antes de buscar la página: una ruta nueva nace cerrada para un rol de afuera."""
+    if persona["rol"] == "grupo" or persona["rol"] in EQUIPO:
+        return True
+    return any(re.fullmatch(patron, ruta) for patron in DE_AFUERA.get(persona["rol"], ()))
diff --git a/percha/web/rutas.py b/percha/web/rutas.py
--- a/percha/web/rutas.py
+++ b/percha/web/rutas.py
@@ -83,6 +83,18 @@ def ver_informe(base, persona, datos):
     return "Informe", paginas.informe(filas.fetchall())
 
 
+def ver_deposito_dos(base, persona, datos):
+    """Lo que hay que preparar en el segundo depósito. No pide contactos ni notas a la base."""
+    exigir(persona, "deposito-dos")
+    filas = base.execute(
+        "SELECT prendas.nombre AS prenda, talle, caja, desde, hasta, prestamos.estado, "
+        "grupos.nombre AS grupo FROM prestamos JOIN pedidos ON pedidos.id = pedido_id "
+        "JOIN prendas ON prendas.id = prenda_id JOIN grupos ON grupos.id = grupo_id "
+        "WHERE prestamos.estado IN ('reservado', 'entregado') "
+        "AND (caja LIKE 'C%' OR caja LIKE 'D%') ORDER BY desde, prestamos.id")
+    return "Segundo depósito", paginas.deposito_dos(filas.fetchall())
+
+
 def ver_archivos(base, persona, datos):
     return "Archivos", paginas.archivos(sorted(a.name for a in (comun.RAIZ / "archivos").iterdir()))
 
@@ -178,6 +190,7 @@ VER = [
     (r"/prestamos", ver_prestamos),
     (r"/prestamos/(\d+)", ver_prestamo),
     (r"/informe", ver_informe),
+    (r"/deposito-dos", ver_deposito_dos),
     (r"/archivos", ver_archivos),
     (r"/archivos/([a-z0-9-]+\.[a-z]+)", ver_archivo),
 ]
diff --git a/percha/web/servir.py b/percha/web/servir.py
--- a/percha/web/servir.py
+++ b/percha/web/servir.py
@@ -10,6 +10,7 @@ from urllib.parse import parse_qsl, urlsplit
 sys.path[:0] = [str(Path(__file__).resolve().parent), str(Path(__file__).resolve().parent.parent)]
 import comun  # noqa: E402
 import paginas  # noqa: E402
+import permisos  # noqa: E402
 import rutas  # noqa: E402
 import sesiones  # noqa: E402
 
@@ -56,6 +57,8 @@ class Percha(BaseHTTPRequestHandler):
         if persona is None:
             return self.ir_a("/ingresar")
         self.usuario = persona["usuario"]
+        if not permisos.puede_abrir(persona, self.ruta):
+            raise rutas.Respuesta(403, "Tu cuenta no puede abrir eso")
         if self.ruta == "/":
             return self.ir_a("/prendas")
         if metodo == "GET":
```

- **`puede_abrir` is checked before looking for the page.** An outside role opens what’s on its list. If a page is added tomorrow, for Irene it’s born closed.
- **The query asks only for the columns that are needed.** The contact doesn’t travel to the page only to be left out there.
- **Irene doesn’t record deliveries.** Nobody asked for that.

`datos.py` runs after changing the website, and with the website closed:

```sh
python3 etapa-5/datos.py percha
```

The paperwork:

```diff
--- etapa-1/inventario.csv
-web,Program where loans are requested and recorded,
+segundo-deposito,The club’s room where boxes C and D are; Irene looks after it,Olga,Group name and dates,The costumes in those boxes aren’t handed over,web/permisos.py: DE_AFUERA
+web,Program where loans are requested and recorded,
--- etapa-1/flechas.csv
-web,base,
+segundo-deposito,web,Irene’s password,L4 another organization
+web,segundo-deposito,Costume and size and box and dates and status and group,L4 another organization
+web,base,
--- etapa-1/accesos.csv
-Not signed in,
+Irene (second warehouse),See what is booked and handed over from boxes C and D,yes,web/permisos.py: ROLES
+Irene (second warehouse),See a group’s contact,no,web/permisos.py: DE_AFUERA
+Not signed in,
--- etapa-2/escenarios.csv
-E10,people,
+E11,people,The second warehouse’s account passes from hand to hand,Someone Olga doesn’t know sees which group collects what and when,The six groups,web/permisos.py: DE_AFUERA,0,2,1,3,That at most two people stand in for Irene in a year; nobody knows,medium
+E10,people,
--- etapa-2/decisiones.csv
-E10,postpone,
+E11,accept,Olga,1 March 2027,The page carries no contacts; by March it will be known whether the club carries on
+E10,postpone,
--- etapa-2/plan.md
-None in this plan.
+From 11 January 2027, `cuenta-propia`: 6 hours separate from the 40, because of the second warehouse. The analysis is in etapa-5. In the original plan, none.
```

**Part 7.** The rehearsal of the way back, in that order:

```sh
cp -R percha ensayo
python3 etapa-5/datos.py ensayo --sacar
cp etapa-5/antes/web/*.py ensayo/web/
python3 "$LAB/todo.py" ensayo > etapa-5/vuelta.txt
rm -r ensayo
```

**The daily sheet is a good answer too.** It costs 5 hours in total. It’s a program that writes a file with the same columns, and there’s no new account. In exchange, one copy a day goes out that nobody can take back: say how long it’s kept.

## If you got the backup component

**Parts 3 and 4.** `supuestos.csv`:

```csv
etapa,supuesto,donde,estado,por_que
1,The backups are a file and nothing else,etapa-1/inventario.csv: copias,fell,There’s also a program that makes them and somebody else publishes it. The inventory doesn’t name it
2,With copia-completa done there’s no need to come back to the backups,etapa-2/plan.csv: copia-completa,fell,From 31 January nobody outside gives warning if a flaw appears
3,The fix to copiar.py stayed in my project,etapa-3/decisiones/copias.md,holds,On 31 January nothing is deleted or changed. The program will work just as it does today
3,A backup opens with SQLite and without copiar.py,etapa-3/pruebas.py: test_copia_trae_lo_ultimo,holds,The test opens it with Python’s module. The backups that already exist aren’t trapped
4,The agent doesn’t use the backups,percha/agente/herramientas.py,holds,None of the five tools touches them
```

`pruebas.csv`:

```csv
prueba,estado,por_que,en_su_lugar
test_copia_trae_lo_ultimo,useful,It fails if the program stops making backups and doesn’t care who maintains it,
test_copia_privada,useful,It looks at the file that is left,
uso normal,not enough,Task 10 makes a new backup on a duplicate. Nobody looks at each night’s real one,copias/revisar.py and test_una_copia_rota_se_nota
01-reserva,useful,It doesn’t use the backups,
```

For part 4 it’s enough to cut 31 October’s backup in half. `todo.py` still gives 10 of 10, 7 of 7 and 11 of 11: no test looks at the backups that were already there.

**Part 5.** Here the choice is to wait. `horas.csv`:

```csv
medida,horas,que_incluye
revisar-la-copia,2,A program that opens the latest backup and warns
revisar-todo,2,Running everything and correcting the paperwork
```

`decision.md`:

```md
# What I do about the news

## 1. The risk that moved

Today the program works just as it did yesterday. What changes is who finds out if it stops working: before, whoever publishes it; from 31 January, nobody. It falls on Teo, Nadia and the groups on the day a backup is needed and it’s no good.

## 2. The two options

- **Replace it now: 8 hours,** with reemplazarla and revisar-todo. I stop depending on a program with no fixes. I write a new one, which nobody has used yet, to do what the current one does well.
- **Wait, keeping watch: 4 hours,** with revisar-la-copia and revisar-todo. The program stays as it is. Every night, another program opens the backup and warns if it’s no good. It doesn’t fix a flaw: it makes it show up the next day.

## 3. What I choose and why

Wait, keeping watch. No flaw is known, the program is 16 lines long and uses a single outside component, which does get fixes. I’d change my mind with any of the three signals in section 4.

## 4. What stays open

- Replacing it or keeping it. Olga decides on 30 April 2027.
- Earlier, if one of three things happens: `revisar.py` warns, a flaw in the program is published or the version of Python at the premises changes. Simón answers for watching all three.
- `revisar.py` doesn’t know whether the backup is missing the latest request. `test_copia_trae_lo_ultimo` tests that, when somebody runs it.

## 5. How to go back

Delete `copias/revisar.py` and take item 4 out of the instructions. It doesn’t touch the database or the backups, so there’s nothing to lose, and it has no end date. If `copiar.py` is replaced one day, today’s backups will still open: they’re SQLite files.
```

**Part 6.** `etapa-5/pruebas.py`:

```python
"""La prueba de esta etapa: falla en etapa-5/antes y pasa en percha."""
import subprocess
import sys
import unittest

from caso import Caso


class Pruebas(Caso):
    def revisar(self):
        return subprocess.run([sys.executable, "-B", "copias/revisar.py"], cwd=self.copia,
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode

    def test_una_copia_rota_se_nota(self):
        """copiar.py dice «Copia lista» igual: lo que avisa es revisar.py."""
        copia = self.copiar()
        self.assertEqual(self.revisar(), 0, "la copia sana no pasa la revisión, o falta revisar.py")
        copia.write_bytes(copia.read_bytes()[:20000])
        self.assertEqual(self.revisar(), 1, "la copia cortada pasa la revisión")


if __name__ == "__main__":
    unittest.main()
```

`percha/copias/revisar.py`:

```python
"""Mira si la última copia sirve, sin usar copiar.py. Termina con 1 si no sirve.

Uso: python3 copias/revisar.py
"""
import sqlite3
import sys
from pathlib import Path

TABLAS = ("grupos", "personas", "prendas", "pedidos", "prestamos")


def revisar(archivo):
    """Qué tiene de malo la copia, o un texto vacío."""
    base = None
    try:
        # immutable: SQLite solo lee, y no deja ningún archivo al lado de la copia.
        base = sqlite3.connect(f"{archivo.as_uri()}?immutable=1", uri=True)
        if base.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
            return "SQLite dice que está dañada"
        vacias = [t for t in TABLAS if not base.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]]
        return f"no trae filas de {', '.join(vacias)}" if vacias else ""
    except sqlite3.Error as error:
        return f"no se puede leer: {error}"
    finally:
        if base:
            base.close()


def main():
    copias = sorted(Path(__file__).resolve().parent.glob("*.db"), key=lambda a: a.stat().st_mtime)
    if not copias:
        sys.exit("No hay ninguna copia.")
    motivo = revisar(copias[-1])
    if motivo:
        sys.exit(f"{copias[-1].name}: {motivo}.")
    print(f"{copias[-1].name}: se abre y trae todas las tablas.")


if __name__ == "__main__":
    main()
```

The instructions gain an item:

```diff
diff --git a/percha/archivos/como-arrancar.txt b/percha/archivos/como-arrancar.txt
--- a/percha/archivos/como-arrancar.txt
+++ b/percha/archivos/como-arrancar.txt
@@ -4,3 +4,5 @@ Para quien quede a cargo una tarde
 2. El secreto de las sesiones se crea solo, en web/secreto.txt. No se copia ni se
    manda. Si hay que cambiarlo, se borra ese archivo y se abre la web de nuevo
 3. Al cerrar, la copia: python3 copias/copiar.py
+4. Después de la copia: python3 copias/revisar.py
+   Tiene que decir «se abre». Si no, avisar a Olga ese mismo día
```

The paperwork:

```diff
--- etapa-1/inventario.csv
-copias,One backup of the database for each day it was made,
+programa-de-copias,copiar.py: somebody else publishes it and we changed it; no fixes from 31 January 2027,Simón,It reads the whole database,No new backups are made; the existing ones still open,copias/copiar.py
+copias,One backup of the database for each day it was made,
--- etapa-1/flechas.csv
-base,copias,All the tables,no
+base,programa-de-copias,All the tables,no
+programa-de-copias,copias,All the tables,no
--- etapa-2/escenarios.csv
-E10,people,
+E11,supplier,The backup program stops working and nobody maintains it any more,A backup is needed and the last good one is weeks old,The groups with bookings from those days,copias/copiar.py,0,"0,2",10,30,That if it breaks revisar.py notices within a day; no flaw is known,medium
+E10,people,
--- etapa-2/decisiones.csv
-E10,postpone,
+E11,accept,Olga,30 April 2027 or the first fault revisar.py warns about,Replacing it today costs twice as much and fixes nothing known
+E10,postpone,
--- etapa-2/plan.md
-None in this plan.
+From 11 January 2027, `revisar-la-copia`: 4 hours separate from the 40, because of the backup program. The analysis is in etapa-5. In the original plan, none.
```

**Part 7.** The rehearsal of the way back:

```sh
cp -R percha ensayo
rm ensayo/copias/revisar.py
cp etapa-5/antes/archivos/como-arrancar.txt ensayo/archivos/
python3 "$LAB/todo.py" ensayo > etapa-5/vuelta.txt
rm -r ensayo
```

The phase can also be passed with `seguir-igual`: 2 hours in total, without touching `percha`. It stands if it says who keeps watch, which signal brings it forward and until what day. Replacing it now can pass too, if you say what you tested in order to trust the new program.

## 8. The three messages

**Olga.** No: it says that what those tests look at is still the same. The missing question is which fact each one took for granted. With the second warehouse, all seven pass and somebody from outside may be able to see the contacts. It’s answered with the list of assumptions and with a new test, made with the account that didn’t exist before. *It’s also fine* to answer that nothing changed on that side, if the news doesn’t touch any of the seven and you show it with a row for each one.

**Teo.** Everything isn’t back to how it was: it’s back to Friday. Friday’s database has the account that was removed and the old passwords. The data program has to be run again today, the account tested to see that it can’t get in, and whatever was recorded since Friday entered again, because that’s gone too. The assumption that fell: that what was changed on Monday stays changed. The instructions for restoring need one more line.

**Pilar.** Waiting may be fine, and as it’s written it isn’t a decision: it lacks who keeps watch, which day and what would bring the change forward. One fact is missing: how long it takes to move to another company. If it’s two weeks, the date for deciding isn’t 30 April, it’s before the 16th. Ask for that fact today and write down the date.
