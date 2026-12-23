# Tres pruebas y seis cambios

La práctica suma 165 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se escribe algo, no para que te den las pruebas ni las respuestas. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso es ficticio: una cooperativa de vivienda registra los **arreglos**, las reparaciones que piden sus habitantes. **Un pedido** es siempre un pedido HTTP. La aplicación ya está hecha y hoy no la cambiás: escribís sus pruebas.

Hacen falta Python 3.10 o posterior e internet para instalar Flask una vez. Después, todo corre en tu máquina y sin levantar un servidor. Los comandos dicen `python3` hasta que actives el entorno; en Windows, escribí `py`. Si no podés instalar Flask, escribí igual las pruebas y las predicciones, compará con las **salidas guardadas** del final y anotá «leído», no «ejecutado». La parte 6 y el error plantado no lo necesitan.

**Si algo falla,** no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. Leer y preparar (30 min)

1. Leé «Organización del código de pruebas» en la documentación de [unittest](https://docs.python.org/es/3/library/unittest.html#organizing-test-code); algunos párrafos están sin traducir. Alcanza hasta el párrafo que habla de *test fixture*. Copiá las palabras que dicen cada cuánto corre `setUp()`, y las que dicen qué diferencia hay entre una falla y un error.
2. Leé «Sending Requests with the Test Client», con «Form Data», en la [documentación de Flask](https://flask.palletsprojects.com/en/stable/testing/#sending-requests-with-the-test-client), en inglés. Usa `pytest`; vos vas a escribir lo mismo con `unittest`. ¿Qué dato de la respuesta te da el texto de la página?
3. Conseguí el laboratorio. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` trae el repositorio; si no tenés Git, bajá [el .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Entrá en `tramos/desarrollo-web/labs/08-pruebas-que-fallan`, armá tu copia y entrá en ella:

   ```sh
   python3 laboratorio.py preparar
   cd trabajo
   ```

   **Desde acá, todo se corre en `trabajo`.**
4. Creá un **entorno virtual**, una carpeta con su propio Python y sus propios paquetes, y activalo. En Linux y macOS:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   En Windows:

   ```sh
   py -m venv .venv
   .venv\Scripts\activate
   ```

   Vale para esa terminal: si abrís otra, activalo también ahí.
5. Instalá Flask y los paquetes que necesita, en las versiones que dice el archivo:

   ```sh
   python -m pip install -r requirements.txt
   ```

6. Abrí `app.py` y `reglas.py`, y ubicá dónde se cumple cada cosa **prometida**:
   - `GET /arreglos` muestra todos los arreglos, en cualquier estado.
   - `POST /arreglos` guarda el título, el detalle y el sector como se escribieron, salvo los espacios de las puntas, y contesta 303. El arreglo empieza en estado `nuevo`.
   - Si falta el título, si pasa de 80 caracteres o si el sector no está en la lista, contesta 422 y no guarda nada.
   - Todavía no hay cuentas para entrar: `creado_por` lo pone el servidor y es siempre 1, una persona inventada.
7. `arreglos.db` es la **base de trabajo**, la que usaría la aplicación. Tiene cuatro arreglos. Anotá su huella, un número que sale de todo el contenido del archivo y cambia si el archivo cambia:

   ```sh
   python ../laboratorio.py huella
   ```

**Para retomar:** guardá las dos frases, la huella y la carpeta `trabajo`. La próxima vez, entrá en ella y activá el entorno.

## 2. La lista (25 min)

1. Abrí `test_arreglos.py`. Ya trae la carpeta temporal y dos ayudas: `poner`, que agrega un arreglo directamente en la base, y `guardados`, que devuelve lo que hay en ella. ¿Por qué ninguna de las dos corre como prueba?
2. En `setUp` faltan tres líneas. Escribilas: `crear_base(…)` arma las tablas en el archivo que recibe; `create_app({…})` recibe la configuración, con `"TESTING"` y `"BASE"`; y `self.cliente` guarda el cliente de prueba. **Si te olvidás de `"BASE"`, la aplicación usa la base de trabajo.**
3. Escribí la primera prueba, la de la lista. Poné al menos dos arreglos, pedí `/arreglos` y mirá el código y que cada título esté en la página. `self.assertIn(a, b)` exige que `a` esté dentro de `b`. Antes, releé lo prometido y decidí **en qué estado** poner cada uno: `nuevo`, `en_curso` o `cerrado`.
4. Predecí qué va a mostrar y corré:

   ```sh
   python -m unittest -v
   ```

   Con `-v` muestra el nombre de cada prueba.
5. Cambiá un título en el `assertIn` por uno que no pusiste, corré y leé la falla. ¿`F` o `E`? Volvelo a dejar bien.

**Para retomar:** guardá `test_arreglos.py` con una prueba que pasa.

## 3. Un envío que entra y uno que no (30 min)

Los sectores de la lista son `Escalera`, `Garaje`, `Lavadero`, `Patio` y `Terraza`.

1. **El válido.** Mandá un `POST` a `/arreglos` con título, detalle y sector. Mirá las dos cosas: el código y lo que devuelve `guardados()`.
2. **El rechazado.** Elegí **una sola** regla para romper y anotá cuál. Mirá también las dos cosas.
3. Corré las tres. Si alguna falla, leé qué llegó y qué esperabas antes de tocar nada: ¿está mal la prueba o la aplicación? Hoy, la aplicación que trae el laboratorio cumple lo prometido.
4. Copiá el rechazado en papel y tapá la línea que mira `guardados()`. ¿Qué error de la aplicación dejaría pasar así?
5. Corré `python ../laboratorio.py huella` y compará con la que anotaste.

**Para retomar:** guardá las tres pruebas. No agregues más por ahora.

## 4. Seis cambios (35 min)

El laboratorio trae seis cambios. **Cinco rompen algo de lo prometido y uno solo cambia un nombre interno.** Cada uno se aplica en una copia, con tus pruebas adentro.

1. Aplicá el primero:

   ```sh
   python ../laboratorio.py cambio 1
   ```

   Muestra qué líneas salen, con `-`, y cuáles entran, con `+`. Las que empiezan con un espacio no cambian.
2. **Antes de correr nada**, decidí si algo de lo prometido es distinto para quien usa la aplicación. Después escribí en `cambios.txt`, en «previsto», el nombre de la prueba que esperás que falle, o `ninguna`.
3. Corré tus pruebas sobre la copia. `-s` dice en qué carpeta buscarlas:

   ```sh
   python -m unittest discover -s copias/cambio-1
   ```

4. Anotá en «primera vez» lo que falló. Leé el motivo: que falle la prueba que esperabas por **otra** razón también cuenta como sorpresa.
5. Repetí con los otros cinco, de a uno. No cambies ningún «previsto» después de correr, ni toques tus pruebas entre uno y otro.

**Para retomar:** guardá `cambios.txt`. Las copias se pueden borrar: se arman de nuevo.

## 5. Lo que nadie miraba (20 min)

1. Separá las filas que dicen `ninguna`. ¿Cuál es el cambio de nombre? Las otras, si hay, son cambios que rompen algo y pasaron.
2. **Si alguno pasó,** escribí qué comportamiento quedó sin mirar. Sumá la prueba que falta, o la comprobación que falta en una que ya tenés.

   **Si no pasó ninguno,** quitá una comprobación tuya, predecí qué cambio se va a escapar y volvé a aplicar ese cambio. Después, volvé a ponerla.
3. Corré todas sin cambios: tienen que pasar. Volvé a aplicar los seis, porque cada copia lleva las pruebas del momento en que se armó, y completá «al final».
4. Compará la huella de la base de trabajo con la de la parte 1.
5. **Antes de revisar**, anotá qué fila te da más dudas. Después corré:

   ```sh
   python ../laboratorio.py revisar
   ```

   Corre tus pruebas, juntas y de a una, sobre la aplicación y sobre cada cambio, y compara con tu tabla. Haber previsto mal no es un error.

**Para retomar:** guardá `test_arreglos.py` y `cambios.txt`.

## 6. El taller de bicicletas (25 min)

En papel, sin ayuda. Caso ficticio: el código se escribió para la clase.

Un taller recibe turnos por una página. Cada turno es para una, dos o tres bicicletas:

```python
@app.post("/turnos")
def reservar():
    nombre = request.form.get("nombre", "").strip()
    bicis = request.form.get("bicis", "")
    avisos = []
    if not nombre:
        avisos.append("Falta el nombre.")
    if bicis not in ("1", "2", "3"):
        avisos.append("Elegí de 1 a 3 bicicletas.")
    if avisos:
        return " ".join(avisos), 422
    with closing(sqlite3.connect(app.config["BASE"])) as base:
        base.execute("INSERT INTO turnos (nombre, bicis) VALUES (?, ?)", (nombre, int(bicis)))
        base.commit()
    return redirect("/turnos", code=303)
```

Lorena escribió las pruebas. Cada una arma su base, y `guardados()` devuelve las filas como pares, por ejemplo `[("Ema", 2)]`. Las tres pasan:

```python
def test_reserva(self):
    respuesta = self.cliente.post("/turnos", data={"nombre": "Ema", "bicis": "2"})
    self.assertEqual(respuesta.status_code, 303)
    self.assertEqual(len(self.guardados()), 1)

def test_rechaza_nueve_bicis(self):
    respuesta = self.cliente.post("/turnos", data={"bicis": "9"})
    self.assertEqual(respuesta.status_code, 422)
    self.assertEqual(self.guardados(), [])

def test_falta_el_nombre(self):
    respuesta = self.cliente.post("/turnos", data={"nombre": "", "bicis": "1"})
    self.assertIn("Falta el nombre.", respuesta.text)
```

Cuatro cambios, cada uno en su copia:

- **A.** Se borran las dos líneas que controlan `bicis`.
- **B.** En el `INSERT`, `int(bicis)` pasa a ser `1`.
- **C.** El aviso «Falta el nombre.» pasa a decir «Escribí tu nombre.». Lo pidió el taller.
- **D.** Se borran las dos líneas que controlan `nombre`.

Entregá:

- para cada cambio, qué pruebas fallan, y la línea de la prueba o del código que lo explica;
- las líneas que cambiarías en las pruebas para que avisen de los cambios de esta lista que hoy se escapan, y nada más que esas;
- en el C, qué corregirías, la aplicación o la prueba, y por qué;
- un dictamen de esta frase de Lorena: «Hay una prueba de las nueve bicicletas y pasa, así que esa regla está cuidada».

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 23 de diciembre de 2026 en Ubuntu 24.04, con Python 3.12.3, Flask 3.1.3 y las pruebas de la solución. Muestran nombres de pruebas y motivos: miralas recién después de escribir las tuyas. Se acortaron las rutas de los archivos, y los tiempos, que cambian en cada corrida, se pusieron en cero.

**A. Las tres primeras pruebas, sin cambios**, con `python -m unittest -v`:

```text
test_envio_sin_titulo (test_arreglos.PruebasDeArreglos.test_envio_sin_titulo) ... ok
test_envio_valido (test_arreglos.PruebasDeArreglos.test_envio_valido) ... ok
test_lista (test_arreglos.PruebasDeArreglos.test_lista) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
```

**B. El cambio 2 con esas tres pruebas:**

```text
.F.
======================================================================
FAIL: test_envio_valido (test_arreglos.PruebasDeArreglos.test_envio_valido)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "copias/cambio-2/test_arreglos.py", line 49, in test_envio_valido
    self.assertEqual(self.guardados(), [{
AssertionError: Lists differ: [] != [{'titulo': 'Portón que no cierra', 'detal[74 chars]: 1}]

Second list contains 1 additional elements.
First extra element 0:
{'titulo': 'Portón que no cierra', 'detalle': 'Queda abierto.', 'sector': 'Garaje', 'estado': 'nuevo', 'creado_por': 1}

- []
+ [{'creado_por': 1,
+   'detalle': 'Queda abierto.',
+   'estado': 'nuevo',
+   'sector': 'Garaje',
+   'titulo': 'Portón que no cierra'}]

----------------------------------------------------------------------
Ran 3 tests in 0.000s

FAILED (failures=1)
```

**C. El cambio 3 con esas tres pruebas:**

```text
F..
======================================================================
FAIL: test_envio_sin_titulo (test_arreglos.PruebasDeArreglos.test_envio_sin_titulo)
----------------------------------------------------------------------
Traceback (most recent call last):
  File "copias/cambio-3/test_arreglos.py", line 57, in test_envio_sin_titulo
    self.assertEqual(self.guardados(), [])
AssertionError: Lists differ: [{'titulo': '', 'detalle': 'Queda abierto.[54 chars]: 1}] != []

First list contains 1 additional elements.
First extra element 0:
{'titulo': '', 'detalle': 'Queda abierto.', 'sector': 'Garaje', 'estado': 'nuevo', 'creado_por': 1}

+ []
- [{'creado_por': 1,
-   'detalle': 'Queda abierto.',
-   'estado': 'nuevo',
-   'sector': 'Garaje',
-   'titulo': ''}]

----------------------------------------------------------------------
Ran 3 tests in 0.000s

FAILED (failures=1)
```

**D. El cambio 6 con esas tres pruebas:**

```text
...
----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
```

**E. La base de trabajo**, al empezar y al terminar. La huella de la tuya va a ser otra, porque guarda también la hora en que se creó:

```text
arreglos.db: 4 arreglos, huella 0e75536abaf0eb08
```

> **Fuente:** «Organización del código de pruebas» y «Descubrimiento de pruebas», de la documentación de [unittest](https://docs.python.org/es/3/library/unittest.html), y los entornos virtuales, del [tutorial de Python](https://docs.python.org/es/3/tutorial/venv.html), de la Python Software Foundation: solo enlace y paráfrasis. El cliente de prueba, de [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), en inglés, de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt); cambios: resumen, y ejemplos propios con `unittest`. El laboratorio y los casos son propios.
