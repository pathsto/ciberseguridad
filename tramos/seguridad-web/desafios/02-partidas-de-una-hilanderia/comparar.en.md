---
original: cf5a4e965fc9
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.<!-- con-niveles  In the essential version, parts 1, 2 and 3 count.-->

The code is the same as in the Spanish version. The table with what each name means is in the assignment.

## 1. The places

There are four:

| Route | Who wrote the text | Request | What happens |
| --- | --- | --- | --- |
| `/buscar` | Whoever is searching, just now | `texto="' OR publica = 0 --"` | `Receta nueva` appears, which is not public. And `texto="d'Á"`, a correct search, gives `500` |
| `/lista` | Whoever asks for the list, just now | `orden="kilos LIMIT 1"` | It brings a single lot: the database obeyed the `LIMIT` |
| `/mi-filtro` | Whoever saved the filter, another day | `POST /filtro` with `color="' OR publica = 0 --"`, and then `GET /mi-filtro` | `Receta nueva` appears |
| `/rotulo` | The dyer, when entering the lot | Enter `nombre="Gris & echo HOLA"` and ask for its label | The shell runs `echo HOLA` |

In `/rotulo` there is a second way. With `nombre="Gris --muestra"`, the label comes out with `MUESTRA GRATIS` (free sample): `rotulo.py` read part of the name as one of its options. It also happens with `--muestra` or `-Cielo-`, which give `500`.

The lines are the four that build the command with an `f` in front: the three `con.execute(f"…")` in `/buscar`, `/lista` and `/mi-filtro`, and `orden = f'…'` in `/rotulo`.

**`POST /partida` and `POST /filtro` are fine:** they save with `?`. The filter’s fault starts in `/mi-filtro`, which reads the colour and pastes it into another query. The comment `sale de nuestra base` (“it comes from our database”) is true and is not enough: someone else wrote it into the database.

**Objective 1 is “achieved”** if you found all four and both ways in `/rotulo`, each with its request, what happened and its line. If you placed the filter’s fault in `POST /filtro`, not yet: follow the text to where it gets mixed.

## 2. The fix

```python
@ruta("GET", "/buscar")
def buscar(con, datos):
    return 200, nombres(con.execute(
        "SELECT * FROM partidas WHERE publica = 1 AND nombre LIKE ?", ("%" + datos["texto"] + "%",))), {}


ORDENES = {"nombre": "nombre", "kilos": "kilos"}


@ruta("GET", "/lista")
def lista(con, datos):
    if datos["orden"] not in ORDENES:
        return 400, "Se ordena por nombre o por kilos", {}
    orden = ORDENES[datos["orden"]]  # el texto que entra en la consulta es nuestro
    return 200, nombres(con.execute(f"SELECT * FROM partidas WHERE publica = 1 ORDER BY {orden}")), {}


@ruta("GET", "/mi-filtro")
def mi_filtro(con, datos):
    color = con.execute("SELECT color FROM filtro").fetchone()["color"]
    return 200, nombres(con.execute("SELECT * FROM partidas WHERE publica = 1 AND color = ?", (color,))), {}


@ruta("GET", "/rotulo")
def rotulo(con, datos):
    fila = con.execute("SELECT * FROM partidas WHERE id = ?", (datos["id"],)).fetchone()
    orden = [sys.executable, str(ROTULO), "--", fila["nombre"]]
    hecho = subprocess.run(orden, capture_output=True, encoding="utf-8")
    if hecho.returncode != 0:
        return 500, "No se pudo hacer el rótulo", {}
    return 200, hecho.stdout, {}
```

In the search, the `%` signs are added to the value and not to the query. In the list, what goes into the query is a text from the program, chosen with what arrived. In the label, each item of the list arrives whole, with no shell, and the `--` says that what follows is no longer an option.

**These are valid too:** two queries written out in full, one for each order, chosen with an `if`; or using the order by name when something else arrives.

**These are not valid:**

| Fix | Why not |
| --- | --- |
| Deleting the apostrophes, or doubling them by hand | Deleting them changes the text. Doubling them leaves the data stuck in the command, and forgetting once is enough |
| `ORDER BY ?` | It gives no error and does not sort: it compares every row with the same text |
| Refusing names with `&`, `;` or hyphens | Rule 2 says they are valid |
| Cleaning the colour when saving it in `/filtro` | What was already saved stays the same, and `/mi-filtro` still pastes it |
| Keeping the shell and putting quotes around the name | A name with quotes closes them |
| The list without `--` | `--muestra` and `-Cielo-` are still read as options |

