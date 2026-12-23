---
original: 8f9d3917883f
---
# A test that fails before the fix

## Sending a request without opening the page

To see what the server does with a request the screen does not allow, you have to send it one. Flask comes with a **test client**: an object that hands requests to the application inside the same program. It does not start a server or open a port, so nobody else can get in while you test.

```python
respuesta = cliente.post("/reparaciones", data={"tipo": "bateria", "titulo": "No carga"})
print(respuesta.status_code)
```

`post` sends a `POST` to that route. `data` takes a dictionary with the form’s fields, and you can put whatever you like in it: there is no page to limit it. `status_code` is the code of the response, and `respuesta.text` is the text of the page that came back.

## A complete test

Python comes with `unittest`, a module for writing tests. This one looks after the rule for comments:

```python
import unittest

from apoyo import Taller


class Comentar(unittest.TestCase):
    def setUp(self):
        self.taller = Taller()
        self.addCleanup(self.taller.cerrar)
        self.cliente = self.taller.cliente("ana")

    def test_un_comentario_vacio_no_se_guarda(self):
        respuesta = self.cliente.post("/reparaciones/1/comentarios", data={"texto": ""})
        self.assertEqual(self.taller.comentarios(), [])
        self.assertEqual(respuesta.status_code, 400)
```

1. **`class Comentar(unittest.TestCase)`** groups the tests on one topic. `self` is the place where those tests keep what they share.
2. **`setUp`** runs before **each** test. Here it builds a new workshop, with a freshly created temporary database, and signs in with the account of Ana, a client. `Taller` (workshop) is in `apoyo.py`, a file in the practice.
3. **`addCleanup`** notes down what to do at the end, whether it went well or badly: delete the temporary database.
4. **`test_...`** is the test. `unittest` runs every function in the class whose name starts that way. The name says what is expected: here, “an empty comment is not saved”.
5. **`assertEqual(a, b)`** compares. If they are not equal, the test fails on that line and does not go on.

It looks at **two** things. First the database: `comentarios()` reads what was saved from another connection. Then, the code. The code is what the application says it did; the database, what it did. A server can answer 400 and have saved anyway.

## Red first

Write the test **before** fixing, and watch it fail. A test that fails with the flaw and passes with the fix shows you that it notices the difference. If you write it afterwards and it passes first time, you do not know whether it passed because of the fix or whether it would always pass.

The output has two words worth telling apart:

- **`FAIL`**: the test got as far as comparing and the result was not what was expected. It is what you want before the fix.
- **`ERROR`**: the test stopped earlier, for example because of a misspelled name. It says nothing about the rule.

Always read the reason. A test can fail because of something else and still leave you feeling reassured.

## Two precautions

**Change one thing only.** You start from a valid submission and break one piece of data. If the type and the date are both wrong and the server rejects it, you do not know which of the two was the reason.

```python
{**VALIDO, "tipo": "television"}
```

`**VALIDO` copies the pairs of that dictionary, and what follows replaces one. `VALIDO` is in `apoyo.py` and is what the page sends when it is filled in properly.

**Have a control.** It is a test that sends the valid submission and expects it to be saved. It passes before and it passes after, so it does not test any rule. It is useful for something else: it shows that your requests reach the point where things are saved. Without a control, a rejection test can pass because the client had not signed in, because the route was misspelled or because the application rejects everything.

## To complete: the missing field

The title can come empty or can fail to come at all. Those are two different submissions. For the second you have to take the field out:

```python
sin_titulo = {campo: valor for campo, valor in VALIDO.items() if campo != ____}
respuesta = self.cliente.post("/reparaciones", data=sin_titulo)
self.assertEqual(____, [])
self.assertEqual(____, 400)
```

The first line builds a dictionary with all the pairs in `VALIDO` except one. Think about what goes in each gap: you will write it in the practice.

> **Source:** what the test client does and how form data is sent, from “Sending Requests with the Test Client” and “Form Data” in [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), by Pallets; link only. `setUp`, `addCleanup` and the difference between a failure and an error, from the [unittest](https://docs.python.org/3/library/unittest.html) documentation, by the Python Software Foundation; link only. The programs and the explanations are our own.
