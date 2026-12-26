---
original: 4c5e48282c9c
---
# A test that fails first

## Why you write it beforehand

You’re going to change a system that other people will use tomorrow. You need two answers: whether what is forbidden is now closed, and whether the work still gets done. Looking at the code and thinking “now it’s fine” answers neither.

The sequence is always the same:

1. You write a **test**: a short program that tries what shouldn’t be allowed and says what ought to happen.
2. You run it **before fixing anything**. It has to fail.
3. You read **why** it failed. It has to be because of the problem you want to close.
4. You make the smallest change that solves it.
5. You run it again: it passes. Then you run the whole of normal use.

Step 2 looks like a formality, and it’s the one that gives the others their value. A test you never saw fail may be looking at something else, and then it always passes, with or without a defence.

## A worked case

Fictional case. A toy library’s website shows each member’s record. This is the function:

```python
def ver_ficha(persona, ficha):
    return 200, f"{ficha['nombre']}, {ficha['telefono']}"
```

It doesn’t look at who is asking. The rule is: each member sees their own record, and the staff see them all. The test uses `unittest`, which comes with Python. Each function whose name starts with `test` is a test, and `assertEqual` compares what happened with what had to happen:

```python
def test_ficha_ajena(self):
    codigo, texto = ver_ficha(BRUNO, FICHA_DE_ADA)
    self.assertEqual(codigo, 403, "Bruno vio la ficha de Ada")
    self.assertEqual(ver_ficha(ADA, FICHA_DE_ADA)[0], 200)
    self.assertEqual(ver_ficha(DELFINA, FICHA_DE_ADA)[0], 200)
```

The names are in Spanish, like the rest of the case: `ver_ficha` is “see record”, and the message says “Bruno saw Ada’s record”. Code 403 means “your account can’t”. You run it, and it fails:

```text
AssertionError: 200 != 403 : Bruno vio la ficha de Ada
```

That’s the expected reason: he saw what he shouldn’t have. Now the change:

```python
def ver_ficha(persona, ficha):
    if persona["rol"] == "socio" and persona["id"] != ficha["id"]:
        return 403, "Esa ficha no es tuya"
    return 200, f"{ficha['nombre']}, {ficha['telefono']}"
```

The test passes. Look at three decisions:

- **The last two lines test what is needed.** Without them, a function that answers 403 to everybody would pass too.
- **Delfina is on the staff.** If the change forgot about the role, she would stop seeing the records, and the test would say so.
- **The message says what happened**, not “error”. In three months’ time somebody will read only that line.

## Failing isn’t enough: the reason matters

A test can fail because of something that has nothing to do with the problem:

| What you see | What it means |
| --- | --- |
| `AssertionError: 200 != 403` | It got as far as comparing, and the system let through what is forbidden. It’s what you were looking for |
| `KeyError: 'telefono'` | The test broke before comparing. You know nothing about the defence |
| `AssertionError: 409 != 403` | It got as far as comparing, and something else stopped it. 409 is “that can’t be done any more”: perhaps somebody had already accepted the request |

The third case is the misleading one. The request was rejected, and not because of who sent it. It happens when the test uses a piece of data that has already changed. That’s why **each test sets up its own data**: it creates a new request and then tries to accept it with the wrong account.

> **Source:** the shape of a test and what `assertEqual` does, from “Ejemplo sencillo” (Basic example) in [unittest](https://docs.python.org/es/3/library/unittest.html), in Spanish, by the Python Software Foundation. Link only. The case, the code and the table are our own.
