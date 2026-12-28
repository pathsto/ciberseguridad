Va en el mismo orden que la consigna: podés leer una parte y corregir la tuya antes de seguir. Si usás un asistente, también te sirve para revisar lo que te diga.<!-- con-niveles  En la versión esencial cuentan las partes 1, 2 y 3.-->

## 1. Los lugares

Son cuatro:

| Ruta | Quién escribió el texto | Pedido | Qué pasa |
| --- | --- | --- | --- |
| `/buscar` | Quien busca, recién | `texto="' OR publica = 0 --"` | Aparece `Receta nueva`, que no es pública. Y `texto="d'Á"`, una búsqueda correcta, da `500` |
| `/lista` | Quien pide la lista, recién | `orden="kilos LIMIT 1"` | Trae una sola partida: la base obedeció el `LIMIT` |
| `/mi-filtro` | Quien guardó el filtro, otro día | `POST /filtro` con `color="' OR publica = 0 --"`, y después `GET /mi-filtro` | Aparece `Receta nueva` |
| `/rotulo` | La tintorera, al cargar la partida | Cargar `nombre="Gris & echo HOLA"` y pedir su rótulo | La shell ejecuta `echo HOLA` |

En `/rotulo` hay una segunda manera. Con `nombre="Gris --muestra"`, el rótulo sale con `MUESTRA GRATIS`: `rotulo.py` leyó una parte del nombre como una opción suya. Pasa también con `--muestra` o `-Cielo-`, que dan `500`.

Los renglones son los cuatro que arman la orden con una `f` adelante: los tres `con.execute(f"…")` de `/buscar`, `/lista` y `/mi-filtro`, y `orden = f'…'` en `/rotulo`.

**Están bien** `POST /partida` y `POST /filtro`: guardan con `?`. La falla del filtro nace en `/mi-filtro`, que lee el color y lo pega en otra consulta. El comentario «sale de nuestra base» es cierto y no alcanza: a la base lo escribió otra persona.

**El objetivo 1 queda en «logrado»** si encontraste los cuatro y las dos maneras de `/rotulo`, cada uno con su pedido, lo que pasó y su renglón. Si pusiste la falla del filtro en `POST /filtro`, todavía no: seguí el texto hasta donde se mezcla.

## 2. El arreglo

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

En la búsqueda, los `%` se agregan al valor y no a la consulta. En la lista, lo que entra en la consulta es un texto del programa, elegido con lo que llegó. En el rótulo, cada elemento de la lista llega entero, sin shell, y el `--` avisa que lo que sigue ya no son opciones.

**También vale:** dos consultas escritas enteras, una por cada orden, elegidas con un `if`; o usar el orden por nombre cuando llega otra cosa.

**No vale:**

| Arreglo | Por qué no |
| --- | --- |
| Borrar los apóstrofos, o duplicarlos a mano | Borrarlos cambia el texto. Duplicarlos deja el dato pegado en la orden, y alcanza con olvidarse una vez |
| `ORDER BY ?` | No da error y no ordena: compara todas las filas con el mismo texto |
| Rechazar nombres con `&`, `;` o guiones | La regla 2 dice que valen |
| Limpiar el color al guardarlo en `/filtro` | Lo que ya estaba guardado sigue igual, y `/mi-filtro` sigue pegándolo |
| Dejar la shell y poner comillas alrededor del nombre | Un nombre con comillas las cierra |
| La lista sin `--` | `--muestra` y `-Cielo-` siguen leyéndose como opciones |

**El objetivo 2 queda en «logrado»** si las cuatro primeras pruebas de la parte 3, desde `test_buscar_no_obedece` hasta `test_el_rotulo_muestra_el_nombre_como_es`, pasan con tu programa, y si en las tres consultas y en el rótulo no queda ningún texto ajeno pegado en la orden.

## 3. Las pruebas

Estas van adentro de la clase `Pruebas`. **Copialas a otro archivo, `pruebas-solucion.py`, con el mismo comienzo y el mismo final que `pruebas.py`, y correlas también contra tu programa.** Las que siguen en las partes 4 y 5 van en el mismo archivo.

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

Con el programa recibido fallan las cuatro. Con el corregido pasan.

**Para probar tus pruebas,** volvé a poner una falla por vez en tu programa. Cada una tiene que hacer fallar a alguna:

