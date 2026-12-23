---
original: c85dabced529
---
# One rule per field, and a function that applies them

## Saying what’s accepted

Before writing code it helps to complete a table. For each field: whether it can be missing, what length or which values it accepts and what you tell someone who doesn’t meet it. The cultural centre’s:

| Field | Required? | Accepted | If not |
| --- | --- | --- | --- |
| `nombre` | Yes | 1 to 60 characters, whatever they are | “Write your name.” or “Use 60 characters or fewer.” |
| `taller` | Yes | Exactly one of the three | “Choose a workshop from the list.” |
| `lugares` | Yes | 1, 2, 3 or 4 | “You can book 1 to 4 places.” |

The middle column says **what’s accepted**, not what’s forbidden. Whatever isn’t there stays out, even if it never crossed anyone’s mind. Writing “anything but Buceo” is something else: it stops Buceo and lets Esquí (skiing) through.

There are two different questions. The **form**: is it a text of up to 60 characters?, is it a number? The **meaning**: does it make sense for what’s being done? `lugares=0` is a well-written number and books nothing.

## An apostrophe isn’t an attack

Now and then someone suggests banning signs “for security”: no apostrophes, no `<`, no `;`. That rejects people called D’Arco, and it protects neither the database nor the page.

Each protection goes somewhere else. When talking to the database, the data go separately from the query, with a `?`: `INSERT INTO inscripciones (nombre) VALUES (?)`. That way the apostrophe is just one more letter. When building the page, the template writes `<` as `&lt;` and it’s seen as text. Validation answers another question: whether that value is any use for what we’re doing.

## First clean, then check

```python
TALLERES = ["Cerámica", "Coro", "Grabado"]


def limpiar(formulario):
    return {
        campo: formulario.get(campo, "").strip()
        for campo in ("nombre", "taller", "lugares")
    }
```

`limpiar` means clean, and `formulario`, form.

- **It takes three fields and nothing else.** If a fourth one arrives, `pagado=si` (paid=yes), it’s left out. The server decides what it reads.
- **`get(campo, "")`** gives an empty text if the field didn’t arrive. With `formulario[campo]`, Flask stops right there and answers **400**, with a page of its own that doesn’t say which field is missing.
- **`strip()`** removes the spaces at both ends. Three spaces become `""`, and “not empty” starts to mean something.

What `limpiar` returns is what gets checked **and also what gets saved**. If you check one version and save another, the rule was met by a value that wasn’t kept anywhere.

## The function

`revisar` means check. The reasons are the ones in the table, in Spanish:

```python
def revisar(datos):
    errores = {}
    if not datos["nombre"]:
        errores["nombre"] = "Escribí tu nombre."
    elif len(datos["nombre"]) > 60:
        errores["nombre"] = "Usá 60 caracteres o menos."
    if datos["taller"] not in TALLERES:
        errores["taller"] = "Elegí un taller de la lista."
    if datos["lugares"] not in ("1", "2", "3", "4"):
        errores["lugares"] = "Podés reservar de 1 a 4 lugares."
    return errores
```

- It returns a dictionary: the key is the field and the value, the reason. If it’s empty, there are no errors.
- Between fields it uses `if` and not `elif`, to gather **all** the errors. If the function ended at the first one, someone who got three fields wrong would need three attempts.
- `"1"` goes between quotes. What arrives from a form is always text: `lugares` is `"2"`, not `2`. Only after checking it is `int(datos["lugares"])` safe.
- The reason says **what to do**. “Invalid data” doesn’t help anyone correct it.

The function knows nothing about routes or HTML. That’s why you can test it without a server, with a dictionary written by hand: `revisar({"nombre": "", "taller": "Coro", "lugares": "9"})` has to return two errors.

## To complete

Fictional case: a library lends study rooms. What arrives is `sala` (room), which is Norte or Sur; `personas` (people), from 2 to 8, and `motivo` (reason), which **can be left empty** and has up to 100 characters. Think about what goes in each `…`. The first reason is written.

```python
def revisar(datos):
    errores = {}
    if datos["sala"] not in …:
        errores["sala"] = "Elegí Norte o Sur."
    if datos["personas"] not in …:
        errores["personas"] = "La sala es para 2 a 8 personas."
    if …:
        errores["motivo"] = "Usá 100 caracteres o menos."
    return errores
```

1. In the first goes `("Norte", "Sur")`, because they’re the only values that exist, whether or not the page offers them.
2. In the second goes … because what arrives is …
3. In the third goes … and there’s no need to ask whether it’s empty, because …

> **Source:** form and meaning, the rules by kind of field, accepting instead of forbidding and the apostrophe example, adapted from “Input Validation Strategies” and “Allowlist vs Denylist”, in the [Input Validation Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The 400 for a missing field, from “The Request Object”, in Flask’s [Quickstart](https://flask.palletsprojects.com/en/stable/quickstart/#the-request-object), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Changes: translation, summary and our own examples. The code was run in the lab’s test.
