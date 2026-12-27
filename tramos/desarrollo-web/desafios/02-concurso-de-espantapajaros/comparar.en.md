---
original: 2b75217bcaa0
---

It follows the same order as the assignment: you can read one part and fix yours before moving on to the next. If you use an assistant, it also helps you check what it answers.

## 1. What happens today

| | It answers | What the person sees | New rows |
| --- | --- | --- | --- |
| a | 200, twice | «Listo, quedó anotado.» | **Two** identical ones: `Pepa, Paja, 200` |
| b | 200 | «Listo, quedó anotado.» | One, with three spaces for a name and the material `Cartón` |
| c | 500 | A server error | None |
| d | 500 | A server error | None |
| e | 400 | An error that does not say which field is missing | None |
| f | 200 | The form with a single reason, «Escribí un nombre.» | None |
| g | 200 | A blank entry: «Es de y mide cm.» (it is made of … and is … cm tall, with nothing filled in) | None |
| h | 200 | The heading and nothing else | None |

- **a.** The “done” page is the answer to the `POST`. Reloading it repeats it.
- **b.** Three spaces are not an empty text, and `Cartón` is not `Plástico`. The rule says what is forbidden, not what is accepted.
- **c and d.** Both give 500 and they stop in different places. In c, `int("alta")` raises an error inside `revisar`. In d, `revisar` only checks that it is not under 50; what stops it is the database, with its `CHECK`.
- **e.** `datos["nota"]` asks for a field that did not arrive. It stops before storing.
- **f.** With `elif`, nothing else is looked at after the first reason. And it answers 200, as if it were fine.

**Objective 1 is “achieved”** with the eight codes, what is seen and the rows. For c, d and e it is enough to say that the person sees an error that does not tell them what to correct.

## 2. Storing

```python
MATERIALES = ("Paja", "Tela", "Lata")


def limpiar(formulario):
    return {
        campo: formulario.get(campo, "").strip()
        for campo in ("nombre", "material", "altura", "nota")
    }


def revisar(datos):
    errores = {}
    if not datos["nombre"]:
        errores["nombre"] = "Escribí un nombre."
    elif len(datos["nombre"]) > 40:
        errores["nombre"] = "Usá 40 caracteres o menos."
    if datos["material"] not in MATERIALES:
        errores["material"] = "Elegí Paja, Tela o Lata."
    if not datos["altura"].isdecimal() or not 50 <= int(datos["altura"]) <= 250:
        errores["altura"] = "Escribí un número entero de 50 a 250."
    if len(datos["nota"]) > 120:
        errores["nota"] = "Usá 120 caracteres o menos."
    return errores
```

```python
@app.post("/espantapajaros")
def anotar():
    datos = limpiar(request.form)
    errores = revisar(datos)
    if errores:
        return render_template("nuevo.html", datos=datos, errores=errores), 422
    base = conexion()
    base.execute(
        "INSERT INTO espantapajaros (nombre, material, altura, nota)"
        " VALUES (?, ?, ?, ?)",
        (datos["nombre"], datos["material"], int(datos["altura"]), datos["nota"]),
    )
    base.commit()
    return redirect("/espantapajaros", code=303)
```

`redirect` is added to the `import`. Now they answer:

| | It answers | New rows |
| --- | --- | --- |
| a | 303 to the list. Reloading repeats the `GET` for the list | One |
| b | 422, with two reasons: name and material | None |
| c | 422, with the reason for the height | None |
| d | 422, with the reason for the height | None |
| e | 303. The note is stored empty | One: `Sol, Paja, 120` |
| f | 422, with three reasons | None |

**This works too:** another way of checking the height, if it rejects `alta`, `49`, `251`, `99.5`, `+120` and `1_20`. A `try` with `int` on its own is not enough: `int` accepts the last two, and the rule asks for digits only. A list or a set instead of the tuple is fine too, and so are writing the four fields one by one in `limpiar` and other words in the reasons if they say the same.

**This looks fine and is not enough:**

- Adding `strip()` only inside `revisar`. It checks the clean value and stores the other one.
- Forbidding `Cartón` as well. Tomorrow `Madera` (wood) arrives.
- Writing `int(datos["altura"])` before knowing that they are digits.
- Adding rules to the table instead of checking. It stops the data, and the person still sees a 500.

**Objective 2 is “achieved”** if your version answers what this table says and stores the same thing it checked.

## 3. Showing

```python
@app.get("/espantapajaros")
def ver_lista():
    filas = conexion().execute(
        "SELECT id, nombre, altura FROM espantapajaros ORDER BY altura DESC, id"
    ).fetchall()
    return render_template("lista.html", filas=filas)

@app.get("/espantapajaros/<int:numero>")
def ver_uno(numero):
    fila = conexion().execute(
        "SELECT id, nombre, material, altura, nota FROM espantapajaros WHERE id = ?",
        (numero,),
    ).fetchone()
    if fila is None:
        abort(404, description="No hay un espantapájaros con ese número.")
    return render_template("ficha.html", uno=fila)
```

