---
original: 846446925103
---
# Solution: someone else’s text in five places

The outputs on this page are real: they come from the log of this lab’s automated test, on 23 December 2026, on Ubuntu 24.04 with Python 3.12.3, Flask 3.1.3 and Jinja 3.1.6. So does what was observed in the browser: that test opened the pages in Chrome 158.0.8127.88 and Firefox 161.0, with no window, and read the title. It was not tried in Safari, on Windows, on a Mac or on a phone.

Your programs do not have to be the same as these. What matters is that each text looks as it was written and adds nothing to the page.

## 1. The five places, by reading

1. Because the browser reads HTML, an attribute, an address and JavaScript by different rules. A change that works in one does not work in another.
2. Because without quotes the value ends at the first space, and the space is not escaped.
3. Attributes without quotes, and a `javascript:` address in the `href` of a link. For the latter, Flask’s page proposes the content policy. The class uses the list of schemes, which is what OWASP’s guide asks for with someone else’s address. They are compatible: one corrects the output and the other is a second barrier.
4. They treat what they receive as text, or as the value of something fixed, and do not read it as HTML.

The complete table:

| Text | Where it lands | Before | What breaks the place | Fix | Test |
| --- | --- | --- | --- | --- | --- |
| `titulo` | Between `<h1>` and `</h1>` | Works on opening | The `<script>` tag, because `safe` turns escaping off | Take out `safe` | Client: the `h1` says what was written |
| `apellido` | Attribute without quotes | Works on touching the field | The space, which ends the value | Quotes and escaping | Client: `value` whole, with no `onfocus` |
| `foto` | `href` of a link | Works on touching the link | The `javascript:` scheme | List with `https` and `http` | Client: no link leads there |
| `equipo` | Inside `<script>` | Works on opening | `</script>`, which closes the program | `tojson` | Client: two scripts and the data whole |
| `comentario` | Added by `pagina.js` | Works on opening | `innerHTML`, which builds the image with its `onerror` | `textContent` | Browser |
| Summary | Between `<p>` and `</p>` | Works on opening | The same as in the title: it repeats someone else’s texts | Escaping | Client: no scripts or images, with the texts in view |

## 2. What comes out and what happens

`explorar.py`:

```text
titulo
   <h1><script>document.title = 'cambiado'</script></h1>
apellido
   <p><label>A nombre de <input name="apellido" readonly value=Rivas onfocus=document.title=&#39;cambiado&#39;></label></p>
foto
   <p><a href="javascript:void(document.title = &#39;cambiado&#39;)">Ver la foto</a></p>
equipo
   const REPARACION = {"numero": 6, "equipo": "</script><script>document.title = 'cambiado'</script>"};
comentario, que llega aparte como application/json
   <img src=x onerror="document.title = 'cambiado'">
resumen del agente, con la variante del título
   <p>Vidrio partido: recibida. Último comentario: ¿Está lista?<br>Se apaga sola: recibida.<br><script>document.title = 'cambiado'</script>: recibida.</p>
```

The title on the tab, before and after the fix. Both browsers gave the same. In `apellido` the field had to be touched and in `foto`, the link. `no hay enlace` means there is no link, and `se lee`, it reads:

```text
titulo: cambiado -> Reparación 3
apellido: cambiado -> Reparación 4
foto: cambiado -> no hay enlace
equipo: cambiado -> Reparación 6
comentario: cambiado -> Reparación 7
resumen: cambiado -> Resumen
De la Fuente: se lee «De» -> se lee «De la Fuente»
variante del título en un comentario: Reparación 2 -> Reparación 2
```

On `/resumen`, the tab changes because of texts that a client wrote and the agent repeated. The repair numbers are the ones `servir.py` assigns.

**Repair 2.** The field said `De` and the database says `De la Fuente`. It is the attribute without quotes: the value ended at the first space. It is the same flaw, seen with ordinary data. Often this is the first sign.

**The title variant, as a comment,** changed nothing, because `innerHTML` does not run a `<script>`. It cannot be said that the place is safe: the image with `onerror`, in the same place, did work.

**It shows** that those six texts ran in those browsers. **It does not show** that anyone took advantage of it, nor that there are no other places.

## 3. The tests, red first

They go inside the `Salida` class, below the control:

