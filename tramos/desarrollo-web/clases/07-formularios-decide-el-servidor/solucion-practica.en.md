---
original: 67953751c10a
---
# A reference solution

There are many correct solutions. Compare what each submission gets back, not the lines. The codes and counts are from the lab’s test, run in CI with the versions in `requirements.txt`; the browser part, from Chrome 158 and Firefox 161 driven by that same test, without a window.

## 1. Read and start the application

- The data go in the body of the request, after the headers.
- MDN’s sentence: “client-side validation is too easy to bypass”, so you have to validate on the server too.
- OWASP asks that a fixed choice be exactly one of the allowed ones, also when it comes from a drop-down menu.
- After reloading there are **two** new, identical repairs. The log shows two `POST`s with 200: the browser repeated the last request. If you didn’t accept the warning, there’s one.

**What this doesn’t prove:** that reloading always duplicates. It happened because the response to the `POST` was the page itself.

## 2. The application without rules

The table doesn’t let in a title, a detail or an area that’s `NULL`, nor a title of more than 80 characters. Nor a status that isn’t one of the three.

The submissions that were missing, in `envios.py`. The area Terraza (roof terrace) isn’t on the list:

```python
ENVIOS = {
    1: {"titulo": "Timbre sin sonido", "detalle": "No suena en el segundo piso.", "sector": "Entrada"},
    2: {"titulo": "", "detalle": "", "sector": ""},
    3: {"titulo": "   ", "detalle": "Se cayó una maceta.", "sector": "Patio"},
    4: {"titulo": "Portón del garaje que no cierra bien si llueve y entra agua hasta la cochera 1312",
        "detalle": "Pasa con lluvia fuerte.", "sector": "Garaje"},
    5: {"titulo": "Botón del ascensor que hay que apretar varias veces para que pare en el piso dos",
        "detalle": "Los otros andan bien.", "sector": "Ascensor"},
    6: {"titulo": "Barandas flojas", "detalle": "Las del lado del tanque.", "sector": "Terraza"},
    7: {"titulo": "Llave del patio", "detalle": "La tiene la señora D'Arco.", "sector": "Patio"},
    8: {"titulo": "Escalón roto", "detalle": "Es el tercero."},
    9: {"titulo": "Espejo rajado", "detalle": "El del fondo.", "sector": "Ascensor", "estado": "cerrado"},
    10: {"titulo": "Humedad en la pared", "detalle": "x" * 501, "sector": "Pasillo"},
}
```

Number 10 tests the detail’s maximum, which no other one touches. One with line breaks, with a `<` in the title or with two errors at once is valid too, if you can say what it tests.

The function `mandar`, in `enviar.py`:

```python
def mandar(campos, direccion=DIRECCION):
    cuerpo = urlencode(campos).encode("ascii")
    try:
        respuesta = CLIENTE.open(direccion, data=cuerpo, timeout=10)
    except urllib.error.HTTPError as error:
        respuesta = error
    with respuesta:
        return respuesta.status, respuesta.headers.get("Location"), respuesta.read().decode("utf-8")
```

| Submission | Code | Row? | Stopped by |
| --- | --- | --- | --- |
| 1, 2, 3, 5, 6, 7, 9 and 10 | 200 | Yes | Nothing |
| 4. Title of 81 | 500 | No | The database: `CHECK (length(titulo) <= 80)` |
| 8. `sector` missing | 500 | No | The database: `NOT NULL` |

That’s **eight** new rows. A repair with no title, no detail and no area got in, and one on the “Terraza”, which isn’t on the list. Whoever sent number 8 is told by the page “Internal Server Error” and that the server is overloaded or has an error. It doesn’t name the field.

**What this doesn’t prove:** that the database is badly made. It enforced every rule it had written down.

## 3. The rules, in their function