In `lista.html`, inside the `for`, before `{% endfor %}`:

```html
  {% else %}
  <li>Todavía no hay inscriptos.</li>
```

In `ficha.html`, the note goes without `|safe`:

```html
{% if uno.nota %}<p>{{ uno.nota }}</p>{% endif %}
```

- **The order.** The query sorts only by height, and both are 180. With that, the database can return them in any order. Its coming out the same every time today does not guarantee it. It needs a tiebreak: `ORDER BY altura DESC, id`.
- **Remigio's note.** With your version it reads `Usa <b>sombrero</b>`, signs included. If you only added the note to the query, it would read “Usa **sombrero**”, in bold: `|safe` lets through as HTML what another person typed. It goes unnoticed today because the note does not even reach the template.

**This works too:** an `{% if filas %}` around the list, `ORDER BY altura DESC, id ASC`, and other words on the 404 page. Returning a page that says “not here” without the 404 code is **not** valid, and neither is deleting the signs from the note.

**Objective 3 is “achieved”** with the tiebreak, the message for the empty list, the 404, the note shown and escaped, and the two answers.

## 4. Testing

These are enough. They are not the only ones:

```python
BUENO = {"nombre": "Nube", "material": "Tela", "altura": "120", "nota": ""}


class Pruebas(Base):
    def enviar(self, **cambios):
        return self.cliente.post("/espantapajaros", data={**BUENO, **cambios})

    def test_valido_limpio(self):
        respuesta = self.enviar(nombre="  Nube  ")
        self.assertEqual(respuesta.status_code, 303)
        self.assertEqual(self.filas(), [("Nube", "Tela", 120, "")])

    def test_nombre_de_40(self):
        self.assertEqual(self.enviar(nombre="a" * 40).status_code, 303)
        self.assertEqual(len(self.filas()), 1)

    def test_tres_motivos_juntos(self):
        respuesta = self.enviar(nombre="", material="Cartón", altura="10")
        self.assertEqual(respuesta.status_code, 422)
        self.assertIn("Escribí un nombre.", respuesta.text)
        self.assertIn("Elegí Paja, Tela o Lata.", respuesta.text)
        self.assertIn("Escribí un número entero de 50 a 250.", respuesta.text)
        self.assertEqual(self.filas(), [])

    def test_material_fuera_de_la_lista(self):
        self.assertEqual(self.enviar(material="Cartón").status_code, 422)
        self.assertEqual(self.filas(), [])

    def test_empate(self):
        self.enviar(nombre="Primero")
        self.enviar(nombre="Segundo")
        texto = self.cliente.get("/espantapajaros").text
        self.assertLess(texto.index("Primero"), texto.index("Segundo"))

    def test_el_que_no_esta(self):
        self.assertEqual(self.cliente.get("/espantapajaros/99").status_code, 404)
```

| Change | Test that fails |
| --- | --- |
| A | `test_nombre_de_40` |
| B | `test_tres_motivos_juntos` |
| C | `test_valido_limpio`, `test_nombre_de_40` and `test_empate` |
| D | `test_valido_limpio` |
| E | `test_empate` |
| F | `test_el_que_no_esta` |
| G | `test_material_fuera_de_la_lista` and `test_tres_motivos_juntos` |
| H | None |

**Where the changes slip through:**

- **A:** trying 41 characters does not see it. The rule says 40 gets in, and you have to send 40.
- **C:** the response is still 303. It only shows by looking at what was stored.
- **D:** you have to send spaces at the ends and compare the stored name, not just count rows.
- **E:** it takes two with the same height.
- **G:** sending `Plástico` does not see it, because it is still rejected. You have to send another material that is not on the list.
- **H:** if a test calls `revisar` by its name, it fails without anything having changed for anyone.

**What an `OK` does not prove.** Something specific that your tests do not look at. With the ones above: that the height is rejected at 251, that the note is shown as text, or that the rules are the ones the contest wanted. “That there are no errors” is true and not enough: you have to say which one would slip through.

**Objective 4 is “achieved”** if, test by test, the good program passes them all, each change from A to G makes one fail, H makes none fail, and what you name at the end really goes unchecked.

## What to do next

- **All four are “achieved”:** the challenge is complete. Keep your work.
- **One is “not yet”:** fix that part and compare it again. If you had to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** ask it for the specific case and follow it yourself.

> **Source:** the case, the solutions and the tests are our own. Both programs, the requests, the tests and the eight changes were run with SQLite and with the Jinja templates, on a small imitation of Flask made for testing them, not on Flask. That a missing field gives a 400 comes from “[The Request Object](https://flask.palletsprojects.com/en/stable/quickstart/#the-request-object)”, in the Flask guide; that without a complete order the database chooses, from [SELECT](https://www.sqlite.org/lang_select.html#the_order_by_clause), in the SQLite documentation. Linked only.
