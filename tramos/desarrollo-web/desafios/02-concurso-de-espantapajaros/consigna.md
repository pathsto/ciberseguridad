Una aplicación chica guarda cosas que no debería, rechaza mal lo que no sirve y a veces dice «listo» sin mostrar nada. Predecís qué hace hoy, la corregís y escribís pruebas que avisen si alguien la vuelve a romper.

<!-- con-niveles
**Alcanza con las clases esenciales.** Las cuatro que usa este desafío, de la 5 a la 8, lo son.
-->

- **Ayuda permitida: documentación.** Valen las clases 5 a 8 y la documentación de lo que usan. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel o en un archivo de texto. Todo lo que hace falta está en esta página: no hay que instalar nada, abrir una terminal ni tener una cuenta.
- **A tu ritmo.** Podés cortar entre una parte y otra, y no hay límite de intentos.

## El caso

Caso ficticio. **El programa está preparado:** lo escribimos para el desafío, con errores puestos a propósito. Los nombres son inventados.

Un pueblo hace un concurso de espantapájaros. Quien participa anota el suyo en una página, y todos pueden ver la lista y cada ficha. La aplicación está hecha con Flask y SQLite.

### Las reglas

| Campo | ¿Obligatorio? | Se acepta | Si no |
| --- | --- | --- | --- |
| `nombre` | Sí | De 1 a 40 caracteres | «Escribí un nombre.» o «Usá 40 caracteres o menos.» |
| `material` | Sí | Exactamente `Paja`, `Tela` o `Lata` | «Elegí Paja, Tela o Lata.» |
| `altura` | Sí | Un número entero de 50 a 250, escrito solo con cifras. Son centímetros | «Escribí un número entero de 50 a 250.» |
| `nota` | No: puede venir vacía o no venir | Hasta 120 caracteres | «Usá 120 caracteres o menos.» |

- Los espacios de las puntas se sacan antes de revisar, y se guarda lo mismo que se revisó.
- Un envío que cumple deja **una** fila y contesta 303 hacia la lista. Uno que no cumple no deja ninguna, contesta 422 y vuelve a mostrar el formulario con **todos** los motivos, cada uno al lado de su campo, y con lo que se había escrito.
- La lista va del más alto al más bajo. Si dos miden lo mismo, primero el que se anotó antes, que es el de `id` más chico. Si no hay ninguno, dice «Todavía no hay inscriptos.».
- La ficha muestra nombre, material, altura y, si tiene, la nota. Un número que no está contesta 404.
- Lo que escribió una persona se ve como texto, tal cual.

### La tabla, en `tablas.sql`

```sql
CREATE TABLE espantapajaros (
    id        INTEGER PRIMARY KEY,
    nombre    TEXT NOT NULL,
    material  TEXT NOT NULL,
    altura    INTEGER NOT NULL CHECK (altura <= 250),
    nota      TEXT NOT NULL
);
```

Hoy tiene tres filas:

| `id` | `nombre` | `material` | `altura` | `nota` |
| --- | --- | --- | --- | --- |
| 1 | Don Paja | Paja | 180 | |
| 2 | Latita | Lata | 95 | Suena con el viento |
| 3 | Remigio | Tela | 180 | `Usa <b>sombrero</b>` |

### El programa, `concurso.py`

Arriba de esto están los `import` y dos funciones que andan bien: `conexion()`, que abre una conexión por pedido, y `cerrar()`, que la cierra al terminar.

```python
def revisar(datos):
    errores = {}
    if not datos["nombre"]:
        errores["nombre"] = "Escribí un nombre."
    elif len(datos["nombre"]) > 40:
        errores["nombre"] = "Usá 40 caracteres o menos."
    elif datos["material"] == "Plástico":
        errores["material"] = "Elegí Paja, Tela o Lata."
    elif int(datos["altura"]) < 50:
        errores["altura"] = "Escribí un número entero de 50 a 250."
    return errores


def create_app(config):
    app = Flask(__name__)
    app.config.update(config)
    app.teardown_appcontext(cerrar)

    @app.get("/espantapajaros")
    def ver_lista():
        filas = conexion().execute(
            "SELECT id, nombre, altura FROM espantapajaros ORDER BY altura DESC"
        ).fetchall()
        return render_template("lista.html", filas=filas)

    @app.get("/espantapajaros/<int:numero>")
    def ver_uno(numero):
        fila = conexion().execute(
            "SELECT id, nombre, material, altura FROM espantapajaros WHERE id = ?",
            (numero,),
        ).fetchone()
        return render_template("ficha.html", uno=fila)

    @app.get("/espantapajaros/nuevo")
    def mostrar_formulario():
        return render_template("nuevo.html", datos={}, errores={})

    @app.post("/espantapajaros")
    def anotar():
        datos = request.form
        errores = revisar(datos)
        if errores:
            return render_template("nuevo.html", datos=datos, errores=errores)
        base = conexion()
        base.execute(
            "INSERT INTO espantapajaros (nombre, material, altura, nota)"
            " VALUES (?, ?, ?, ?)",
            (datos["nombre"], datos["material"], int(datos["altura"]), datos["nota"]),
        )
        base.commit()
        return render_template("listo.html")

    return app
```

