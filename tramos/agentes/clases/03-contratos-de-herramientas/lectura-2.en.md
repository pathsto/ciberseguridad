---
original: 5722ee250d96
---
# Checking before running

## The contract informs; the program enforces

A clear contract helps the model ask properly. It doesn’t force it to. A model writes text, and that text may come with a missing field, a misspelled name or a tool nobody offered it.

That’s why a **validator** goes between the request and the tool: a function that compares the request with the contract and says what doesn’t match. If something doesn’t match, the tool isn’t run.

A request is an object with four pieces of data:

```json
{"tipo": "herramienta", "id": "31", "nombre": "renovar_prestamo", "argumentos": {"prestamo": 318, "dias": 7}}
```

`tipo` is “type” and `herramienta` is “tool”. The `id` tells you which request each answer belongs to.

## The six questions

The validator asks them in this order:

1. Is there a tool with that name?
2. Are the arguments an object, with names and values?
3. Is any required field missing?
4. Is there any extra field, and does the contract not accept them?
5. Is each value of the type its field asks for?
6. If the field has an `enum`, is the value on the list?

If the first or the second fails, there’s nothing to compare the rest with, and it answers there. From 3 to 6 it’s best to collect **all** the problems. If the validator answers one at a time, the model corrects one, asks again and finds out about the next: those are extra turns.

In Python, question 3 is written like this. `esquema` is what the contract has in `argumentos`:

```python
problemas = []
for campo in esquema.get("required", []):
    if campo not in argumentos:
        problemas.append(f"falta {campo}")
```

`esquema.get("required", [])` returns the list of required fields, or an empty list if the contract doesn’t have one. `campo` is “field”, `problemas` is “problems” and `falta` is “missing”. The other three look alike: loop, compare and note down the problem with the field’s name.

The validator reads the fields **from the contract**. If it had them written inside, the day the contract changes there would be two versions of the rule.

## Two Python details

`isinstance(valor, int)` asks whether a value is a whole number. It holds a surprise:

```text
>>> isinstance("7", int)
False
>>> isinstance(True, int)
True
```

In Python, `True` counts as a whole number worth 1. In JSON, `true` and `1` are different things. To ask for a real whole number you also have to rule out `bool`: `isinstance(valor, int) and not isinstance(valor, bool)`.

The second detail: `"7"` and `7` read the same on the screen and aren’t the same. One is a text; the other, a number. A program that looks for task `"7"` in a list of numbers doesn’t find it.

## What if the validator fixes it?

It seems kind to turn `"7"` into `7` and carry on. Sometimes it’s reasonable, if the contract says so. But the same gesture leads to converting `"seven"`, to filling in a missing field or to changing `formatear` for the most similar option. At that point the program is no longer checking: it’s guessing.

In this class the validator changes nothing. It rejects, says why, and whoever asked can ask again.

## To complete

The contract is the one for `renovar_prestamo`: `prestamo` and `dias` are whole numbers and required, `dias` is 7 or 14 and extra fields aren’t accepted. The first row is solved. Complete the others:

| Arguments | What does the validator answer? | Which question found it? |
| --- | --- | --- |
| `{"prestamo": 318}` | `dias` is missing | Number 3 |
| `{"prestamo": 318, "dias": 10}` | … | … |
| `{"prestamo": "318", "dias": 7}` | … | … |
| `{"prestamo": 318, "dia": 7}` | … (there are two problems) | … |
| `{"prestamo": 99999, "dias": 7}` | … | … |

The last one is different from the rest. The next block deals with it.

> **Sources:** that all of a tool’s inputs have to be checked, from “Security Considerations” in the [MCP specification, version 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server/tools). What `integer` accepts and what `enum` does, from the pages [numeric types](https://json-schema.org/understanding-json-schema/reference/numeric) and [enumerated values](https://json-schema.org/understanding-json-schema/reference/enum) of Understanding JSON Schema. That `bool` is a kind of whole number, from the [Python documentation](https://docs.python.org/3/library/stdtypes.html#boolean-type-bool). All of them are only linked. The order of the questions, the code and the table are our own.