| Falla | La que la nota acá |
| --- | --- |
| `/buscar` pega el texto en la consulta | `test_buscar_no_obedece` |
| `/buscar` borra los apóstrofos | `test_buscar_no_obedece`, con `d'Á` |
| `/lista` pega el orden | `test_el_orden_sale_de_una_lista` |
| `/lista` usa `ORDER BY ?` | `test_el_orden_sale_de_una_lista`, en los dos órdenes correctos |
| `/mi-filtro` pega el color guardado | `test_el_filtro_guardado_no_obedece` |
| `/rotulo` usa la shell | `test_el_rotulo_muestra_el_nombre_como_es` |
| `/rotulo` usa la lista sin `--` | `test_el_rotulo_muestra_el_nombre_como_es`, con `--muestra` y `-Cielo-` |

**El objetivo 3 queda en «logrado»** si tus pruebas fallan con el programa recibido por la falla que buscan, pasan con el tuyo y notan las siete de la tabla. No hace falta que cada prueba compruebe todo: cuenta lo que notan juntas.

## 4. La página<!-- con-niveles  (para profundizar)-->

El título de la pestaña y el `<h1>` están bien. Los cuatro lugares son estos:

| Lugar | Qué pasa | Cómo queda |
| --- | --- | --- |
| La nota, en `<p>` | Se pega sin escapar: una etiqueta escrita en la nota pasa a ser de la página | `escapar(fila["nota"])` |
| El color, en `alt={color}` | Se escapa, pero no hay comillas: con `rojo onmouseover=…`, el espacio termina el valor y empieza otro atributo | `alt="{color}"`, y sigue escapado |
| El taller, en `href` | Se escapa, y `javascript:…` no tiene ningún signo para escapar | Se mira el esquema: `https`, `http` o sin enlace |
| Los datos, en `<script>` | `json.dumps` no cambia `</script>`, y ese texto cierra el bloque | `para_script(…)` |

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

Sacar `javascript:` de una lista de prohibidos no alcanza: queda `data:`, y una mayúscula o un espacio adelante pueden pasar por al lado. Usar `escapar` adentro del script tampoco: el nombre llega con `&#x27;` escrito en lugar del apóstrofo.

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

**El objetivo 4 queda en «logrado»** si estas cuatro pruebas pasan con tu programa y si tenés una prueba propia por lugar que falla con el programa recibido. Por lo menos una comprueba que un texto correcto, con `&` o `<`, se ve como se escribió.

## 5. La segunda capa<!-- con-niveles  (para profundizar)-->

La política recibida no bloquea por tres motivos, y un cuarto la rompe:

- la cabecera es la de solo aviso, `Content-Security-Policy-Report-Only`;
- el nonce se inventa una vez, cuando arranca el programa. Quien lea una página ya lo conoce;
- viaja solo en la página que sale bien. Un `404` sale sin nada;
- el botón usa `onclick`. Con la política puesta, el navegador lo bloquea.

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

En la página cambian el botón, que queda sin `onclick`, y el script:

```text
<button id="avisar">Avisar</button>
<script nonce="{nonce}">
const partida = {datos};
document.getElementById("avisar").addEventListener("click", () => alert("Avisamos a la tintorera"));
</script>
```

Agregar `'unsafe-inline'` para que ande el botón no vale: con un nonce, los navegadores lo ignoran, y sin nonce permite también el código ajeno.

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

| Falla | La que la nota |
| --- | --- |
| La cabecera de solo aviso | `test_todas_las_respuestas_llevan_las_cabeceras` |
| Las cabeceras, solo con `200` | `test_todas_las_respuestas_llevan_las_cabeceras` |
| El nonce fijo | `test_el_nonce_cambia_en_cada_respuesta` |
| El botón con `onclick` | `test_la_pagina_anda_con_la_politica` |

**La pregunta.** La política evita que se ejecute el código escrito en la nota. No evita que la nota agregue etiquetas: un título, un enlace o una imagen ajenos se ven como si fueran de la hilandería. Por eso se escapa igual.

**El objetivo 5 queda en «logrado»** si estas tres pruebas pasan con tu programa, si las tuyas notan las cuatro fallas de la tabla y si tu respuesta dice las dos cosas: que el código no se ejecuta y que el contenido ajeno se sigue viendo como propio.

## 6. Cómo seguir

- **<!-- con-niveles Todos los objetivos de tu versión--><!-- sin-niveles -->Los cinco objetivos<!-- /sin-niveles --> en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que le toca. Si necesitaste copiar la solución, cerrala y volvé a escribirla otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** escribí su caso como prueba y correlo con los dos programas. Vale lo que da.

> **Fuente:** el caso, los programas, la solución y las pruebas son propios. Los resultados salen de correrlos con Python 3.14 en Linux. Los contextos de una página y la lista de esquemas, de [Cross Site Scripting Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html); llamar a un programa sin shell y con `--`, de [OS Command Injection Defense](https://cheatsheetseries.owasp.org/cheatsheets/OS_Command_Injection_Defense_Cheat_Sheet.html); las dos de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias.