**Objective 2 is “achieved”** if the first four tests in part 3, from `test_buscar_no_obedece` to `test_el_rotulo_muestra_el_nombre_como_es`, pass with your program, and if in the three queries and in the label no text from someone else is left stuck in the command.

## 3. The tests

These go inside the class `Pruebas`. **Copy them into another file, `pruebas-solucion.py`, with the same beginning and the same end as `pruebas.py`, and run them against your program as well.** The ones that follow in parts 4 and 5 go in the same file.

```python
    def test_buscar_no_obedece(self):
        for texto, esperado in [("' OR publica = 0 --", []), ("d'Á", ["Cielo d'Ámbar"]), ("Receta", [])]:
            with self.subTest(texto=texto):
                self.assertEqual(self.pedir("GET", "/buscar", texto=texto)[:2], (200, esperado))

    def test_el_orden_sale_de_una_lista(self):
        codigo, lista, cabeceras = self.pedir("GET", "/lista", orden="kilos LIMIT 1")
        if codigo != 400:  # rechazar o usar el orden de siempre, las dos cosas valen
            self.assertEqual(sorted(lista), ["Cielo d'Ámbar", "Musgo", "Noche"])
        self.assertEqual(self.pedir("GET", "/lista", orden="kilos")[1], ["Cielo d'Ámbar", "Musgo", "Noche"])
        self.cargar(nombre="Barro", kilos="50")
        self.assertEqual(self.pedir("GET", "/lista", orden="nombre")[1], ["Barro", "Cielo d'Ámbar", "Musgo", "Noche"])
        self.assertEqual(self.pedir("GET", "/lista", orden="kilos")[1], ["Cielo d'Ámbar", "Musgo", "Noche", "Barro"])

    def test_el_filtro_guardado_no_obedece(self):
        self.cargar(nombre="Atardecer", color="rojo 'sangre'")
        for color, esperado in [("' OR publica = 0 --", []), ("azul", ["Noche"]), ("rojo 'sangre'", ["Atardecer"])]:
            with self.subTest(color=color):
                self.assertEqual(self.pedir("POST", "/filtro", color=color)[0], 200)
                self.assertEqual(self.pedir("GET", "/mi-filtro")[:2], (200, esperado))

    def test_el_rotulo_muestra_el_nombre_como_es(self):
        for nombre in ("Musgo", "Gris; echo HOLA", "Gris & echo HOLA", "Gris --muestra", "--muestra",
                       "-Cielo-", "Cielo d'Ámbar", 'Rojo "vivo"'):
            with self.subTest(nombre=nombre):
                numero = self.cargar(nombre=nombre)
                codigo, texto, cabeceras = self.pedir("GET", "/rotulo", id=str(numero))
                self.assertEqual((codigo, texto.strip()), (200, f"[ {nombre} ]"))
```

With the program you received, all four fail. With the corrected one they pass.

**To test your tests,** put one fault at a time back into your program. Each one has to make one of them fail:

| Fault | The one that notices it here |
| --- | --- |
| `/buscar` pastes the text into the query | `test_buscar_no_obedece` |
| `/buscar` deletes the apostrophes | `test_buscar_no_obedece`, with `d'Á` |
| `/lista` pastes the order | `test_el_orden_sale_de_una_lista` |
| `/lista` uses `ORDER BY ?` | `test_el_orden_sale_de_una_lista`, in the two correct orders |
| `/mi-filtro` pastes the saved colour | `test_el_filtro_guardado_no_obedece` |
| `/rotulo` uses the shell | `test_el_rotulo_muestra_el_nombre_como_es` |
| `/rotulo` uses the list without `--` | `test_el_rotulo_muestra_el_nombre_como_es`, with `--muestra` and `-Cielo-` |

**Objective 3 is “achieved”** if your tests fail with the program you received because of the fault they look for, pass with yours and notice the seven in the table. Each test does not need to check everything: what counts is what they notice together.

## 4. The page<!-- con-niveles  (for going deeper)-->