| Field | Required? | Accepted | If not |
| --- | --- | --- | --- |
| `titulo` | Yes | 1 to 80 characters | “Write what needs repairing.” or “Use 80 characters or fewer.” |
| `detalle` | Yes | 1 to 500 characters | “Say what’s happening and where.” or “Use 500 characters or fewer.” |
| `sector` | Yes | One of the five in `SECTORES` | “Choose an area from the list.” |

In the code, the reasons are in Spanish, like the rest of the page:

```python
def revisar(datos):
    errores = {}
    if not datos["titulo"]:
        errores["titulo"] = "Escribí qué hay que arreglar."
    elif len(datos["titulo"]) > 80:
        errores["titulo"] = f"Usá 80 caracteres o menos. Ahora son {len(datos['titulo'])}."
    if not datos["detalle"]:
        errores["detalle"] = "Contá qué pasa y dónde."
    elif len(datos["detalle"]) > 500:
        errores["detalle"] = f"Usá 500 caracteres o menos. Ahora son {len(datos['detalle'])}."
    if datos["sector"] not in SECTORES:
        errores["sector"] = "Elegí un sector de la lista."
    return errores
```

It points out all three fields in number 2; `titulo` in 3 and in 4; `sector` in 6 and in 8, and `detalle` in 10. In 1, 5, 7 and 9, nothing. Number 8 needed no rule of its own: `limpiar` turned “it didn’t arrive” into `""`, and `""` isn’t on the list.

**What this doesn’t prove:** that the application uses the function. Nobody calls it yet.

## 4. The response

In `app.py`:

```python
    @app.post("/arreglos")
    def guardar():
        datos = limpiar(request.form)
        errores = revisar(datos)
        if errores:
            return render_template("nuevo.html", datos=datos, errores=errores, sectores=SECTORES), 422
        numero = base.guardar(datos)
        return redirect(f"/arreglos/{numero}", code=303)
```

In `nuevo.html`, the two fields that were missing:

```html
        <p>
          <label for="detalle">Detalle</label>
          <textarea id="detalle" name="detalle" rows="4" required maxlength="500"
            {% if errores.detalle %}aria-invalid="true" aria-describedby="error-detalle"{% endif %}>{{ datos.detalle }}</textarea>
          {% if errores.detalle %}<strong class="error" id="error-detalle">{{ errores.detalle }}</strong>{% endif %}
        </p>
        <p>
          <label for="sector">Sector</label>
          <select id="sector" name="sector" required
            {% if errores.sector %}aria-invalid="true" aria-describedby="error-sector"{% endif %}>
            <option value="">Elegí un sector</option>
            {% for sector in sectores %}
            <option value="{{ sector }}" {% if sector == datos.sector %}selected{% endif %}>{{ sector }}</option>
            {% endfor %}
          </select>
          {% if errores.sector %}<strong class="error" id="error-sector">{{ errores.sector }}</strong>{% endif %}
        </p>
```

- `required` and `maxlength` stay: they warn earlier, without a round trip to the server. They’re a help, and that’s why they replace nothing.
- With the title of three spaces, the browser sends the submission and a 422 comes back: the reason is next to the title, the detail is filled in and the area, chosen.
- Redirecting to `/arreglos`, using `url_for`, showing `request.form` instead of `datos` or putting the reason before the field are valid too. An area that isn’t on the list can’t be shown again: there, “Elegí un sector” (choose an area) is left.

## 5. All ten, in two ways

| Submission | Program | Screen | Stopped from the screen by |
| --- | --- | --- | --- |
| 1. Valid | 303 | 303 | Nothing |
| 2. All three empty | 422 | no | Browser: `required` |
| 3. Title of spaces | 422 | 422 | Server |
| 4. Title of 81 | 422 | no | Browser: `maxlength` |
| 5. Title of 80 | 303 | 303 | Nothing |
| 6. Area “Terraza” | 422 | no | Browser: the list doesn’t offer it |
| 7. Detail with D'Arco | 303 | 303 | Nothing |
| 8. `sector` missing | 422 | no | Browser: the page always sends all three |
| 9. With an extra `estado` | 303 | no | Browser: the page doesn’t have that field |
| 10. Detail of 501 | 422 | no | Browser: `maxlength` |