### Las plantillas

`lista.html`:

```html
<h1>Espantapájaros</h1>
<ul>
  {% for uno in filas %}
  <li><a href="/espantapajaros/{{ uno.id }}">{{ uno.nombre }}</a>, {{ uno.altura }} cm</li>
  {% endfor %}
</ul>
```

`ficha.html`:

```html
<h1>{{ uno.nombre }}</h1>
<p>Es de {{ uno.material }} y mide {{ uno.altura }} cm.</p>
{% if uno.nota %}<p>{{ uno.nota|safe }}</p>{% endif %}
```

`listo.html` dice «Listo, quedó anotado.». **`nuevo.html` está bien y no hay que tocarla:** manda los cuatro campos por `POST` a `/espantapajaros`, muestra `errores[campo]` al lado de cada campo y vuelve a poner `datos[campo]` adentro.

### La base de las pruebas

Está en `base_de_prueba.py` y anda bien. Cada prueba empieza con la tabla vacía. `filas()` da lo guardado, por ejemplo `[("Nube", "Tela", 120, "")]`.

```python
import sqlite3
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

from concurso import create_app


class Base(unittest.TestCase):
    def setUp(self):
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.base = Path(carpeta.name) / "prueba.db"
        with closing(sqlite3.connect(self.base)) as base:
            base.executescript(Path("tablas.sql").read_text(encoding="utf-8"))
        app = create_app({"TESTING": True, "DATABASE": self.base})
        self.cliente = app.test_client()

    def filas(self):
        with closing(sqlite3.connect(self.base)) as base:
            return base.execute(
                "SELECT nombre, material, altura, nota FROM espantapajaros ORDER BY id"
            ).fetchall()
```

El cliente de prueba no sigue la redirección. `respuesta.text` es el HTML que llegó.

## Qué tenés que hacer

1. **Qué pasa hoy.** Predecí ocho pedidos con el programa como está. **Cada uno empieza con las tres filas de la tabla**, salvo el h. De cada uno: qué código contesta, qué ve la persona y qué filas nuevas quedan.

   | | Pedido |
   | --- | --- |
   | a | `POST` con nombre `Pepa`, material `Paja`, altura `200`, nota vacía. Después recarga la página que le contestaron y acepta volver a enviar |
   | b | `POST` con tres espacios en el nombre, material `Cartón`, altura `100`, nota vacía |
   | c | `POST` con nombre `Nube`, material `Tela`, altura `alta`, nota vacía |
   | d | `POST` con nombre `Torre`, material `Lata`, altura `999`, nota vacía |
   | e | `POST` con nombre `Sol`, material `Paja`, altura `120`, y sin el campo `nota` |
   | f | `POST` con el nombre vacío, material `Plástico`, altura `10`, nota vacía |
   | g | `GET /espantapajaros/99` |
   | h | `GET /espantapajaros` con la tabla vacía |

2. **Guardar.** Escribí `limpiar`, `revisar` y `anotar` para que cumplan las reglas. Después decí qué contestan ahora a, b, c, d, e y f, y qué filas dejan.
3. **Mostrar.** Escribí los cambios de `ver_lista`, `ver_uno`, `lista.html` y `ficha.html`. Después contestá:
   - ¿Por qué hoy no está asegurado cuál sale primero entre Don Paja y Remigio?
   - ¿Qué se ve en la nota de `/espantapajaros/3` con tu versión? ¿Y qué se vería si solo agregaras la nota a la consulta y no cambiaras nada más?
