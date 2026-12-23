# Solución: un texto ajeno en cinco lugares

Las salidas de esta página son reales: salen del registro de la prueba automática de este laboratorio, el 23 de diciembre de 2026, en Ubuntu 24.04 con @@VERSIONES@@. Lo observado en el navegador también: esa prueba abrió las páginas en @@NAVEGADORES@@, sin ventana, y leyó el título. No se probó en Safari, en Windows, en Mac ni en un teléfono.

Tus programas no tienen que ser iguales a estos. Importa que cada texto se vea como se escribió y que no agregue nada a la página.

## 1. Los cinco lugares, leídos

1. Porque el navegador lee con reglas distintas el HTML, un atributo, una dirección y JavaScript. Un cambio que sirve en uno no sirve en otro.
2. Porque sin comillas el valor termina en el primer espacio, y el espacio no se escapa.
3. De los atributos sin comillas y de una dirección `javascript:` en el `href` de un enlace. Para este último, la página de Flask propone la política de contenido. La clase usa la lista de esquemas, que es lo que pide la guía de OWASP para una dirección ajena. Son compatibles: una corrige la salida y la otra es una segunda barrera.
4. Tratan lo que reciben como texto, o como el valor de algo fijo, y no lo leen como HTML.

La tabla completa:

| Texto | Dónde cae | Antes | Qué rompe el lugar | Arreglo | Prueba |
| --- | --- | --- | --- | --- | --- |
| `titulo` | Entre `<h1>` y `</h1>` | Funciona al abrir | La etiqueta `<script>`, porque `safe` apaga el escape | Sacar `safe` | Cliente: el `h1` dice lo que se escribió |
| `apellido` | Atributo sin comillas | Funciona al tocar el campo | El espacio, que termina el valor | Comillas y escape | Cliente: `value` entero, sin `onfocus` |
| `foto` | `href` de un enlace | Funciona al tocar el enlace | El esquema `javascript:` | Lista con `https` y `http` | Cliente: ningún enlace lleva ahí |
| `equipo` | Dentro de `<script>` | Funciona al abrir | `</script>`, que cierra el programa | `tojson` | Cliente: dos scripts y el dato entero |
| `comentario` | Lo agrega `pagina.js` | Funciona al abrir | `innerHTML`, que arma la imagen con su `onerror` | `textContent` | Navegador |
| Resumen | Entre `<p>` y `</p>` | Funciona al abrir | Lo mismo que en el título: repite textos ajenos | Escape | Cliente: sin scripts ni imágenes, con los textos a la vista |

## 2. Lo que sale y lo que pasa

`explorar.py`:

```text
@@EXPLORAR1@@
```

El título de la pestaña, antes y después del arreglo. Los dos navegadores dieron lo mismo. En `apellido` hubo que tocar el campo y en `foto`, el enlace:

```text
@@TITULOS@@
```

En `/resumen`, la pestaña cambia por textos que escribió una clienta y repitió el agente. Los números de reparación son los que asigna `servir.py`.

**La reparación 2.** El campo decía `De` y en la base dice `De la Fuente`. Es el atributo sin comillas: el valor terminó en el primer espacio. Es la misma falla, vista con un dato común. Muchas veces la primera señal es esta.

**La variante del título, como comentario,** no cambió nada, porque `innerHTML` no ejecuta un `<script>`. No se puede decir que el lugar sea seguro: la imagen con `onerror`, en el mismo lugar, sí funcionó.

**Demuestra** que esos seis textos se ejecutaron en esos navegadores. **No demuestra** que alguien lo haya aprovechado, ni que no haya otros lugares.

## 3. Las pruebas, primero en rojo

Van adentro de la clase `Salida`, debajo del control:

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

`subTest` marca cada vuelta del bucle como un caso: si uno falla, dice cuál y sigue con los demás. Una página común tiene dos scripts, el de los datos y `pagina.js`.

`antes.txt` es largo, porque trae cada comparación. Estos son los renglones que importan, sin el tiempo:

```text
@@ROJO@@
```

Son ocho fallas de seis pruebas, porque la de la foto cuenta tres. Ninguna es `ERROR`. En la del equipo, contar los scripts va primero: si se leyeran antes los datos, que quedaron cortados, la prueba se rompería sin comparar nada.

El comentario queda afuera porque el servidor lo manda bien, como dato. Lo que falla es `pagina.js`, y el cliente de prueba no ejecuta programas. Buscar la palabra `innerHTML` en el archivo sirve de aviso, pero no muestra qué se ve.

## 4. Un arreglo por lugar

En `reparaciones.py`, el `import` va arriba, en lugar de `import json`; `ESQUEMAS`, antes de `VISIBLES`; y `pagina` reemplaza a la que había:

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

`datos` ahora es un diccionario y no un texto: de escribirlo se ocupa `tojson`. En `resumir`, la última línea pasa a ser `return renglones`, sin unirlos con `<br>`.

En `reparacion.html`, los renglones que cambian:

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

En `resumen.html`, en lugar del párrafo:

