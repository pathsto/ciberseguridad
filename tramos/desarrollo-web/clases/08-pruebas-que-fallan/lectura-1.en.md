---
original: 6c013dd16408
---
# What a test does

## A change nobody noticed

Fictional case. A bakery works out the price of its pastries with a program. Each dozen costs 900 and, **from three dozen up**, there’s a 10% discount. Someone tidies up the code on a Friday. On Monday, a customer complains: they paid for five dozen with no discount.

A single sum would have shown the error, but nobody did it again. Looking at each rule by hand after every change is tiring, and people stop doing it. An **automated test** is a program that makes that check for you, always the same way, and warns you if the result isn’t the expected one.

## A worked example

This is `precio.py`. `precio` means price, and `docenas`, dozens:

```python
def precio(docenas):
    total = docenas * 900
    if docenas >= 3:
        total = total - total // 10
    return total
```

And these are its tests, in another file, `test_precio.py`. They use `unittest`, a module that comes with Python:

```python
import unittest

from precio import precio


class PruebasDePrecio(unittest.TestCase):
    def test_una_docena(self):
        self.assertEqual(precio(1), 900)

    def test_descuento(self):
        self.assertEqual(precio(5), 4050)
```

- **`class PruebasDePrecio(unittest.TestCase)`** groups tests. What’s in parentheses says that this class starts from `TestCase`, which already has what’s needed to run them. Here *class* is Python’s word, not a class of this stage.
- **Each function that starts with `test`** is a test. If the name starts any other way, `unittest` doesn’t run it and doesn’t tell you.
- **`self`** is the test that’s running. That’s how you reach the checks.
- **`self.assertEqual(a, b)`** requires the two values to be equal. If they aren’t, the test fails. Checks like this one are called **asserts**.

The 4050 was worked out by hand, from the rule: 4500 minus 450. If you had copied it from what the program returns, the test would say that the program does what it does, even when that’s wrong.

## Reading what it answers

`python -m unittest` looks for the files that start with `test`, runs all the tests and shows a dot for each one that passes:

```text
$ python -m unittest
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
```

Now someone deletes the two discount lines by mistake:

```text
$ python -m unittest
F.
======================================================================
FAIL: test_descuento (test_precio.PruebasDePrecio.test_descuento)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "test_precio.py", line 11, in test_descuento
    self.assertEqual(precio(5), 4050)
AssertionError: 4500 != 4050

----------------------------------------------------------------------
Ran 2 tests in 0.000s

FAILED (failures=1)
```

You read it like this: `test_descuento` failed, on line 11, because 4500 arrived and 4050 was expected. The other one passed. That already tells you **which rule** broke, without searching the whole program. A newer Python may add, under the line of code, another one with marks such as `~~~^^^`: they point at the part that failed.

Instead of an `F` you may get an **`E`**, for *error*: the test never got to compare, because something stopped earlier. A misspelled name, for example. Both warn you, but they say different things. `F`: the result isn’t the expected one. `E`: there was a problem along the way, which may be in the application or in the test.

## What OK doesn’t say

`OK` means that no check that was written failed. It says nothing about what nobody wrote. In this example, neither test asks for **three** dozen, right where the discount starts. Keep that idea for the last reading.

> **Source:** how a test is put together, the difference between a failure and an error and how to run them, from “Basic example”, “Organizing test code” and “Test Discovery”, in the [unittest](https://docs.python.org/3/library/unittest.html) documentation, by the Python Software Foundation: link and paraphrase only. The case is our own. The output comes from the log of the lab’s test run, with Python 3.12; the file path was shortened and the times were set to zero.