**New rows:** four with the program and three with the screen.

- With the program, all six bad ones were stopped by the server. The database no longer stopped any, and its rules stay: they catch whatever slips past a route someone writes tomorrow.
- Number 9 gets in with the status `nuevo` (new). `limpiar` doesn’t take that field and the database sets its own. There was no need to reject it: **what isn’t read decides nothing**. Who created the repair doesn’t come from the form either.
- `sin-reglas.db` still has its eight rows. A rule looks at what arrives, not at what was already there.
- On reloading after the 303, the log shows a repeated `GET` and nothing is added.
- In number 4, both browsers we tested cut the title at 80 characters, typed or pasted. When typing, the same happened in number 10 with the detail, at 500. What could be sent meets the rule, but it’s another submission: the person loses a letter and nobody tells them. If yours did something else, it’s still `no`, as long as it didn’t send all 81.

**What this doesn’t prove:** who sent each submission. There are no accounts yet, so the application believes anyone who reaches `127.0.0.1`. Nor that there are no duplicates: the same submission sent twice is two rows.

## 6. The games library’s bookings

| | Program | Row? | Stopped by | From the page |
| --- | --- | --- | --- | --- |
| a | 303 | Yes | Nothing | It can be sent: 303 |
| b | 303 | Yes | Nothing: the server doesn’t look at the game | No: the list doesn’t offer Ajedrez |
| c | **200** | No | The server, and it shouldn’t | It can be sent: 200, with the reason |
| d | 303 | Yes | Nothing: `"   "` isn’t `""` | It can be sent: 303, with no name |
| e | 500 | No | The database, by the `CHECK` | No: `min="1"` |
| f | 400 | No | Flask, by `request.form["dias"]` | No: it always sends `dias`, and it can’t go empty |

- **c** is the worst one for a program: 200 means it went well, and nothing was saved. Besides, the rule rejects a real surname, and the `INSERT`’s parameters already protect the database.
- **e** shows half a rule. The reason says “1 to 14”, and the condition only looks at the 14.
- **f** never gets to the rules: the square brackets stop it earlier.

The changes:

```python
JUEGOS = ("Damas", "Dominó", "Ludo")


@app.post("/reservas")
def reservar():
    datos = {campo: request.form.get(campo, "").strip() for campo in ("nombre", "juego", "dias")}
    errores = {}
    if not datos["nombre"]:
        errores["nombre"] = "Escribí tu nombre."
    if datos["juego"] not in JUEGOS:
        errores["juego"] = "Elegí un juego de la lista."
    if datos["dias"] not in [str(n) for n in range(1, 15)]:
        errores["dias"] = "Se presta por 1 a 14 días."
    if errores:
        return render_template("reserva.html", datos=datos, errores=errores), 422
    guardar(datos["nombre"], datos["juego"], int(datos["dias"]))
    return redirect("/reservas", code=303)
```

`range(1, 15)` goes from 1 to 14, and `str` turns them into texts, to compare them with what arrives. Keeping `isdecimal()` and asking whether the number is between 1 and 14, or answering 400 instead of 422, is valid too. `reserva.html` also has to show the reason for the game.

**Afterwards:** a and c give 303, with their row; b, d, e and f give 422, with their reason and no row.

**Two more:** 14 days should get in, because it’s the edge; 15 shouldn’t. Others that work: `dias` with “tres” (three), or the name with spaces at the ends, which should be saved without them.

> **Source:** MDN’s sentence, from [Client-side form validation](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Form_validation), by MDN contributors, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/); OWASP’s, paraphrased from “Input Validation Strategies”, in the [Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The code and the cases are our own.