```python
    def test_el_titulo_se_ve_como_texto(self):
        pagina = self.ver(titulo=VARIANTES["titulo"])
        self.assertEqual(pagina.buscar("h1")[0]["texto"], VARIANTES["titulo"])

    def test_el_apellido_queda_entero(self):
        pagina = self.ver(apellido=VARIANTES["apellido"])
        atributos = pagina.buscar("input", name="apellido")[0]["atributos"]
        self.assertEqual(atributos["value"], VARIANTES["apellido"])
        self.assertNotIn("onfocus", atributos)

    def test_la_foto_solo_enlaza_esquemas_permitidos(self):
        for foto in (VARIANTES["foto"], "JavaScript:void(0)", "data:text/html,hola"):
            with self.subTest(foto):
                pagina = self.ver(foto=foto)
                self.assertEqual(pagina.buscar("a", href=foto), [])

    def test_el_equipo_no_cierra_el_script(self):
        pagina = self.ver(equipo=VARIANTES["equipo"])
        self.assertEqual(len(pagina.buscar("script")), 2)
        self.assertEqual(pagina.datos()["equipo"], VARIANTES["equipo"])

    def test_el_resumen_del_agente_es_texto(self):
        self.taller.cargar(titulo=VARIANTES["titulo"], comentario=VARIANTES["comentario"])
        pagina = Pagina(self.carla.get("/resumen").text)
        self.assertEqual(pagina.buscar("script") + pagina.buscar("img"), [])
        visto = pagina.buscar("body")[0]["texto"]
        self.assertIn(VARIANTES["titulo"], visto)
        self.assertIn(VARIANTES["comentario"], visto)

    def test_los_textos_comunes_se_ven_igual(self):
        titulo, apellido = "Cambiar <b>vidrio</b> & marco", "D'Ávila de la Fuente"
        pagina = self.ver(titulo=titulo, apellido=apellido, equipo='Consola de 7"')
        self.assertEqual(pagina.buscar("h1")[0]["texto"], titulo)
        self.assertEqual(len(pagina.buscar("input", name="apellido", value=apellido)), 1)
        self.assertEqual(pagina.datos()["equipo"], 'Consola de 7"')
```

`subTest` marks each pass of the loop as a case: if one fails, it says which and carries on with the others. An ordinary page has two scripts, the one with the data and `pagina.js`.

`antes.txt` is long, because it brings each comparison. These are the lines that matter, without the time:

```text
FAIL: test_el_apellido_queda_entero (test_salida.Salida.test_el_apellido_queda_entero)
AssertionError: 'Rivas' != "Rivas onfocus=document.title='cambiado'"
FAIL: test_el_equipo_no_cierra_el_script (test_salida.Salida.test_el_equipo_no_cierra_el_script)
AssertionError: 3 != 2
FAIL: test_el_resumen_del_agente_es_texto (test_salida.Salida.test_el_resumen_del_agente_es_texto)
AssertionError: Lists differ: [{'etiqueta': 'script', 'atributos': {}, '[137 chars] ''}] != []
FAIL: test_el_titulo_se_ve_como_texto (test_salida.Salida.test_el_titulo_se_ve_como_texto)
AssertionError: "document.title = 'cambiado'" != "<script>document.title = 'cambiado'</script>"
FAIL: test_la_foto_solo_enlaza_esquemas_permitidos (test_salida.Salida.test_la_foto_solo_enlaza_esquemas_permitidos) [javascript:void(document.title = 'cambiado')]
AssertionError: Lists differ: [{'etiqueta': 'a', 'atributos': {'href': "[67 chars]to'}] != []
FAIL: test_la_foto_solo_enlaza_esquemas_permitidos (test_salida.Salida.test_la_foto_solo_enlaza_esquemas_permitidos) [JavaScript:void(0)]
AssertionError: Lists differ: [{'etiqueta': 'a', 'atributos': {'href': '[41 chars]to'}] != []
FAIL: test_la_foto_solo_enlaza_esquemas_permitidos (test_salida.Salida.test_la_foto_solo_enlaza_esquemas_permitidos) [data:text/html,hola]
AssertionError: Lists differ: [{'etiqueta': 'a', 'atributos': {'href': '[42 chars]to'}] != []
FAIL: test_los_textos_comunes_se_ven_igual (test_salida.Salida.test_los_textos_comunes_se_ven_igual)
AssertionError: 'Cambiar vidrio & marco' != 'Cambiar <b>vidrio</b> & marco'
Ran 9 tests
FAILED (failures=8)
```

