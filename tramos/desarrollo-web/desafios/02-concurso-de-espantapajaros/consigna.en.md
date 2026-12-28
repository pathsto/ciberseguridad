---
original: cf2c075b004f
---

A small application stores things it should not, rejects bad data badly and sometimes says “done” without showing anything. You predict what it does today, fix it and write tests that warn if someone breaks it again.

<!-- con-niveles
**The essential classes are enough.** The four this challenge uses, 5 to 8, are all essential.
-->

- **Allowed help: documentation.** Classes 5 to 8 and the documentation for what they use are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** On paper or in a text file. Everything you need is on this page: there is nothing to install, no terminal to open and no account to have.
- **At your own pace.** You can stop between one part and the next, and there is no limit on attempts.

## The case

Fictional case. **The program is prepared:** we wrote it for the challenge, with errors put in on purpose. The names are made up.

A town holds a scarecrow contest. Whoever takes part enters theirs on a page, and everyone can see the list and each entry. The application is built with Flask and SQLite. The code and the texts people see are in Spanish: `espantapajaros` are scarecrows; `nombre`, name; `altura`, height; `nota`, note. `Paja` is straw; `Tela`, cloth; `Lata`, tin.

### The rules

| Field | Required? | Accepted | If not |
| --- | --- | --- | --- |
| `nombre` | Yes | 1 to 40 characters | «Escribí un nombre.» (write a name) or «Usá 40 caracteres o menos.» (use 40 characters or fewer) |
| `material` | Yes | Exactly `Paja`, `Tela` or `Lata` | «Elegí Paja, Tela o Lata.» (choose one of the three) |
| `altura` | Yes | A whole number from 50 to 250, written only with digits. It is in centimeters | «Escribí un número entero de 50 a 250.» (write a whole number from 50 to 250) |
| `nota` | No: it can come empty or not come at all | Up to 120 characters | «Usá 120 caracteres o menos.» (use 120 characters or fewer) |

- Spaces at both ends are removed before checking, and what is stored is the same thing that was checked.
- A submission that follows the rules leaves **one** row and answers 303 to the list. One that does not leaves none, answers 422 and shows the form again with **all** the reasons, each beside its field, and with what had been typed.
- The list goes from tallest to shortest. If two are the same height, the one entered earlier goes first, which is the one with the smaller `id`. If there are none, it says «Todavía no hay inscriptos.» (no entries yet).
- An entry's page shows name, material, height and, if there is one, the note. A number that does not exist answers 404.
- What a person typed is shown as text, exactly as it is.

### The table, in `tablas.sql`

```sql
CREATE TABLE espantapajaros (
    id        INTEGER PRIMARY KEY,
    nombre    TEXT NOT NULL,
    material  TEXT NOT NULL,
    altura    INTEGER NOT NULL CHECK (altura <= 250),
    nota      TEXT NOT NULL
);
```

Today it has three rows:

| `id` | `nombre` | `material` | `altura` | `nota` |
| --- | --- | --- | --- | --- |
| 1 | Don Paja | Paja | 180 | |
| 2 | Latita | Lata | 95 | Suena con el viento |
| 3 | Remigio | Tela | 180 | `Usa <b>sombrero</b>` |

The notes say “It makes a noise in the wind” and “It wears a hat”.

### The program, `concurso.py`

Above this are the `import` lines and two functions that work well: `conexion()`, which opens one connection per request, and `cerrar()`, which closes it at the end. `revisar` checks the data, `anotar` receives the form, `ver_lista` shows the list and `ver_uno`, one entry.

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

### The templates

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

`listo.html` says «Listo, quedó anotado.» (done, it has been entered). **`nuevo.html` is fine and should not be touched:** it sends the four fields by `POST` to `/espantapajaros`, shows `errores[campo]` beside each field and puts `datos[campo]` back inside it.

### The base for the tests

It is in `base_de_prueba.py` and works well. Each test starts with the table empty. `filas()` gives what is stored, for example `[("Nube", "Tela", 120, "")]`.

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

The test client does not follow the redirect. `respuesta.text` is the HTML that arrived.

## What you have to do

1. **What happens today.** Predict eight requests with the program as it is. **Each one starts with the three rows in the table**, except h. For each one: which code it answers, what the person sees and which new rows are left.

   | | Request |
   | --- | --- |
   | a | `POST` with name `Pepa`, material `Paja`, height `200`, empty note. Then the person reloads the page they were given and agrees to send it again |
   | b | `POST` with three spaces as the name, material `Cartón` (cardboard), height `100`, empty note |
   | c | `POST` with name `Nube`, material `Tela`, height `alta` (tall), empty note |
   | d | `POST` with name `Torre`, material `Lata`, height `999`, empty note |
   | e | `POST` with name `Sol`, material `Paja`, height `120`, and without the `nota` field |
   | f | `POST` with an empty name, material `Plástico` (plastic), height `10`, empty note |
   | g | `GET /espantapajaros/99` |
   | h | `GET /espantapajaros` with the table empty |

