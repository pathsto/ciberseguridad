# Qué hace una prueba

## Un cambio que nadie notó

Caso ficticio. Una panadería calcula el precio de las facturas con un programa. Cada docena cuesta 900 y, **desde tres docenas**, hay un 10 % de descuento. Alguien ordena el código un viernes. El lunes, un cliente reclama: pagó cinco docenas sin descuento.

El error se veía con una sola cuenta, pero nadie volvió a hacerla. Mirar a mano cada regla después de cada cambio cansa, y se deja de hacer. Una **prueba automática** es un programa que hace esa comprobación por vos, siempre igual, y avisa si el resultado no es el esperado.

## Un caso resuelto

Este es `precio.py`:

```python
def precio(docenas):
    total = docenas * 900
    if docenas >= 3:
        total = total - total // 10
    return total
```

Y estas son sus pruebas, en otro archivo, `test_precio.py`. Usan `unittest`, un módulo que viene con Python:

```python
import unittest

from precio import precio


class PruebasDePrecio(unittest.TestCase):
    def test_una_docena(self):
        self.assertEqual(precio(1), 900)

    def test_descuento(self):
        self.assertEqual(precio(5), 4050)
```

- **`class PruebasDePrecio(unittest.TestCase)`** agrupa pruebas. Lo que está entre paréntesis dice que esta clase parte de `TestCase`, que ya trae lo necesario para correrlas. Acá *clase* es la palabra de Python, no una clase de este tramo.
- **Cada función que empieza con `test`** es una prueba. Si el nombre empieza de otra manera, `unittest` no la corre y no avisa.
- **`self`** es la prueba que está corriendo. Por ahí se llega a las comprobaciones.
- **`self.assertEqual(a, b)`** exige que los dos valores sean iguales. Si no lo son, la prueba falla. A comprobaciones como esta se las llama **asserts**.

El 4050 se calculó a mano, a partir de la regla: 4500 menos 450. Si lo hubieras copiado de lo que devuelve el programa, la prueba diría que el programa hace lo que hace, también si está mal.

## Leer lo que contesta

`python -m unittest` busca los archivos que empiezan con `test`, corre todas las pruebas y muestra un punto por cada una que pasa:

```text
$ python -m unittest
..
----------------------------------------------------------------------
Ran 2 tests in 0.000s

OK
```

Ahora alguien borra, sin querer, las dos líneas del descuento:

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

Se lee así: falló `test_descuento`, en la línea 11, porque llegó 4500 y se esperaba 4050. La otra pasó. Con eso ya sabés **qué regla** se rompió, sin buscar en todo el programa. Un Python más nuevo puede sumar, debajo del renglón de código, otro con marcas como `~~~^^^`: señalan en qué parte falló.

En lugar de una `F` puede salir una **`E`**, de *error*: la prueba no llegó a comparar, porque algo se frenó antes. Un nombre mal escrito, por ejemplo. Las dos avisan, pero dicen cosas distintas. `F`: el resultado no es el esperado. `E`: hubo un problema en el camino, que puede estar en la aplicación o en la prueba.

## Lo que OK no dice

`OK` quiere decir que ninguna comprobación escrita falló. No dice nada de lo que nadie escribió. En este ejemplo, ninguna de las dos pruebas pide **tres** docenas, justo donde empieza el descuento. Guardá esa idea para la última lectura.

> **Fuente:** cómo se arma una prueba, la diferencia entre falla y error y cómo se corren, de «Ejemplo sencillo», «Organización del código de pruebas» y «Descubrimiento de pruebas», en la documentación de [unittest](https://docs.python.org/es/3/library/unittest.html), de la Python Software Foundation: solo enlace y paráfrasis. El caso es propio. Las salidas son del registro de la prueba del laboratorio, con Python 3.12; se acortó la ruta del archivo y los tiempos se pusieron en cero.