```html
<ul>
{% for renglon in resumen %}<li>{{ renglon }}</li>
{% endfor %}
</ul>
```

Y en `pagina.js`:

```js
    renglon.textContent = comentario.nombre + ": " + comentario.texto;
```

También valen las comillas simples en el atributo, la lista de esquemas dentro de la plantilla, `append` con el texto en lugar de `textContent`, o un resumen que conserve los `<br>` si cada renglón se escapa antes de unirlos.

`despues.txt`, sin el tiempo:

```text
@@VERDE@@
```

`explorar.py`, con el arreglo:

```text
@@EXPLORAR2@@
```

No se borró nada. Cada texto viaja escrito de otra manera y, en el navegador, se lee como lo escribió su autora. En la dirección, en cambio, no alcanza con escribirla de otra manera: no va.

**Rompelo.** Con `| safe` otra vez en el título fallan `test_el_titulo_se_ve_como_texto` y `test_los_textos_comunes_se_ven_igual`. Con `innerHTML` otra vez en `pagina.js` no falla ninguna. Es el hueco de estas pruebas, y por eso la tabla dice «Navegador» en ese renglón.

El verificador, desde «Tus pruebas»:

```text
@@CHECK@@
```

**Demuestra** que en estas dos páginas los textos probados salen como texto. **No demuestra** nada de las que no se miraron, ni que la dirección de una foto lleve a un sitio bueno.

## 5. Borrar no alcanza

```python
EJEMPLOS = {
    "la variante del título": VARIANTES["titulo"],
    "sin la palabra": VARIANTES["comentario"],
    "partida": "<scr<scriptipt>document.title = 'cambiado'</script>",
}
```

```text
@@BORRAR@@
```

El primero queda roto y no se ejecuta. El segundo pasa sin cambios. En el tercero, la función borra el pedazo del medio, y los dos costados se juntan: el texto que sale es el que se quería evitar.

Un comentario honesto que arruina: «En la página de mi negocio, ¿el `<script` del contador va arriba o abajo?».

Una respuesta posible a la propuesta: «Sigue sin cubrir los atributos que no están en la lista, como `onfocus`, y cada etiqueta nueva obliga a acordarse. Perjudica a quien escribe esas palabras de buena fe, que ve su mensaje cambiado. El arreglo va en cada salida: ahí se sabe si el texto cae entre etiquetas, en un atributo, en un enlace o en un script, y no hace falta borrar nada».

## 6. Sin ayuda: la cartelera del club

Con el aviso `Truco & retruco`, el sitio `JavaScript:void(0)`, el correo `sol@club.example` y la sugerencia `Va <b>bien</b>.`, la plantilla da esto:

```text
@@CLUB@@
```

| | ¿Es la salida que va? |
| --- | --- |
| A | Sí. Entre etiquetas y escapado |
| B | No. Le faltan las comillas: `Truco & retruco` deja `alt` en `Truco`, y un título con un espacio y `onerror=...` agrega un atributo que ejecuta. Va `alt="{{ aviso.titulo }}"` |
| C | No. Borrar una palabra no es una lista: `JavaScript:` pasa por la mayúscula, y `javajavascript:script:` queda armado después de borrar. Va una lista con `https` y `http` |
| D | Sí, para esto. El esquema lo escribió el club, y el correo, entre comillas y escapado, no lo puede cambiar. Si además pediste comprobar que sea un correo, también está bien |
| E | No. Es el escape de HTML dentro de un script. No encontramos cómo ejecutar algo por ahí, porque `<` y `"` salen escapados, pero el dato llega cambiado: `Truco &amp; retruco`. Y un título que termine en `\` anula la comilla final y rompe el programa. Va `{{ aviso.titulo | tojson }}`, sin comillas alrededor |
| F | No. La sugerencia puede repetir el aviso. Va sin `safe` |
| G | Sí. `textContent` pone texto, venga de donde venga |

**El problema con un aviso común** se ve en B, donde el texto de la imagen queda en una palabra, y en E, donde el `&` aparece como `&amp;` en cuanto un programa lo muestre. Cualquiera de las dos vale.

**El dictamen.** Es cierto que Jinja escapa lo que no tiene `safe`: F lo tiene, así que «todo» ya es falso. La prueba muestra que A está bien para ese título. No dice nada de los otros lugares. El mismo título en B también se vería sin problemas, porque `<b>hola</b>` no tiene ningún espacio. No se sigue que ningún texto ajeno se ejecute.

**Qué comprobar y dónde.** Con el cliente de prueba, A a F: el texto entero en el `h2` y en `alt`, ningún enlace fuera de la lista, el dato igual en `AVISO` y la sugerencia sin elementos nuevos. En el navegador, G, y que B y C ya no hagan nada al cargar la página o al tocar el enlace.

**Qué no se puede saber:** cómo llega `AUTOR` a ese archivo, qué otras páginas muestran estos avisos, si la sugerencia va también a un correo y si alguien ya publicó algo que se ejecute.
