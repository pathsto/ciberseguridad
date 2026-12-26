---
original: 768c428bff81
---
# The notes about the loans

Fictional case. A club’s library records its loans with a program. It’s in `prestamos/`, in the lab’s folder, and it doesn’t need Flask. `prestar` lends a book (`libro`) to a member (`socio`) for some days (`dias`); `devolver` returns it, and `prestados` lists what a member has. The message says “Between 1 and 21 days.”:

```python
def prestar(base, libro, socio, dias):
    if dias < 1 or dias > 21:
        raise ValueError("Entre 1 y 21 días.")
    base.execute("INSERT INTO prestamos (libro, socio, dias) VALUES (?, ?, ?)", (libro, socio, dias))
    base.commit()


def devolver(base, libro):
    base.execute("UPDATE prestamos SET devuelto = 1 WHERE libro = ?", (libro,))
    base.commit()


def prestados(base, socio):
    filas = base.execute("SELECT libro FROM prestamos WHERE socio = ? AND devuelto = 0 ORDER BY id", (socio,))
    return [fila[0] for fila in filas]
```

These are all its tests. `":memory:"` creates a database that lives in memory and disappears when it’s closed. `assertRaises` requires that error to be raised inside it:

```python
class PruebasDePrestamos(unittest.TestCase):
    def setUp(self):
        self.base = sqlite3.connect(":memory:")
        self.addCleanup(self.base.close)
        self.base.executescript(ESQUEMA)

    def test_prestar(self):
        prestar(self.base, "El mapa", "Ada", 14)
        self.assertEqual(prestados(self.base, "Ada"), ["El mapa"])

    def test_no_presta_de_mas(self):
        with self.assertRaises(ValueError):
            prestar(self.base, "El mapa", "Ada", 60)
        self.assertEqual(prestados(self.base, "Ada"), [])

    def test_devolver(self):
        prestar(self.base, "El mapa", "Ada", 14)
        devolver(self.base, "El mapa")
        self.assertEqual(prestados(self.base, "Ada"), [])
```

`test_no_presta_de_mas` means “doesn’t lend for too long”. All three pass. Someone left these notes about what they guard. Each change is made on its own, in `prestamos.py`, starting from the code above.

**Three of the nine notes are wrong.**

For each one, decide whether it’s right. For the wrong ones, write **the evidence that refutes it**, with the line that shows it, and **the minimal test**: what you’d change in a copy of `prestamos/` and what you expect to see when you run `python3 -m unittest -v` inside it (on Windows, `py`). If you ran it, write down what it gave. For the right ones, write what supports them.

> **Notes**
>
> 1. If the maximum goes from 21 to 30 days, all three still pass: none asks for a number between those two.
> 2. If `prestar` loses the line `base.commit()`, `test_prestar` fails: the loan isn’t confirmed.
> 3. If `devolver` loses the `WHERE`, along with its value `(libro,)`, and marks every loan, none warns: in each test there’s only one.
> 4. If `prestar` always stores 1 in `dias`, `test_prestar` fails: it compares what was left in the database.
> 5. If `prestados` changes its name in `prestamos.py`, none of the three gets to run: the test file stops when importing it.
> 6. The order they run in doesn’t change the result: `setUp` creates a new database for each one.
> 7. If `prestar` stores and confirms first, and checks the days afterwards, all three pass: the `ValueError` is raised just the same.
> 8. If `devolver` does nothing, `test_devolver` fails and the other two pass: they don’t use it.
> 9. If `dias < 1 or` is deleted, all three still pass, and a loan of 0 days could be recorded.

Whoever comes next is going to use these notes to decide which tests to add: whatever you don’t correct, they’ll believe.
