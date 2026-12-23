# Las notas sobre los préstamos

Caso ficticio. La biblioteca de un club anota sus préstamos con un programa. Está en `prestamos/`, en la carpeta del laboratorio, y no necesita Flask:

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

Estas son todas sus pruebas. `":memory:"` crea una base que vive en la memoria y desaparece al cerrarla. `assertRaises` exige que adentro se lance ese error:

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

Las tres pasan. Alguien dejó estas notas sobre qué cuidan. Cada cambio se hace solo, en `prestamos.py`, a partir del código de arriba.

**Tres de las nueve notas están equivocadas.**

Para cada una, decidí si es correcta. Para las equivocadas, escribí **la evidencia que la refuta**, con la línea que lo muestra, y **la prueba mínima**: qué cambiarías en una copia de `prestamos/` y qué esperás ver al correr `python3 -m unittest -v` adentro de ella (en Windows, `py`). Si lo corriste, anotá qué dio. Para las correctas, escribí qué las sostiene.

> **Notas**
>
> 1. Si el máximo pasa de 21 a 30 días, las tres siguen pasando: ninguna pide un número entre esos dos.
> 2. Si `prestar` pierde la línea `base.commit()`, `test_prestar` falla: el préstamo no queda confirmado.
> 3. Si `devolver` pierde el `WHERE`, junto con su valor `(libro,)`, y marca todos los préstamos, ninguna avisa: en cada prueba hay uno solo.
> 4. Si `prestar` guarda siempre 1 en `dias`, `test_prestar` falla: compara lo que quedó en la base.
> 5. Si `prestados` cambia de nombre en `prestamos.py`, no llega a correr ninguna de las tres: el archivo de pruebas se frena al importarlo.
> 6. El orden en que corren no cambia el resultado: `setUp` crea una base nueva para cada una.
> 7. Si `prestar` guarda y confirma primero, y controla los días después, las tres pasan: el `ValueError` se lanza igual.
> 8. Si `devolver` no hace nada, falla `test_devolver` y las otras dos pasan: no la usan.
> 9. Si se borra `dias < 1 or`, las tres siguen pasando, y se podría anotar un préstamo de 0 días.

Quien siga va a decidir con estas notas qué pruebas agregar: lo que no corrijas, lo va a creer.
