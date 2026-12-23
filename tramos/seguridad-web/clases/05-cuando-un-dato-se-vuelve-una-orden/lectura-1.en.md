---
original: 9fb1de23c64f
---
# When data becomes a command

## A search that shows too much

A fictional case, the same one throughout the class. A workshop repairs phones. Ana signs in with her account and searches for her repairs by surname. The program builds the query like this:

```python
"SELECT ... WHERE cliente_id = ? AND apellido = '" + apellido + "' ORDER BY id"
```

The account number goes with a `?`: it is a **parameter**, a value handed over separately from the query. The surname (`apellido`), on the other hand, is pasted into the middle. With `Rivas`, the database receives:

```text
WHERE cliente_id = ? AND apellido = 'Rivas' ORDER BY id
```

Now someone types `x' OR '1'='1` in the surname box. The database receives this:

```text
WHERE cliente_id = ? AND apellido = 'x' OR '1'='1' ORDER BY id
```

The apostrophe that person typed closed the text. What follows is no longer a surname: it is one more condition, and it is always met. Every repair comes back, Bruno’s included.

That is an **injection**: **part of the data is read as part of the command**.

## Who reads the command

There can be injection when one program passes a text to another that interprets it. That other one is the **interpreter**: it reads the text, separates the parts and does what it says.

| Interpreter | What it reads as part of the command |
| --- | --- |
| The database | `'`, `OR`, `LIMIT`, `--` |
| The **shell**, the program that reads what you type in a terminal | `;`, `&`, `$( )`, spaces |
| A program called with arguments | An argument that starts with `-` |
| The browser, with a page | `<`, `&` |

The list of signs changes in every row. That is why “which signs do I ban?” is not a useful question. The useful questions are three:

1. **Who is going to read this text as a command?**
2. **Which part was written by someone else?**
3. **Does it travel separately, or pasted into the same text?**

If the answer to the third one is “pasted”, there is the flaw. You do not need to find a text that takes advantage of it: `D'Ávila`, an ordinary surname, already breaks the query.

## Separate, do not clean

The preferred fix is to hand the interpreter the command on one side and the data on the other. In a query, that is the parameter. The database receives the finished command, with the `?`, and the value arrives separately. Nobody reads it as SQL again.

There are two other ideas that come up often:

- **Validating**, that is, checking that the data has the expected form. It is useful and it is not enough: `D'Ávila` is valid and has an apostrophe.
- **Escaping**, which is marking the special signs so that they are read as letters. It depends on each interpreter and is easy to get wrong. It is kept for when there is no way to separate.

## A solved case

The workshop has another list, the spare parts. This function is well made:

```python
def repuestos(con, nombre):
    return con.execute(
        "SELECT nombre, precio FROM repuestos WHERE visible = 1 AND nombre = ?",
        (nombre,)).fetchall()
```

1. **Who reads:** the database.
2. **Which part is someone else’s:** `nombre` (the name). The rest was written by whoever programmed it.
3. **How it travels:** separately, in `(nombre,)`. The comma makes it a tuple with a single value.

The `?` goes without quotes. `'?'` would be a text containing a question mark.

And this is the test that looks after a function like that one, in the workshop’s search:

```python
    def test_el_apellido_no_cambia_la_consulta(self):
        respuesta = self.ana.get("/buscar", query_string={"apellido": "x' OR '1'='1"})
        self.assertEqual(numeros(respuesta), [])
```

`self.ana` is a **test client**: an object that hands requests to the application inside the same program, without opening a port. `numeros` gives the numbers of the repairs that appear on the page. With the pasted query five come back and the test fails. With the parameter none comes back, because nobody has that surname.

A test is a function whose name starts with `test_`. It goes inside a `class`, which groups the tests and what they share; `self` is the way to reach what is shared. `self.assertEqual(a, b)` compares two values: if they differ, the test fails and shows them. `respuesta.status_code` is the code the page answered with: 200 if it went well, 400 if it rejected the request and 500 if the query or the label program failed.

> **Source:** what an injection is, and the order between a safe interface, validating and escaping, adapted from “Introduction” and “Injection Prevention Rules” in the [Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary, translation and our own examples. Placeholders, from the [sqlite3 guide](https://docs.python.org/3/library/sqlite3.html), by the Python Software Foundation; link only. The case, the three questions and the programs are our own.
