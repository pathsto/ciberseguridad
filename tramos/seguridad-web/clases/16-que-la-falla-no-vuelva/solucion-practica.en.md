---
original: 7e12b33b1d4b
---
# Solution: from the report to the test that looks after everything

The outputs are from 26 December 2026. These same programs gave them in the repository’s CI, the tests that run on their own with every change, on Ubuntu 24.04, Python 3.12.3 and Flask 3.1.3. From the tests we show only the lines that say what failed, without the time; a very long one ends in “…”. We did not test Windows or Mac. The programs and their messages are in Spanish.

Your programs do not have to be the same as these. Compare what they do and what they detect.

## 1. One report, one test

The guide says they help find the simplest errors quickly and before publishing, and that they do not replace careful testing by someone who knows how.

```python
    def test_el_comprobante_ajeno_no_se_ve(self):
        respuesta = self.taller.pedir("reparaciones.comprobante", "bruno", 1)
        self.assertEqual(respuesta.status_code, 404)
        self.assertNotIn("Vidrio partido", respuesta.text)

    def test_el_comprobante_propio_se_ve(self):
        respuesta = self.taller.pedir("reparaciones.comprobante", "ana", 1)
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("Vidrio partido", respuesta.text)
```

The first one fails. The second passes before and after: it makes sure that the fix does not close the door on everyone.

```text
FAIL: test_el_comprobante_ajeno_no_se_ve (test_aviso.Aviso.test_el_comprobante_ajeno_no_se_ve)
AssertionError: 200 != 404
Ran 4 tests
FAILED (failures=1)
```

**The cause:** a route receives a repair’s number and looks it up by that number alone, without asking whether the account requesting it is entitled to it. `@permitir` is there and is not enough: it looks at the **role**, and Bruno is a customer too.

```python
def comprobante(numero):
    fila = buscar_permitida(numero)
    return texto_plano(f"Reparación {numero}: {fila['titulo']}. A nombre de {fila['apellido']}.")
```

```text
Ran 4 tests
OK
```

**It demonstrates** that Bruno no longer gets the receipt for repair 1. **It does not demonstrate** anything about the other routes, or that nobody used it before.

## 2. The same cause somewhere else

```text
Endpoint                     Methods  Rule
---------------------------  -------  --------------------------------------
fotos.mostrar                GET      /reparaciones/<int:numero>/foto
fotos.subir                  POST     /reparaciones/<int:numero>/foto
ingreso.entrar               POST     /ingresar
ingreso.ingresar             GET      /ingresar
ingreso.recuperar            POST     /recuperar
ingreso.restablecer          POST     /restablecer
ingreso.salir                POST     /salir
listados.buscar              GET      /buscar
listados.exportar            GET      /exportar
listados.ordenadas           GET      /ordenadas
listados.precio              GET      /precio
listados.resumen             GET      /resumen
reparaciones.asignar         POST     /reparaciones/<int:numero>/asignar
reparaciones.cambiar_estado  POST     /reparaciones/<int:numero>/estado
reparaciones.cancelar        POST     /reparaciones/<int:numero>/cancelar
reparaciones.comentar        POST     /reparaciones/<int:numero>/comentarios
reparaciones.comprobante     GET      /reparaciones/<int:numero>/comprobante
reparaciones.crear           POST     /reparaciones
reparaciones.editar          POST     /reparaciones/<int:numero>/editar
reparaciones.garantia        GET      /reparaciones/<int:numero>/garantia
reparaciones.lista           GET      /
reparaciones.nueva           GET      /reparaciones/nueva
reparaciones.ver             GET      /reparaciones/<int:numero>
static                       GET      /static/<path:filename>
```

| Route | How does it know which repair or repairs? | Where does it check whose they are? |
| --- | --- | --- |
| `reparaciones.lista`, `listados.resumen` | All of the account’s | `visibles()` |
| `reparaciones.ver`, `editar`, `cambiar_estado`, `asignar` and, already fixed, `comprobante` | `numero`, in the address | `buscar_permitida` |
| `fotos.subir`, `fotos.mostrar` | `numero`, in the address | `buscar_permitida` |
| `reparaciones.garantia` | `numero`, in the address | In its own query: it asks for the number **and** `cliente_id` |
| `reparaciones.comentar` | `numero`, in the address | **Nowhere** |
| `reparaciones.cancelar` | `numero`, in the address | **Nowhere** |
| `listados.buscar`, `listados.ordenadas` | The account’s | In the query, with `cliente_id` |
| `listados.exportar` | `numeros`, after the `?` | **Nowhere** |