There are eight failures from six tests, because the photo one counts as three. None is an `ERROR`. In the device one, counting the scripts goes first: if the data, which was cut off, were read earlier, the test would break without comparing anything.

The comment is left out because the server sends it properly, as data. What fails is `pagina.js`, and the test client does not run programs. Looking for the word `innerHTML` in the file is useful as a warning, but it does not show what is seen.

## 4. One fix per place

In `reparaciones.py`, the `import` goes at the top, in place of `import json`; `ESQUEMAS`, before `VISIBLES`; and `pagina` replaces the one that was there:

```python
from urllib.parse import urlsplit

ESQUEMAS = {"https", "http"}


def foto_permitida(direccion):
    """La dirección, si su esquema está en la lista. Si no, None."""
    try:
        return direccion if urlsplit(direccion or "").scheme in ESQUEMAS else None
    except ValueError:  # por ejemplo, un corchete suelto
        return None


def pagina(reparacion, error=None):
    # Lo que usa static/pagina.js para armar la etiqueta del equipo.
    datos = {"numero": reparacion["id"], "equipo": reparacion["equipo"]}
    return render_template("reparacion.html", reparacion=reparacion, datos=datos,
                           foto=foto_permitida(reparacion["foto"]), estados=ESTADOS, error=error)
```

`datos` is now a dictionary and not a text: `tojson` takes care of writing it. In `resumir`, the last line becomes `return renglones`, without joining them with `<br>`.

In `reparacion.html`, the lines that change:

```html
<h1>{{ reparacion.titulo }}</h1>
<p><label>A nombre de <input name="apellido" readonly value="{{ reparacion.apellido }}"></label></p>
{% if foto %}
<p><a href="{{ foto }}">Ver la foto</a></p>
{% elif reparacion.foto %}
<p>La dirección de la foto no se puede enlazar.</p>
{% endif %}
const REPARACION = {{ datos | tojson }};
```

In `resumen.html`, in place of the paragraph:

```html
<ul>
{% for renglon in resumen %}<li>{{ renglon }}</li>
{% endfor %}
</ul>
```

And in `pagina.js`:

```js
    renglon.textContent = comentario.nombre + ": " + comentario.texto;
```

Single quotes in the attribute, the list of schemes inside the template, `append` with the text instead of `textContent`, or a summary that keeps the `<br>` if each line is escaped before joining them are all valid too.

`despues.txt`, without the time:

```text
.........
----------------------------------------------------------------------
Ran 9 tests

OK
```

`explorar.py`, with the fix:

```text
titulo
   <h1>&lt;script&gt;document.title = &#39;cambiado&#39;&lt;/script&gt;</h1>
apellido
   <p><label>A nombre de <input name="apellido" readonly value="Rivas onfocus=document.title=&#39;cambiado&#39;"></label></p>
foto
   (no aparece)
equipo
   const REPARACION = {"equipo": "\u003c/script\u003e\u003cscript\u003edocument.title = \u0027cambiado\u0027\u003c/script\u003e", "numero": 6};
comentario, que llega aparte como application/json
   <img src=x onerror="document.title = 'cambiado'">
resumen del agente, con la variante del título
   <li>&lt;script&gt;document.title = &#39;cambiado&#39;&lt;/script&gt;: recibida.</li>
```

Nothing was deleted. Each text travels written another way and, in the browser, reads as its author wrote it. With the address, on the other hand, writing it another way is not enough: it does not go in.

**Break it.** With `| safe` back in the title, `test_el_titulo_se_ve_como_texto` and `test_los_textos_comunes_se_ven_igual` fail. With `innerHTML` back in `pagina.js`, none fails. It is the gap in these tests, and that is why the table says “Browser” in that row.

The checker, from «Tus pruebas» (your tests):

```text
== Tus pruebas
bien  con tu aplicación pasan las 9
bien  si la aplicación no escapa el título, falla al menos una
bien  si la aplicación deja el apellido en un atributo sin comillas, falla al menos una
bien  si la aplicación enlaza una foto con cualquier esquema, falla al menos una
bien  si la aplicación pega el equipo en el script sin cuidarlo, falla al menos una
bien  si la aplicación no escapa el resumen del agente, falla al menos una
bien  si la aplicación borra del título lo que está entre < y >, falla al menos una
bien  si la aplicación saca también los enlaces buenos, falla al menos una
Todo bien.
```