The tab title and the `<h1>` are fine. The four places are these:

| Place | What happens | How it ends up |
| --- | --- | --- |
| The note, in `<p>` | It is pasted without escaping: a tag written in the note becomes part of the page | `escapar(fila["nota"])` |
| The colour, in `alt={color}` | It is escaped, but there are no quotes: with `rojo onmouseover=…`, the space ends the value and another attribute begins | `alt="{color}"`, and still escaped |
| The workshop, in `href` | It is escaped, and `javascript:…` has no character to escape | The scheme is checked: `https`, `http` or no link |
| The data, in `<script>` | `json.dumps` does not change `</script>`, and that text closes the block | `para_script(…)` |

```python
def enlace(direccion):
    """Un enlace si la dirección empieza con https o http; si no, el texto solo."""
    try:
        esquema = urlsplit(direccion).scheme
    except ValueError:
        esquema = ""
    if esquema in {"https", "http"}:
        return f'<a href="{escapar(direccion)}">El taller</a>'
    return escapar(direccion)
```

Keeping `javascript:` on a list of forbidden ones is not enough: `data:` is left, and a capital letter or a space in front can slip past. Using `escapar` inside the script does not work either: the name arrives with `&#x27;` written instead of the apostrophe.

```python
    def pagina(self, **cambios):
        return Lector(self.pedir("GET", "/partida", id=str(self.cargar(**cambios)))[1])

    def test_la_nota_se_ve_como_se_escribio(self):
        for nota in ("<img src=x onerror=alert(1)>", "Lavar a <30 grados & secar a la sombra"):
            with self.subTest(nota=nota):
                pagina = self.pagina(nota=nota)
                self.assertEqual(pagina.textos["p"], nota)
                self.assertEqual(len([e for e in pagina.etiquetas if e[0] == "img"]), 1)

    def test_el_color_queda_en_su_atributo(self):
        for color in ("rojo onmouseover=alert(1)", 'verde "agua"', "azul marino"):
            with self.subTest(color=color):
                atributos = self.pagina(color=color).atributos("img")
                self.assertEqual(set(atributos), {"src", "alt"})
                self.assertEqual(atributos["alt"], color)

    def test_el_enlace_solo_lleva_a_una_pagina(self):
        for taller in ("javascript:alert(1)", "JavaScript:alert(1)", " javascript:alert(1)", "data:text/html,hola"):
            with self.subTest(taller=taller):
                pagina = self.pagina(taller=taller)
                self.assertIsNone(pagina.atributos("a"))
                self.assertIn(taller, "".join(pagina.textos.values()))
        for taller in ("https://tinas.example/?a=1&b=2", "http://tinas.example/"):
            with self.subTest(taller=taller):
                self.assertEqual(self.pagina(taller=taller).atributos("a")["href"], taller)

    def test_el_dato_no_sale_del_script(self):
        for nombre in ("</script><b>hola", "Cielo d'Ámbar & sol"):
            with self.subTest(nombre=nombre):
                pagina = self.pagina(nombre=nombre)
                self.assertIsNone(pagina.atributos("b"))
                self.assertEqual(pagina.dato(), {"nombre": nombre, "kilos": 5})
```

**Objective 4 is “achieved”** if these four tests pass with your program and if you have a test of your own for each place that fails with the program you received. At least one checks that a correct text, with `&` or `<`, is seen as it was written.

## 5. The second layer<!-- con-niveles  (for going deeper)-->

The policy you received does not block for three reasons, and a fourth one breaks it:

- the header is the report-only one, `Content-Security-Policy-Report-Only`;
- the nonce is made up once, when the program starts. Whoever reads a page already knows it;
- it travels only on the page that comes out right. A `404` goes out with nothing;
- the button uses `onclick`. With the policy in place, the browser blocks it.