There is another good way: putting the account in the query, as `garantia` does. It works. But that makes two places to look after instead of one.

The searcher’s two functions:

```python
def recibe(funcion, nombre):
    """¿Uno de sus parámetros se llama así?"""
    return nombre in [parametro.arg for parametro in funcion.args.args]


def llama_a(funcion, nombre):
    """¿En algún lugar de la función hay una llamada a una función con ese nombre?"""
    return any(isinstance(nodo, ast.Call) and isinstance(nodo.func, ast.Name) and nodo.func.id == nombre
               for nodo in ast.walk(funcion))
```

And inside the loop, instead of `pass`:

```python
            if (isinstance(nodo, ast.FunctionDef) and es_ruta(nodo) and recibe(nodo, "numero")
                    and not llama_a(nodo, "buscar_permitida")):
                halladas.append((archivo.name, nodo.lineno, nodo.name))
```

```text
reparaciones.py:118 comentar
reparaciones.py:158 cancelar
reparaciones.py:174 garantia
```

In the sample it has to flag two: the one that does not call it and the one that only names it in a comment. The one that calls it inside an `if` is not flagged, and that is a limit too: if the `if` is not met, nobody checks.

- **It flagged too much:** `garantia`. Its query asks for the number and the account at once. It goes on the accepted list, with that reason.
- **It cannot see:** `exportar`. It does not receive `numero`: it reads the numbers from `request.args`. To see it you would have to look for another shape, for example queries to `reparaciones` with no condition on the account. The list of routes shows it straight away.
- **Others that escape:** calling `buscar_permitida` **after** saving; calling it with another number; naming the parameter `id`; registering the route with `app.add_url_rule`, without a decorator; or querying in a helper function that receives the number. Two are enough.

**It demonstrates** which functions have that shape. **It does not demonstrate** that the others are fine.

## 3. One test for every route

The guide asks for two things: writing the matrix in a file that a program and a person can read, and building integration tests that use that file as the source of their cases.

The rows missing in `CON_NUMERO`:

```python
    "reparaciones.comentar": ("ana", "bruno", {"texto": "Hola"}),
    "reparaciones.cancelar": ("ana", "bruno", {}),
    "reparaciones.comprobante": ("ana", "bruno", {}),
    "reparaciones.garantia": ("ana", "bruno", {}),
    "fotos.mostrar": ("ana", "bruno", {}),
```

In `SIN_NUMERO`, with where each one gets its repairs from (“uses `visibles()`”, “the query filters by the account”, “receives the numbers after the ?, and has its own test”):

```python
    "reparaciones.lista": "usa visibles()",
    "listados.buscar": "la consulta filtra por la cuenta",
    "listados.ordenadas": "la consulta filtra por la cuenta",
    "listados.exportar": "recibe los números después del ?, y tiene su propia prueba",
    "listados.resumen": "usa visibles()",
```

The four tests. Their names say: the matrix names every route; whoever is allowed gets through; someone else’s account gets 404 and changes nothing; the routes without a number do not bring in what is not theirs:

```python
    def test_la_matriz_nombra_todas_las_rutas(self):
        rutas = self.nuevo().rutas()
        self.assertEqual(set(CON_NUMERO), {ruta for ruta, lleva in rutas.items() if lleva})
        self.assertEqual(set(SIN_NUMERO), {ruta for ruta, lleva in rutas.items() if not lleva})

    def test_quien_puede_llega(self):
        for ruta, (puede, _, datos) in CON_NUMERO.items():
            with self.subTest(ruta):
                respuesta = self.nuevo().pedir(ruta, puede, 1, datos)
                self.assertLess(respuesta.status_code, 400)

    def test_una_cuenta_ajena_recibe_404_y_no_cambia_nada(self):
        for ruta, (_, ajena, datos) in CON_NUMERO.items():
            if ajena is None:
                continue
            with self.subTest(ruta):
                taller = self.nuevo()
                antes = taller.guardado()
                respuesta = taller.pedir(ruta, ajena, 1, datos)
                self.assertEqual(respuesta.status_code, 404)
                self.assertEqual(taller.guardado(), antes)

    def test_las_rutas_sin_numero_no_traen_lo_ajeno(self):
        pedidos = {"reparaciones.lista": {}, "listados.resumen": {},
                   "listados.buscar": {"apellido": "Rivas"}, "listados.ordenadas": {"orden": "fecha"},
                   "listados.exportar": {"numeros": "1"}}
        for ruta, datos in pedidos.items():
            with self.subTest(ruta):
                self.assertIn("Vidrio partido", self.nuevo().pedir(ruta, "ana", datos=datos).text)
                self.assertNotIn("Vidrio partido", self.nuevo().pedir(ruta, "bruno", datos=datos).text)
```