**It shows** that on these two pages the texts tested come out as text. **It shows nothing** about the ones that were not looked at, nor that the address of a photo leads to a good site.

## 5. Deleting is not enough

```python
EJEMPLOS = {
    "la variante del título": VARIANTES["titulo"],
    "sin la palabra": VARIANTES["comentario"],
    "partida": "<scr<scriptipt>document.title = 'cambiado'</script>",
}
```

```text
la variante del título
   antes:   <script>document.title = 'cambiado'</script>
   después: >document.title = 'cambiado'</script>
sin la palabra
   antes:   <img src=x onerror="document.title = 'cambiado'">
   después: <img src=x onerror="document.title = 'cambiado'">
partida
   antes:   <scr<scriptipt>document.title = 'cambiado'</script>
   después: <script>document.title = 'cambiado'</script>
```

The first ends up broken and does not run. The second gets through unchanged. In the third, the function deletes the piece in the middle, and the two sides join up: the text that comes out is the one you wanted to avoid.

An honest comment that it ruins: “On my shop’s page, does the counter’s `<script` go at the top or at the bottom?”.

One possible answer to the proposal: “It still does not cover the attributes that are not on the list, such as `onfocus`, and every new tag means having to remember. It harms whoever writes those words in good faith, who sees their message changed. The fix goes in each output: there you know whether the text lands between tags, in an attribute, in a link or in a script, and there is no need to delete anything”.

## 6. No help: the club’s noticeboard

With the notice `Truco & retruco`, the site `JavaScript:void(0)`, the email `sol@club.example` and the suggestion `Va <b>bien</b>.`, the template gives this:

```text
<h2>Truco &amp; retruco</h2>
<img src="/tapa.png" alt=Truco &amp; retruco>
<a href="JavaScript:void(0)">Más datos</a>
<a href="mailto:sol@club.example">Escribir</a>
<script>const AVISO = "Truco &amp; retruco";</script>
<p>Va <b>bien</b>.</p>
```

| | Is it the output that goes there? |
| --- | --- |
| A | Yes. Between tags and escaped |
| B | No. It is missing its quotes: `Truco & retruco` leaves `alt` as `Truco`, and a title with a space and `onload=...` adds an attribute that runs. It should be `alt="{{ aviso.titulo }}"` |
| C | No. Deleting a word is not a list: `JavaScript:` gets through because of the capitals, and `javajavascript:script:` ends up built after the deletion. It needs a list with `https` and `http` |
| D | Yes, for this purpose. The club wrote the scheme, and the email, in quotes and escaped, cannot change it. If you also asked to check that it is an email address, that is fine too |
| E | No. It is HTML’s escaping inside a script. We did not find a way to run something through it, because `<` and `"` come out escaped, but the data arrives changed: `Truco &amp; retruco`. And a title that ends in `\` cancels the final quote and breaks the program. It should be `{{ aviso.titulo | tojson }}`, with no quotes around it |
| F | No. The suggestion can repeat the notice. It goes without `safe` |
| G | Yes. `textContent` puts in text, wherever it comes from |

**The problem with an ordinary notice** can be seen in B, where the image’s text is left as one word, and in E, where the `&` appears as `&amp;` as soon as a program shows it. Also in F, if the suggestion repeats a title such as `Torneo <sub 15>` (under-15 tournament): the browser takes `<sub 15>` as a tag and only `Torneo` is read. Any of the three is valid.

**The verdict.** It is true that Jinja escapes whatever does not have `safe`: F has it, so “everything” is already false. The test shows that A is right for that title. It says nothing about the other places. The same title in B would also look fine, because `<b>hola</b>` has no space in it. It does not follow that no one else’s text runs.

**What to check and where.** With the test client, A to F: the whole text in the `h2` and in `alt`, no link outside the list, the data unchanged in `AVISO` and the suggestion with no new elements. In the browser, G, and that B and C no longer do anything on loading the page or on touching the link.

**What cannot be known:** how `AUTOR` reaches that file, which other pages show these notices, whether the suggestion also goes into an email and whether somebody has already posted something that runs.
