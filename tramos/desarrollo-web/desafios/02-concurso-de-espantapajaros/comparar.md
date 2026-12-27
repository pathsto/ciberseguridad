Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

## 1. Qué pasa hoy

| | Contesta | Qué ve la persona | Filas nuevas |
| --- | --- | --- | --- |
| a | 200, dos veces | «Listo, quedó anotado.» | **Dos** iguales: `Pepa, Paja, 200` |
| b | 200 | «Listo, quedó anotado.» | Una, con tres espacios de nombre y material `Cartón` |
| c | 500 | Un error del servidor | Ninguna |
| d | 500 | Un error del servidor | Ninguna |
| e | 400 | Un error que no dice qué campo falta | Ninguna |
| f | 200 | El formulario con un solo motivo, «Escribí un nombre.» | Ninguna |
| g | 200 | Una ficha en blanco: «Es de y mide cm.» | Ninguna |
| h | 200 | El título y nada más | Ninguna |

- **a.** La página de «listo» es la respuesta al `POST`. Recargarla lo repite.
- **b.** Tres espacios no son un texto vacío, y `Cartón` no es `Plástico`. La regla dice qué se prohíbe, no qué se acepta.
- **c y d.** Las dos dan 500 y se cortan en lugares distintos. En c, `int("alta")` da un error dentro de `revisar`. En d, `revisar` solo mira que no sea menos de 50; lo frena la base, con su `CHECK`.
- **e.** `datos["nota"]` pide un campo que no llegó. Se corta antes de guardar.
- **f.** Con `elif`, después del primer motivo no se mira nada más. Y contesta 200, como si estuviera bien.

**El objetivo 1 queda en «logrado»** con los ocho códigos, lo que se ve y las filas. En c, d y e alcanza con decir que ve un error que no le dice qué corregir.

## 2. Guardar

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

`redirect` se suma al `import`. Ahora contestan:

| | Contesta | Filas nuevas |
| --- | --- | --- |
| a | 303 hacia la lista. Al recargar se repite el `GET` de la lista | Una |
| b | 422, con dos motivos: nombre y material | Ninguna |
| c | 422, con el motivo de la altura | Ninguna |
| d | 422, con el motivo de la altura | Ninguna |
| e | 303. La nota se guarda vacía | Una: `Sol, Paja, 120` |
| f | 422, con tres motivos | Ninguna |

**También vale:** otra manera de comprobar la altura, si rechaza `alta`, `49`, `251`, `99.5`, `+120` y `1_20`. Un `try` con `int` solo no alcanza: `int` acepta los dos últimos, y la regla pide solo cifras. También valen una lista o un conjunto en lugar de la tupla; escribir los cuatro campos uno por uno en `limpiar`, y otras palabras en los motivos si dicen lo mismo.

**Parece bien y no alcanza:**

- Agregar `strip()` solo dentro de `revisar`. Revisa el dato limpio y guarda el otro.
- Prohibir también `Cartón`. Mañana llega `Madera`.
- Escribir `int(datos["altura"])` antes de saber que son cifras.
- Agregar reglas a la tabla en lugar de revisar. Frena el dato, y la persona sigue viendo un 500.

**El objetivo 2 queda en «logrado»** si tu versión contesta lo de esta tabla y guarda lo mismo que revisó.

## 3. Mostrar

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

En `lista.html`, dentro del `for`, antes de `{% endfor %}`:

```html
  {% else %}
  <li>Todavía no hay inscriptos.</li>
```

En `ficha.html`, la nota va sin `|safe`:

```html
{% if uno.nota %}<p>{{ uno.nota }}</p>{% endif %}
```

- **El orden.** La consulta ordena solo por altura, y los dos miden 180. Con eso la base puede devolverlos en cualquier orden. Que hoy salga siempre el mismo no lo asegura. Hace falta un desempate: `ORDER BY altura DESC, id`.
- **La nota de Remigio.** Con tu versión se lee `Usa <b>sombrero</b>`, con los signos. Si solo agregaras la nota a la consulta, se leería «Usa **sombrero**», en negrita: `|safe` deja pasar como HTML lo que escribió otra persona. Hoy no se nota porque la nota ni siquiera llega a la plantilla.

**También vale** un `{% if filas %}` alrededor de la lista, `ORDER BY altura DESC, id ASC` y otras palabras en la página del 404. **No vale** devolver una página que diga «no está» sin el código 404, ni borrarle los signos a la nota.

**El objetivo 3 queda en «logrado»** con el desempate, el mensaje de la lista vacía, el 404, la nota a la vista y escapada, y las dos respuestas.

## 4. Probar

Estas alcanzan. No son las únicas:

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

| Cambio | Prueba que falla |
| --- | --- |
| A | `test_nombre_de_40` |
| B | `test_tres_motivos_juntos` |
| C | `test_valido_limpio`, `test_nombre_de_40` y `test_empate` |
| D | `test_valido_limpio` |
| E | `test_empate` |
| F | `test_el_que_no_esta` |
| G | `test_material_fuera_de_la_lista` y `test_tres_motivos_juntos` |
| H | Ninguna |

**Dónde se escapan los cambios:**

- **A:** probar con 41 caracteres no lo ve. La regla dice que 40 entra, y hay que mandar 40.
- **C:** la respuesta sigue siendo 303. Solo se ve mirando lo guardado.
- **D:** hay que mandar espacios en las puntas y comparar el nombre guardado, no solo contar filas.
- **E:** hacen falta dos con la misma altura.
- **G:** mandar `Plástico` no lo ve, porque sigue rechazado. Hay que mandar otro material que no esté en la lista.
- **H:** si una prueba llama a `revisar` por su nombre, falla sin que nada haya cambiado para nadie.

**Qué no demuestra un `OK`.** Algo concreto que tus pruebas no miran. Con las de arriba: que la altura se rechace en 251, que la nota se vea como texto o que las reglas sean las que el concurso quería. «Que no haya errores» es cierto y no alcanza: hay que decir cuál se escaparía.

**El objetivo 4 queda en «logrado»** si, prueba por prueba, el programa bueno pasa todas, cada cambio de A a G hace fallar alguna, H no hace fallar ninguna, y lo que nombrás al final de verdad queda sin mirar.

## Cómo seguir

- **Los cuatro en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí esa parte y volvé a compararla. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** pedile el caso concreto y seguilo vos.

> **Fuente:** el caso, las soluciones y las pruebas son propios. Los dos programas, los pedidos, las pruebas y los ocho cambios se corrieron con SQLite y con las plantillas de Jinja, sobre una imitación chica de Flask hecha para probarlos, no sobre Flask. Que un campo que falta da un 400 sale de «[The Request Object](https://flask.palletsprojects.com/en/stable/quickstart/#the-request-object)», en la guía de Flask; que sin un orden completo la base elige, de [SELECT](https://www.sqlite.org/lang_select.html#the_order_by_clause), en la documentación de SQLite. En inglés y solo como enlace.