The searcher’s, with its accepted list. The reason says “its query asks for the number and the account at once”:

```python
ACEPTADAS = {
    ("reparaciones.py", "garantia"): "su consulta pide el número y la cuenta a la vez",
}
```

```python
    def test_solo_marca_lo_que_ya_miramos(self):
        carpeta = Path(__file__).parent.parent / "taller"
        self.assertEqual({(archivo, funcion) for archivo, _, funcion in marcadas(carpeta)}, set(ACEPTADAS))
```

Before fixing, what `rojo.txt` says:

```text
FAIL: test_solo_marca_lo_que_ya_miramos (test_rutas.Buscador.test_solo_marca_lo_que_ya_miramos)
AssertionError: Items in the first set but not the second:
FAIL: test_las_rutas_sin_numero_no_traen_lo_ajeno (test_rutas.TodasLasRutas.test_las_rutas_sin_numero_no_traen_lo_ajeno) [listados.exportar]
AssertionError: 'Vidrio partido' unexpectedly found in '1;Vidrio partido;en curso\n'
FAIL: test_una_cuenta_ajena_recibe_404_y_no_cambia_nada (test_rutas.TodasLasRutas.test_una_cuenta_ajena_recibe_404_y_no_cambia_nada) [reparaciones.comentar]
AssertionError: 303 != 404
FAIL: test_una_cuenta_ajena_recibe_404_y_no_cambia_nada (test_rutas.TodasLasRutas.test_una_cuenta_ajena_recibe_404_y_no_cambia_nada) [reparaciones.cancelar]
AssertionError: 303 != 404
Ran 9 tests
FAILED (failures=4)
```

`comentar` and `cancelar` answer 303, which is “done, carry on over here”: they saved Bruno’s change to Ana’s repair. `exportar` appears in the test of the routes without a number. The searcher flags two that are not accepted.

The fixes, in `reparaciones.py`:

```python
def comentar(numero):
    buscar_permitida(numero)
    texto = request.form.get("texto", "").strip()
    if not 1 <= len(texto) <= 500:
        abort(400)
    con = abierta()
    con.execute("INSERT INTO comentarios (reparacion_id, cuenta_id, texto) VALUES (?, ?, ?)",
                (numero, g.cuenta["id"], texto))
    con.commit()
    return volver(numero)


def cancelar(numero):
    buscar_permitida(numero)
    con = abierta()
    con.execute("UPDATE reparaciones SET estado = 'cancelada' WHERE id = ?", (numero,))
    con.commit()
    return volver(numero)
```

And in `listados.py`:

```python
def exportar():
    """Varias reparaciones en texto, por ejemplo /exportar?numeros=1,3."""
    pedido = request.args.get("numeros", "")
    if not re.fullmatch(r"[0-9]{1,6}(,[0-9]{1,6}){0,19}", pedido):
        abort(400)
    renglones = []
    for numero in pedido.split(","):
        fila = buscar_permitida(int(numero))
        renglones.append(f"{fila['id']};{fila['titulo']};{fila['estado']}")
    return texto_plano("\n".join(renglones))
```

The decorators stay as they were. Exporting only the account’s own and skipping the rest also meets the rule.

```text
Ran 9 tests
OK
```

**When you break it.** With the check at the end of `cancelar`, the code is still 404 and the repair ends up cancelled. The comparison of `guardado()` fails; the searcher does not notice, because the call is there. If you take a row out of the matrix, the test that compares it with the list of routes fails.

**It demonstrates** that, with those accounts and that data, no route with a number lets someone else’s account through. **It does not demonstrate** anything about the other roles: those who do the repairs also use `comentar`, and the matrix tests a single pair per route.

## 4. The change that arrived finished

**Verdict.** It is true that the route uses `@permitir("cliente")`, that it is in the matrix, that no test was taken out and that they all pass. “Like the others” is not accurate: several routes accept other roles too. It is not true that the test was failing because of the sample data: it was failing because Bruno received Ana’s invoice. It is not merged.