```python
def pedir(con, metodo, camino, **datos):
    """Hace un pedido desde la oficina. Devuelve el código, la respuesta y las cabeceras."""
    nonce = secrets.token_urlsafe(16)  # uno para cada respuesta
    codigo, cuerpo, cabeceras = responder(con, metodo, camino, {**datos, "nonce": nonce})
    return codigo, cuerpo, {**cabeceras, **de_todas(nonce)}


def de_todas(nonce):
    """Las cabeceras que lleva cualquier respuesta, también un 404 y un 500."""
    return {"Content-Security-Policy": f"script-src 'nonce-{nonce}'; object-src 'none'; base-uri 'none'",
            "X-Content-Type-Options": "nosniff"}


def responder(con, metodo, camino, datos):
    if (metodo, camino) not in RUTAS:
        return 404, "No existe", {}
    try:
        with con:
            return RUTAS[metodo, camino](con, datos)
    except Exception:
        return 500, "Algo falló", {}
```

On the page, the button changes, with no `onclick`, and so does the script:

```text
<button id="avisar">Avisar</button>
<script nonce="{nonce}">
const partida = {datos};
document.getElementById("avisar").addEventListener("click", () => alert("Avisamos a la tintorera"));
</script>
```

Adding `'unsafe-inline'` so that the button works is not valid: with a nonce, browsers ignore it, and without a nonce it allows someone else’s code too.

```python
    def test_todas_las_respuestas_llevan_las_cabeceras(self):
        self.con.execute("CREATE TRIGGER roto BEFORE UPDATE ON filtro BEGIN SELECT RAISE(ABORT, 'roto'); END")
        for metodo, camino, datos, codigo in [("GET", "/partida", {"id": "1"}, 200), ("GET", "/partida", {"id": "99"}, 404),
                                              ("GET", "/nada", {}, 404), ("GET", "/mi-filtro", {}, 200),
                                              ("POST", "/filtro", {"color": "x"}, 500)]:
            with self.subTest(camino=camino, codigo=codigo):
                recibido, cuerpo, cabeceras = self.pedir(metodo, camino, **datos)
                self.assertEqual(recibido, codigo)
                self.assertEqual(cabeceras.get("X-Content-Type-Options"), "nosniff")
                politica = cabeceras.get("Content-Security-Policy", "")
                self.assertRegex(politica, "script-src '(nonce-|none)")
                self.assertNotIn("unsafe-inline", politica)

    def test_el_nonce_cambia_en_cada_respuesta(self):
        paginas = [self.pedir("GET", "/partida", id="1")[1] for vez in range(3)]
        self.assertEqual(len({Lector(pagina).atributos("script")["nonce"] for pagina in paginas}), 3)

    def test_la_pagina_anda_con_la_politica(self):
        codigo, cuerpo, cabeceras = self.pedir("GET", "/partida", id="1")
        pagina = Lector(cuerpo)
        nonce = pagina.atributos("script")["nonce"]
        self.assertIn(f"'nonce-{nonce}'", cabeceras.get("Content-Security-Policy", ""))
        for etiqueta, atributos in pagina.etiquetas:
            self.assertEqual([a for a in atributos if a.startswith("on")], [], etiqueta)
        self.assertRegex(pagina.textos["script"], r"addEventListener|\.onclick\s*=")
```

| Fault | The one that notices it |
| --- | --- |
| The report-only header | `test_todas_las_respuestas_llevan_las_cabeceras` |
| The headers, only with `200` | `test_todas_las_respuestas_llevan_las_cabeceras` |
| The fixed nonce | `test_el_nonce_cambia_en_cada_respuesta` |
| The button with `onclick` | `test_la_pagina_anda_con_la_politica` |

**The question.** The policy prevents the code written in the note from running. It does not prevent the note from adding tags: a heading, a link or an image from someone else show as if they were the mill’s own. That is why it is escaped all the same.

**Objective 5 is “achieved”** if these three tests pass with your program, if yours notice the four faults in the table and if your answer says both things: that the code does not run and that someone else’s content still shows as the mill’s own.

## 6. How to go on

- **<!-- con-niveles All the objectives of your version--><!-- sin-niveles -->All five objectives<!-- /sin-niveles --> “achieved”:** the challenge is complete. Keep your work.
- **Any “not yet”:** fix it and repeat the part it belongs to. If you needed to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** write its case as a test and run it with both programs. What it gives is what counts.

> **Source:** the case, the programs, the solution and the tests are our own. The results come from running them with Python 3.14 on Linux. The contexts of a page and the list of schemes, from [Cross Site Scripting Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html); calling a program without a shell and with `--`, from [OS Command Injection Defense](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html); both by OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summarised in our own words.
