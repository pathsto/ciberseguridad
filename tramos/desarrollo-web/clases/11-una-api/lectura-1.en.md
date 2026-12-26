---
original: 3d23f52642aa
---
# A contract before the code

## A program is a client too

Fictional case. A seed library lends out envelopes. It has a page with the list, and a person reads it without trouble. Now they want a sign at the entrance showing how many envelopes are left of each seed. The sign is run by a program.

The program could request the page and look for the numbers in the HTML. But that page is made to be looked at: if someone adds a column or changes a heading tomorrow, the program reads something else and never notices.

An **API** (*Application Programming Interface*) is the same application, offered to other programs. The addresses are different and the response brings only the data, with no design. It almost always travels as **JSON**, a text format similar to Python’s dictionaries and lists:

```json
{"id": 4, "nombre": "Zapallo", "sobres": 12}
```

The names here are in Spanish: `nombre` is the name, *zapallo* is a squash and `sobres` are envelopes. There are two differences worth keeping at hand: names always go in double quotes, and `None`, `True` and `False` are written `null`, `true` and `false`.

## What gets promised

Whoever builds the sign doesn’t see your code. They need to know what they can request and what they’ll receive. That gets written down, before programming, and it’s the API’s **contract**. For each operation it says three things: what it receives, what it returns and which code it fails with.

A worked case, with two of the library’s operations:

| Operation | Receives | Returns | Fails with |
| --- | --- | --- | --- |
| View a seed: `GET /api/semillas/<number>` | The number, in the address | 200 and `id`, `nombre`, `sobres` | 404 if it isn’t there |
| Record a seed: `POST /api/semillas` | `nombre` and `sobres`, in JSON | 201 and the stored seed | 400, 415 or 422, depending on the problem |

**201** (*Created*) says the request was fulfilled and something new was stored. The other three separate different problems, and each one tells the program what to correct:

- **415** (*Unsupported Media Type*): the body doesn’t come in a format the operation accepts. The **body** is what the request sends, and the `Content-Type` header says which format it’s in. For JSON, `application/json`.
- **400** (*Bad Request*): it says it’s JSON, but it’s badly written and can’t be read.
- **422** (*Unprocessable Content*): it was read fine, but a value breaks a rule. For example, `"sobres": -3`.

Using 422 for rules is a choice. Some APIs answer 400 in both cases, and that isn’t wrong. What matters is that the contract says so and the API keeps to it.

## What isn’t promised

The `semillas` table also stores who donated each one and their phone number. The function that looks up a seed brings the whole row. What happens if the API returns what the database brought?

```python
return jsonify(dict(semilla))   # the whole row, phone number included
```

`jsonify` turns a dictionary into a JSON response. The phone number goes out with everything else. On the page it didn’t show, because the template displayed only two values. Here there’s no template to choose, so you have to choose in the code:

```python
CAMPOS = ("id", "nombre", "sobres")


def publicar(semilla):
    return {campo: semilla[campo] for campo in CAMPOS}
```

The list says what goes out. A new column in the database doesn’t appear in the API until someone adds it there. The other way round, removing the fields you don’t want, the new column goes out by itself, and you have to remember to cover it.

## One rule, in a single place

The page already refuses a seed with no name. Does the API have to check it again? Yes: what arrives through the API didn’t go through the page. But there’s no need to write the rule twice. If both call the same function, `buscar_errores(datos)`, the day the rule changes it changes for both.

The same goes for permissions. An API that decides on its own is a second door to the same data, with a different lock.

> **Source:** the codes, from [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.3.2), §§15.3.2, 15.5.1, 15.5.16 and 15.5.21, which is only linked, and from “Validate content types” and “HTTP Return Code”, in [REST Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The JSON format, from [RFC 8259](https://www.rfc-editor.org/rfc/rfc8259.html), which is only linked. `jsonify`, from “Returning API Errors as JSON”, in [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/#returning-api-errors-as-json), by Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). Changes: translation, summary and our own examples.