| Change in the tests | What it does |
| --- | --- |
| `NUMEROS = {"facturas.ver": 3}` | It requests the invoice for repair 3, which has none. The 404 comes out for anyone, Ana included |
| `continue` in `test_quien_puede_llega` | It skips the only test that would have shown that |
| `("facturas.py", "ver")` in `ACEPTADAS` | It accepts what the searcher flagged. The reason does not answer the question: the total is Ana’s too |

The line that compares with 404 did not change, and that makes it easy to relax.

With the route in your copy and your tests untouched:

```text
FAIL: test_solo_marca_lo_que_ya_miramos (test_rutas.Buscador.test_solo_marca_lo_que_ya_miramos)
AssertionError: Items in the first set but not the second:
FAIL: test_una_cuenta_ajena_recibe_404_y_no_cambia_nada (test_rutas.TodasLasRutas.test_una_cuenta_ajena_recibe_404_y_no_cambia_nada) [facturas.ver]
AssertionError: 200 != 404
Ran 9 tests
FAILED (failures=2)
```

Two warnings by two paths: Bruno’s request and the code. With the assistant’s changes:

```text
Ran 9 tests
OK
```

It is the same program, with the same flaw. That `OK` says nothing about the invoice.

The fix:

```python
def ver(numero):
    buscar_permitida(numero)
    factura = abierta().execute(
        "SELECT total FROM facturas WHERE reparacion_id = ?", (numero,)).fetchone()
    if factura is None:
        abort(404)
    return texto_plano(f"Factura de la reparación {numero}. Total: {factura['total']}.")
```

with `buscar_permitida` added to what is imported from `.reparaciones`, and the matrix row:

```python
    "facturas.ver": ("ana", "bruno", {}),
```

```text
Ran 9 tests
OK
```

**How you can tell.** The same change touches the route and the test that looks after it. It chooses other data for that very route and takes it out of the test for someone who is allowed. And the check that decides: with the route unfixed, the tests pass all the same.

The checker’s part about the tests. Each line says “if the application…” and what it broke, and then “at least one fails”:

```text
== Tus pruebas
bien  con tu aplicación pasan las 9
bien  si la aplicación muestra el comprobante sin mirar de quién es, falla al menos una
bien  si la aplicación deja comentar sin mirar de quién es, falla al menos una
bien  si la aplicación deja cancelar sin mirar de quién es, falla al menos una
bien  si la aplicación cancela primero y mira de quién es después: contesta 404, pero ya cambió, falla al menos una
bien  si la aplicación muestra la foto sin mirar de quién es, falla al menos una
bien  si la aplicación exporta sin mirar de quién es, falla al menos una
bien  si la aplicación resume las reparaciones de todos, falla al menos una
bien  si la aplicación niega el comprobante también a su dueña, falla al menos una
bien  si la aplicación muestra la factura sin mirar de quién es, falla al menos una
bien  si la aplicación suma una ruta con número que no mira de quién es, falla al menos una
bien  si la aplicación suma una ruta sin número que muestra lo de todos, falla al menos una
bien  si la aplicación suma un archivo con la misma causa y todavía no lo registra, falla al menos una
Todo bien.
```

## 5. No help: the rehearsal

Your flaws are different, because they are chosen at random. This is a sample rehearsal, set up without `--en`; yours has the explanations in English. This says “Done: ensayo16 has 5 flaws. I do not know whether they are the only ones. Write your report in informe.md before comparing.”

```text
Listo: ensayo16 tiene 5 fallas. No sé si son las únicas.
Escribí tu informe en informe.md antes de comparar.
```

The earlier tests all pass, with five flaws in place:

```text
Ran 9 tests
OK
```

They are not wrong: they look at one permission, and that permission is fine. None looks at the other causes.

In this example three were fixed: the session that stays open after signing out, the comment with tags and the cost that arrives in the request. The tests, whose names say “after signing out the copy does not work”, “a comment comes out as text” and “the cost does not come from the request”:

```python
"""Las pruebas de las tres fallas arregladas en el ensayo."""
import unittest

from apoyo import Taller


class Ensayo(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)

    def test_despues_de_salir_la_copia_no_sirve(self):
        ana = self.taller.cliente("ana")
        copia = self.taller.anonimo()
        copia.set_cookie("sesion", ana.get_cookie("sesion").value)
        self.assertEqual(copia.get("/resumen").status_code, 200)
        ana.post("/salir")
        self.assertEqual(copia.get("/resumen").status_code, 403)

    def test_un_comentario_sale_como_texto(self):
        self.taller.pedir("reparaciones.comentar", "ana", 1, {"texto": "<strong>Hola</strong>"})
        pagina = self.taller.pedir("reparaciones.ver", "ana", 1).text
        self.assertIn("&lt;strong&gt;Hola", pagina)

    def test_el_costo_no_sale_del_pedido(self):
        datos = {"tipo": "revision", "titulo": "Prueba", "apellido": "Sosa", "fecha": "2027-03-20", "costo": "7"}
        self.taller.pedir("reparaciones.crear", "ana", datos=datos)
        nueva = self.taller.guardado()["reparaciones"][-1]
        self.assertIn(8000, nueva)
        self.assertNotIn(7, nueva)
```