4. **Probar.** Escribí las pruebas, en una clase que herede de `Base`, haciendo pedidos con `self.cliente`. Con tu versión tienen que pasar todas. Cada cambio de la A a la G, hecho solo sobre tu versión, tiene que hacer fallar al menos una. El H no tiene que hacer fallar ninguna.

   | | Cambio |
   | --- | --- |
   | A | Un nombre de exactamente 40 caracteres se rechaza |
   | B | Con varios campos mal, se muestra solo el primer motivo |
   | C | Se borra el renglón del `commit()` en `anotar` |
   | D | Se revisa el nombre limpio y se guarda el nombre como llegó |
   | E | En la lista, a igual altura va primero el que se anotó después |
   | F | Un número que no está contesta 200 con la ficha en blanco |
   | G | El material acepta cualquier cosa que no sea `Plástico` |
   | H | La función `revisar` pasa a llamarse `validar`, en todos lados |

   Hacé la tabla: qué prueba falla con cada cambio. Terminá con algo concreto que un `OK` de tus pruebas **no** demuestra.

## Qué entregás

Un solo texto con las cuatro partes: la tabla de los ocho pedidos, las funciones y los cambios de las plantillas, tus dos respuestas y las pruebas con su tabla. Un error de tipeo no importa si se entiende qué hace la línea.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae los ocho pedidos con su código, las funciones corregidas, unas pruebas que sirven y qué prueba falla con cada cambio.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna, y cada parte dice qué hace falta para que su objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Un pedido:** seguilo por el programa hasta el `return`, o hasta el renglón donde se corta.
   - **Una prueba:** leela con el programa bueno y con el cambio hecho. Tiene que dar distinto.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno. Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

- **Cuando te pida el trabajo,** pegá las cuatro partes en un solo mensaje.
- **Por cada objetivo contesta** «logrado» o «todavía no», con un dato concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede decir que corrió tus pruebas sin correrlas, saltearse un caso o tomar por error algo que las reglas aceptan. No le creas sin mirar:

- Pedile un pedido concreto: qué se manda, qué contesta tu programa y qué fila deja. Hacelo también cuando diga «logrado».
- Comprobá ese dato vos, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa exigencias, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

### En tu computadora, si querés

Es optativo. Si te quedó el entorno de la clase 8, con Flask instalado, podés copiar los archivos en una carpeta nueva y correr tus pruebas. Vas a tener que escribir los `import`, `conexion`, `cerrar` y una `nuevo.html` corta: están en las lecturas de las clases 6 y 7. No hace falta para cumplir el desafío.

## Si te trabás

- **No sabés qué contesta un pedido.** Seguilo renglón por renglón y fijate si llega al `return`. Una comprobación que no se hace no frena nada. Volvé a la [lectura 1 de la clase 7](../../clases/07-formularios-decide-el-servidor/lectura-1.md).
- **No sabés cómo mostrar todos los motivos.** Preguntate qué hace `elif` cuando el primero ya falló. Volvé a la [lectura 2 de la clase 7](../../clases/07-formularios-decide-el-servidor/lectura-2.md).
- **No sabés qué contestar después de guardar.** Pensá qué repite el navegador al recargar. Volvé a la [lectura 3 de la clase 7](../../clases/07-formularios-decide-el-servidor/lectura-3.md).
- **La página sale en blanco y con un 200.** Volvé a la [lectura 2 de la clase 5](../../clases/05-un-servidor-que-arma-la-respuesta/lectura-2.md) y a la [lectura 2 de la clase 6](../../clases/06-de-la-base-a-la-pagina/lectura-2.md).
- **Un cambio no hace fallar ninguna prueba.** Preguntate qué ve distinto quien usa la página, y miralo: en la respuesta o en `filas()`. Volvé a la [lectura 3 de la clase 8](../../clases/08-pruebas-que-fallan/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que estás.

> **Fuente:** el caso, el programa y las pruebas son propios. Cómo se escapan los datos en una plantilla, de «[HTML Escaping](https://flask.palletsprojects.com/en/stable/quickstart/#html-escaping)», en la guía de Flask. Que sin un `ORDER BY` completo el orden no está definido, de [SELECT](https://www.sqlite.org/lang_select.html#the_order_by_clause), en la documentación de SQLite. Aceptar lo permitido en lugar de prohibir, de la [hoja de OWASP sobre validación](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html). Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2. Todo en inglés y solo como enlace.
