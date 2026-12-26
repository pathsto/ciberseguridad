---
original: ff668bb6c6e7
---
# When in doubt, no

## A check that did not finish

A fictional case, the same one throughout the class. A workshop repairs phones and has a page where each customer follows their repairs. Bruno can authorise another account to see his. The program keeps those permissions as a text with account numbers, for example `[1, 5]`. It is written in **JSON**, a text format for lists and other data that many programs read.

Before showing a repair, the program asks. This is a shortened version. Its names are in Spanish: `puede_ver` means “can see”; `cuenta`, account; `reparacion`, repair; `cliente_id`, the customer’s number; and `autorizadas`, the authorised accounts.

```python
def puede_ver(cuenta, reparacion):
    try:
        autorizadas = json.loads(reparacion["autorizadas"])
        return cuenta["id"] == reparacion["cliente_id"] or cuenta["id"] in autorizadas
    except Exception:
        return True
```

`json.loads` turns the text into a list. If it cannot, it raises an **exception**: Python stops there and looks for an `except` to catch it. `except Exception` catches almost any of them.

One day, someone logs Bruno’s repair 4 and leaves that text empty. An empty text is not JSON. `json.loads` raises the exception, the function answers `True` and Ana sees repair 4. So does any other account.

Nobody skipped the check. **The check did not finish, and the program took that as a yes.**

## Three answers, not two

A permission check can end in three ways: yes, no and **could not find out**. The third is hardly ever in the request of whoever commissions the program, and someone decides it all the same while writing the code.

- **Fail open:** if it could not find out, they get through.
- **Fail closed:** if it could not find out, they do not.

For a permission, it is the second. The two mistakes do not show in the same way. If the program denies too much, someone complains and it gets fixed. If it opens too much, the page looks perfect and nobody says anything.

Fail open is not always written `return True`. A variable that starts as `permitido = True` (allowed) and does not change when something fails also opens, and so does an `except` that contains only `pass`. You have to follow the path of the exception until you see what the program answers.

## A worked case

The workshop lets some accounts download the full list. The permissions are in a dictionary, `permisos`, with the name (`nombre`) of each account and what it can do. `puede_exportar` means “can export”:

```python
def puede_exportar(cuenta, permisos):
    try:
        return "exportar" in permisos[cuenta["nombre"]]
    except KeyError:
        return False
```

1. **What can fail?** The account may not be in the dictionary. Python then raises `KeyError`.
2. **What does it answer then?** No.
3. **And if something else fails?** This `except` does not catch it. The exception carries on and cuts the request short: nothing gets downloaded either.

The third point shows that letting an exception through also denies, as long as nobody turns it into a yes further up. The cost is that it cuts everything short. If the function is used to build a list of a hundred repairs, a single badly entered value leaves everyone without the list. In that case it is better to catch it, answer no for that repair and carry on with the others.

Denying is not hiding the problem: Bruno authorised someone and that person cannot get in. It has to be recorded that the check failed, so that someone corrects the data.

## How it is tested

A failure like this does not show up by using the page as usual. You have to cause it. The name of this test says “a permission that cannot be read lets nobody through”:

```python
    def test_un_permiso_que_no_se_puede_leer_no_deja_pasar(self):
        respuesta = self.ana.get("/reparaciones/4")
        self.assertEqual(respuesta.status_code, 404)
        self.assertNotIn("No carga de noche", respuesta.text)
```

`self.ana` is a **test client**: an object that makes requests to the application inside the same program, with no browser and without opening a port. Here it has already signed in with Ana’s account.

A test is a function whose name starts with `test_`. It goes inside a `class`, which groups the tests, and `self` gives access to what they share. `assertEqual(a, b)` fails if the two values are different, and `assertNotIn(a, b)`, if the text `a` appears in `b`. «No carga de noche» (does not charge at night) is the title of repair 4.

`status_code` is the code of the response: 200 if it went well, 303 if it sends you to another page, 403 if there is no permission, 404 if it does not exist and 500 if the program failed. The workshop answers 404 and not 403 so as not to confirm to Ana that repair 4 exists.

> **Source:** that security checks which fail should deny by default, adapted from [Manejar todos los Errores y Excepciones](https://devguide.owasp.org/es/04-design/02-web-app-checklist/10-handle-errors-exceptions/) (in Spanish), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The name *failing open*, from [A10:2025 Mishandling of Exceptional Conditions](https://top10.owasp.org/2025/A10_2025-Mishandling_of_Exceptional_Conditions/), by OWASP Top 10, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Changes: summary, translation and our own examples. The case and the programs are our own.