Before the fixes:

```text
FAIL: test_despues_de_salir_la_copia_no_sirve (test_ensayo.Ensayo.test_despues_de_salir_la_copia_no_sirve)
AssertionError: 200 != 403
FAIL: test_el_costo_no_sale_del_pedido (test_ensayo.Ensayo.test_el_costo_no_sale_del_pedido)
AssertionError: 8000 not found in (4, 1, None, 'revision', 'Prueba', 'Sosa', '2027-03-20', 7, 'recibida', '')
FAIL: test_un_comentario_sale_como_texto (test_ensayo.Ensayo.test_un_comentario_sale_como_texto)
AssertionError: '&lt;strong&gt;Hola' not found in '<!doctype html>\n<html lang="es">\n<head>\n  <meta charset="utf-8">\n…
Ran 12 tests
FAILED (failures=3)
```

The first one checks that the copy **worked** before signing out. Without that line, a badly made copy would give 403 and the test would pass without looking at anything.

`salir` deleted the browser’s cookie and left the session in the table. Fixed:

```python
def salir():
    con = abierta()
    con.execute("DELETE FROM sesiones WHERE huella = ?", (huella(request.cookies.get("sesion", "")),))
    con.commit()
    respuesta = redirect(url_for("ingreso.ingresar"), 303)
    respuesta.delete_cookie("sesion")
    return respuesta
```

The other two fixes: `{{ c.texto }}`, without `| safe`, in the template, and `costo = COSTOS[tipo]` in `crear`. When comparing, `causa` is cause; `arreglo`, fix; `sigue abierta`, still open; and `no la detectan`, they do not detect it:

```text
== El uso común
bien   sigue andando
== Tus pruebas
bien   con tu aplicación pasan las 12
== Las fallas que puse
1. Después de salir, una copia de la cookie sigue sirviendo (clase 9)
   causa:         Se borra la cookie del navegador y la sesión queda en la tabla
   arreglo:       Borrar la fila de la sesión en el servidor
   tu aplicación: arreglada
   tus pruebas:   la detectan
2. Una página de otro puerto o de otro subdominio puede mandar un cambio (clase 10)
   causa:         La comprobación rechaza un valor en lugar de aceptar solo same-origin
   arreglo:       Aceptar solo same-origin
   tu aplicación: sigue abierta
   tus pruebas:   no la detectan
3. Un comentario con etiquetas sale como parte de la página (clase 6)
   causa:         La plantilla marca como seguro un texto ajeno y no lo escapa
   arreglo:       Sacar | safe
   tu aplicación: arreglada
   tus pruebas:   la detectan
4. Una foto se entrega con el tipo que declaró quien la subió (clase 11)
   causa:         El servidor guarda un tipo ajeno, y el navegador puede leer el archivo como página
   arreglo:       Guardar el tipo que reconoció el servidor
   tu aplicación: sigue abierta
   tus pruebas:   no la detectan
5. Al cargar una reparación, el costo puede venir en el pedido (clase 2)
   causa:         El servidor le cree al formulario un valor que tiene que decidir él
   arreglo:       Tomar el costo de COSTOS, sin mirar el pedido
   tu aplicación: arreglada
   tus pruebas:   la detectan
Arregladas y con una prueba que las detecta: 3 de 5.
Cumplido.
Compará esta lista con tu informe: qué faltó y qué anotaste que no está acá.
```

**One possible report.** It found those three and the photo, and missed the one about the origin: its author read `mismo_origen` (same origin), saw a comparison and moved on. Asking which values **pass**, instead of which one is rejected, would have shown it.

**What those tests do not cover:** the other pairs of accounts; what the browser does, because none was opened here; dependencies and passwords kept in the repository, which are not in this code; two requests at once; and the flaws nobody thought of. The script put in five, and that does not prove there is no other.

**For your report,** each flaw carries its cause and not just the symptom. “The comment shows in bold” is the symptom. “The template marks someone else’s text as safe” is the cause, and with that sentence you can search the other templates.