2. **Storing.** Write `limpiar` (it cleans the data), `revisar` and `anotar` so that they follow the rules. Then say what a, b, c, d, e and f answer now, and which rows they leave.
3. **Showing.** Write the changes to `ver_lista`, `ver_uno`, `lista.html` and `ficha.html`. Then answer:
   - Why is it not guaranteed today which one comes first, Don Paja or Remigio?
   - What is seen in the note at `/espantapajaros/3` with your version? And what would be seen if you only added the note to the query and changed nothing else?
4. **Testing.** Write the tests, in a class that inherits from `Base`, making requests with `self.cliente`. They all have to pass with your version. Each change from A to G, made on its own to your version, has to make at least one fail. H must not make any fail.

   | | Change |
   | --- | --- |
   | A | A name of exactly 40 characters is rejected |
   | B | With several fields wrong, only the first reason is shown |
   | C | The `commit()` line in `anotar` is deleted |
   | D | The cleaned name is checked and the name is stored as it arrived |
   | E | In the list, at equal height the one entered later goes first |
   | F | A number that does not exist answers 200 with a blank entry |
   | G | The material accepts anything that is not `Plástico` |
   | H | The function `revisar` is renamed `validar`, everywhere |

   Make the table: which test fails with each change. Finish with something specific that an `OK` from your tests does **not** prove.

## What you hand in

A single text with the four parts: the table of the eight requests, the functions and the changes to the templates, your two answers, and the tests with their table. A typo does not matter if it is clear what the line does.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the eight requests with their codes, the corrected functions, a set of tests that works and which test fails with each change.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as the assignment, and each part says what its objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A request:** follow it through the program up to the `return`, or to the line where it stops.
   - **A test:** read it with the good program and with the change made. It has to come out different.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one fact for each. You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

- **When it asks for your work,** paste all four parts in a single message.
- **For each objective it answers** “achieved” or “not yet”, with a specific fact. If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can say it ran your tests without running them, skip a case, or call something the rules accept an error. Do not believe it without looking:

- Ask it for a specific request: what is sent, what your program answers and which row it leaves. Do that when it says “achieved” too.
- Check that fact yourself, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up requirements, gives you the solution or stays confused, start a new chat or go on without it.

### On your computer, if you like

This is optional. If you still have the class 8 environment, with Flask installed, you can copy the files into a new folder and run your tests. You will have to write the `import` lines, `conexion`, `cerrar` and a short `nuevo.html`: they are in the readings of classes 6 and 7. You do not need it to complete the challenge.

## If you get stuck

- **You do not know what a request answers.** Follow it line by line and see whether it reaches the `return`. A check that is not made stops nothing. Go back to [reading 1 of class 7](../../clases/07-formularios-decide-el-servidor/lectura-1.en.md).
- **You do not know how to show all the reasons.** Ask yourself what `elif` does when the first one has already failed. Go back to [reading 2 of class 7](../../clases/07-formularios-decide-el-servidor/lectura-2.en.md).
- **You do not know what to answer after storing.** Think about what the browser repeats on reload. Go back to [reading 3 of class 7](../../clases/07-formularios-decide-el-servidor/lectura-3.en.md).
- **The page comes out blank and with a 200.** Go back to [reading 2 of class 5](../../clases/05-un-servidor-que-arma-la-respuesta/lectura-2.en.md) and [reading 2 of class 6](../../clases/06-de-la-base-a-la-pagina/lectura-2.en.md).
- **A change does not make any test fail.** Ask yourself what looks different to whoever uses the page, and look at it: in the response or in `filas()`. Go back to [reading 3 of class 8](../../clases/08-pruebas-que-fallan/lectura-3.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the part you are on.

> **Source:** the case, the program and the tests are our own. How data is escaped in a template, from “[HTML Escaping](https://flask.palletsprojects.com/en/stable/quickstart/#html-escaping)”, in the Flask guide. That without a complete `ORDER BY` the order is undefined, from [SELECT](https://www.sqlite.org/lang_select.html#the_order_by_clause), in the SQLite documentation. Accepting what is allowed instead of forbidding, from the [OWASP sheet on validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html). That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2. All of it is linked only.
