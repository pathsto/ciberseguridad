# Una prueba que falla antes del arreglo

## Mandar un pedido sin abrir la página

Para ver qué hace el servidor con un pedido que la pantalla no permite, hay que mandárselo. Flask trae un **cliente de prueba** (*test client*): un objeto que le entrega pedidos a la aplicación dentro del mismo programa. No levanta un servidor ni abre un puerto, así que nadie más puede entrar mientras probás.

```python
respuesta = cliente.post("/reparaciones", data={"tipo": "bateria", "titulo": "No carga"})
print(respuesta.status_code)
```

`post` manda un `POST` a esa ruta. En `data` va un diccionario con los campos del formulario, y podés poner lo que quieras: no hay ninguna página que lo limite. `status_code` es el código de la respuesta, y `respuesta.text`, el texto de la página que volvió.

## Una prueba completa

Python trae `unittest`, un módulo para escribir pruebas. Esta cuida la regla de los comentarios:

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

1. **`class Comentar(unittest.TestCase)`** agrupa las pruebas de un tema. `self` es el lugar donde esas pruebas guardan lo que comparten.
2. **`setUp`** corre antes de **cada** prueba. Acá arma un taller nuevo, con una base temporal recién creada, y entra con la cuenta de Ana, una cliente. `Taller` está en `apoyo.py`, un archivo de la práctica.
3. **`addCleanup`** deja anotado qué hacer al terminar, haya salido bien o mal: borrar la base temporal.
4. **`test_...`** es la prueba. `unittest` corre todas las funciones de la clase que empiezan así. El nombre dice qué se espera.
5. **`assertEqual(a, b)`** compara. Si no son iguales, la prueba falla en esa línea y no sigue.

Mira **dos** cosas. Primero la base: `comentarios()` lee lo guardado desde otra conexión. Después, el código. El código es lo que la aplicación dice que hizo; la base, lo que hizo. Un servidor puede contestar 400 y haber guardado igual.

## Primero en rojo

Escribí la prueba **antes** de arreglar, y mirala fallar. Una prueba que falla con la falla y pasa con el arreglo te muestra que nota la diferencia. Si la escribís después y pasa a la primera, no sabés si pasó por el arreglo o si pasaría siempre.

La salida tiene dos palabras que conviene distinguir:

- **`FAIL`**: la prueba llegó a comparar y no dio lo esperado. Es lo que buscás antes del arreglo.
- **`ERROR`**: la prueba se cortó antes, por ejemplo por un nombre mal escrito. No dice nada sobre la regla.

Leé siempre el motivo. Una prueba puede fallar por otra cosa y dejarte tranquilo igual.

## Dos cuidados

**Cambiá una sola cosa.** Se parte de un envío válido y se rompe un dato. Si el tipo y la fecha están mal a la vez y el servidor rechaza, no sabés por cuál de los dos.

```python
{**VALIDO, "tipo": "television"}
```

`**VALIDO` copia los pares de ese diccionario, y lo que sigue reemplaza uno. `VALIDO` está en `apoyo.py` y es lo que manda la página cuando se completa bien.

**Tené un control.** Es una prueba que manda el envío válido y espera que se guarde. Pasa antes y pasa después, así que no prueba ninguna regla. Sirve para otra cosa: muestra que tus pedidos llegan hasta donde se guarda. Sin control, una prueba de rechazo puede pasar porque el cliente no había entrado con una cuenta, porque la ruta estaba mal escrita o porque la aplicación rechaza todo.

## Para completar: el campo que falta

El título puede venir vacío o puede no venir. Son dos envíos distintos. Para el segundo hay que sacar el campo:

```python
sin_titulo = {campo: valor for campo, valor in VALIDO.items() if campo != ____}
respuesta = self.cliente.post("/reparaciones", data=sin_titulo)
self.assertEqual(____, [])
self.assertEqual(____, 400)
```

La primera línea arma un diccionario con todos los pares de `VALIDO` menos uno. Pensá qué va en cada hueco: lo vas a escribir en la práctica.

> **Fuente:** qué hace el cliente de prueba y cómo se mandan los datos de un formulario, de «Sending Requests with the Test Client» y «Form Data» en [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), de Pallets; solo se enlaza. `setUp`, `addCleanup` y la diferencia entre falla y error, de la documentación de [unittest](https://docs.python.org/es/3/library/unittest.html), de Python Software Foundation; solo se enlaza. Los programas y las explicaciones son propios.
