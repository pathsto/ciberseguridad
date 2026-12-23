# Cuatro envíos que la pantalla no ofrece

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, la guía de validación de OWASP y la documentación de Flask y de Python. Sirven para buscar cómo se escribe algo, no para que te den las pruebas o el arreglo hechos. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 170 minutos en seis partes. Podés cortar al terminar cualquiera y seguir otro día.

**Si ya mandaste formularios a un servidor propio sin pasar por la página**, por ejemplo en Desarrollo de software y web, prepará los archivos, leé los cuatro envíos del punto 2 de la parte 2 y empezá por la parte 3.

**Qué necesitás.** Una terminal, un editor de texto y Python 3.10 o posterior. Hace falta conexión una sola vez, para instalar Flask, la herramienta con la que está escrita la aplicación.

**Los archivos.** Bajá el repositorio y copiá la carpeta inicial. Después armá un **entorno virtual**: una carpeta, `.venv`, donde se instala Flask sin tocar el Python de tu sistema.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/02-lo-que-la-pantalla-no-permite/inicial taller02
cd taller02
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`-m venv .venv` crea el entorno, y `. .venv/bin/activate` lo activa en esa terminal. `pip` es el instalador de Python, y `requirements.txt` dice qué versión de Flask instalar. Si cerrás la terminal, volvé a la carpeta y repetí solo la línea que activa.

Sin `git`, bajá el ZIP desde la página del repositorio y copiá esa carpeta a mano. En Windows, creá el entorno con `py -m venv .venv`, activalo con `.venv\Scripts\activate` y después escribí `python` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `taller/reparaciones.py` | Las rutas. La falla está en `crear`, al final. Es el único archivo de la aplicación que vas a cambiar |
| `taller/templates/nueva.html` | El formulario |
| `apoyo.py` | Arma un taller de prueba con una base temporal. Trae `VALIDO`, un envío bien completado |
| `explorar.py` | Manda envíos y muestra qué se guardó. Le faltan cuatro |
| `pruebas/test_modelo.py` | La prueba de la lectura 2, y otra más |
| `pruebas/test_crear.py` | El control. Faltan tus pruebas |
| `validar_no_alcanza.py` | Para la parte 5 |
| `servir.py` | Optativo: abre el taller en el navegador |

El resto de `taller/` se ocupa de las cuentas, las sesiones y las páginas. Funciona y no hace falta leerlo. El caso, las cuentas y los datos son ficticios. Para las pruebas, hoy es siempre el 10 de marzo de 2027.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `No module named 'flask'`: el entorno no está activado, o falta instalar.
- `No module named 'apoyo'` o `'taller'`: no estás en la carpeta `taller02`.
- `ensurepip is not available`: en Ubuntu y Debian, el módulo `venv` se instala aparte, con el paquete `python3-venv`.
- `IndentationError` o `SyntaxError`: mirá la línea que indica y la anterior.
- Si `pip` no puede descargar, seguí con las salidas guardadas, como se explica abajo.

**Si no podés instalar Flask,** leé los programas, escribí igual las predicciones, las pruebas y el arreglo, y compará con las salidas que trae la solución. En tu informe anotá «leído», no «ejecutado».

## 1. Qué promete la pantalla (25 min)

Abrí la [guía de validación de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html), en inglés, y leé «Input Validation Strategies». Después, en [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), también en inglés, leé «Sending Requests with the Test Client». Sus ejemplos usan otra herramienta de pruebas, pytest; los pedidos se mandan igual. Contestá con tus palabras:

1. ¿Qué dos cosas hay que validar en cada dato? Da un ejemplo del taller que cumpla la primera y no la segunda.
2. Según la guía, ¿qué pasa con los apóstrofos si se los bloquea?
3. ¿Dónde se mira el texto de la respuesta, y con qué se mandan los datos de un formulario?

Ahora leé `taller/templates/nueva.html`. Lo que está entre `{{ }}` lo completa el servidor. Armá una tabla con un renglón por campo, el oculto incluido:

| Campo | Qué límite le pone la página | ¿Lo repite `crear`? |
| --- | --- | --- |

Para la última columna leé la función `crear`, al final de `taller/reparaciones.py`, y la tabla `reparaciones` en `taller/esquema.sql`. En `crear`, `pedir_rol("cliente")` corta con 403 si no entró una cuenta de cliente; `abierta()` da la conexión con la base; `cursor.lastrowid` es el número de la fila nueva, y `redirect(url_for(...), 303)` manda a la página de esa reparación. En tu arreglo, las cuatro quedan como están.

Si las páginas no abren o no leés en inglés, contestá con las tres lecturas de la clase y anotá que no lo cotejaste. Con eso alcanza para seguir.

**Para retomar:** guardá la tabla.

## 2. Mandar lo que la pantalla no permite (30 min)

1. Corré `python3 explorar.py`. Manda el envío válido y muestra qué quedó en la base.
2. Vas a mandar cuatro envíos, cada uno con **un solo** cambio respecto de `VALIDO`:
   - un tipo que no está en la lista: `television`;
   - un costo de `1`;
   - una fecha del día anterior: `2027-03-09`;
   - sin el campo `titulo`. No vacío: ausente.
3. **Predicción.** Antes de escribir nada, completá esta tabla:

   | Envío | ¿Qué código contesta? | ¿Se guarda? ¿Qué queda en ese campo? |
   | --- | --- | --- |

4. Agregalos al diccionario `ENVIOS` de `explorar.py` y correlo.
5. ¿Cuál te sorprendió? Explicá qué quedó en `titulo`, y por qué no hubo un error.
6. ¿Qué diría la pantalla del taller sobre estas cuatro reparaciones? ¿Quién se daría cuenta, y cuándo?

**Para retomar:** guardá `explorar.py` y su salida.

## 3. Las pruebas, primero en rojo (35 min)

**Todavía no toques `crear`.**

1. Leé `pruebas/test_modelo.py` y corré:

   ```sh
   python3 -m unittest discover -s pruebas
   ```

   `discover -s pruebas` busca los archivos de esa carpeta que empiezan con `test` y corre sus pruebas. Cada punto es una que pasó.
2. En `pruebas/test_crear.py`, escribí cuatro pruebas, una por envío. Tienen que mirar **la base**, con `self.nuevas()`, y también el código cuando el envío se rechace. Un envío rechazado contesta 400.
3. Con el costo hay que decidir: el servidor puede rechazar el envío o puede guardarlo con el costo correcto. Elegí uno y escribí la prueba para eso.
4. **Predicción.** ¿Cuántas van a pasar, cuántas van a decir `FAIL` y cuántas `ERROR`? ¿En qué línea se va a cortar cada una?
5. Correlas y guardá la salida en `antes.txt`:

   ```sh
   python3 -m unittest discover -s pruebas 2> antes.txt
   ```

   `unittest` escribe por la salida de errores. `2>` la manda al archivo.
6. Leé el motivo de cada falla. Si alguna dice `ERROR`, o falla por otra cosa, corregí la prueba. Si alguna pasa, buscá por qué: todavía no hay arreglo.

**Para retomar:** guardá `test_crear.py` y `antes.txt`.

## 4. El arreglo, en el servidor (45 min)

Estas son las reglas:

| Campo | Regla |
| --- | --- |
| `tipo` | Obligatorio. Uno de los que están en `COSTOS` |
| `titulo` | Obligatorio. Entre 1 y 80 caracteres, sin contar los espacios de las puntas |
| `apellido` | Obligatorio. Entre 1 y 60 caracteres, sin contar los espacios de las puntas |
| `fecha` | Obligatoria. Una fecha que exista, desde hoy hasta 90 días después, con los dos extremos incluidos |
| `costo` | El que se guarda lo calcula el servidor a partir del tipo. Si llega otro, corregilo o rechazá el envío, según lo que elegiste en la parte 3. Un envío que no trae este campo también tiene que entrar |

Un envío que no cumple contesta 400, no guarda nada y vuelve a mostrar el formulario con lo que hay que corregir. Si preferís el código 422, también sirve: usalo en todos, y en tus pruebas.

1. En `taller/reparaciones.py`, escribí una función que reciba los datos y la fecha de hoy, y devuelva los valores comprobados y los errores, como `revisar_turno` en la lectura 3. Hoy es `current_app.config["HOY"]()`. No uses `date.today()`: la prueba no podría elegir el día. Vas a necesitar `date`: agregalo al `import` de `datetime`.
2. Usala en `crear`. Para volver a mostrar la página, `formulario(datos, errores)` ya está hecha.
3. **Predicción.** ¿Cuántas pruebas pasan ahora? Corré las pruebas y guardá la salida en `despues.txt`.
4. Sumá pruebas de lo que **tiene que seguir entrando**: un apellido con apóstrofo, uno con tilde y un título con un emoji. Comprobá que quede guardado igual que como se mandó.
5. Sumá los bordes: hoy, 90 días después y 91 días después; un título de 80 caracteres y uno de 81. `"t" * 80` arma el primero. Corré todo otra vez y volvé a guardar la salida en `despues.txt`.
6. **Rompelo a propósito.** Sacá una de las reglas y corré las pruebas. ¿Falla la que esperabas, y solo esa? Volvé a ponerla.
7. Corré el verificador desde `taller02`, con el entorno activado:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/02-lo-que-la-pantalla-no-permite/check.sh .
   ```

   En Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\02-lo-que-la-pantalla-no-permite\comprobar.py .`

El verificador trabaja sobre una copia. Le manda envíos propios a tu aplicación y después le hace siete cambios, de a uno: cada cambio tiene que hacer fallar alguna de tus pruebas. Un «Todo bien» no dice que tus predicciones y tus explicaciones estén bien.

**Optativo.** El campo oculto ya no hace falta. Sacalo de `nueva.html`, junto con la línea del `<script>`, y corré todo otra vez. Si querés ver el formulario, `python3 servir.py` abre el taller en `http://127.0.0.1:8018`, solo para tu máquina, y muestra una clave al azar para cada cuenta. Se corta con Ctrl y C.

**Para retomar:** guardá `reparaciones.py`, `test_crear.py`, `despues.txt` y la salida del verificador.

## 5. Un dato correcto, mal usado (12 min)

1. Leé `validar_no_alcanza.py`. El apellido y el título cumplen todas tus reglas.
2. **Predicción.** Escribí qué va a mostrar cada uno de los cuatro puntos. Después correlo.
3. Tu `crear` guarda `D'Ávila` sin problema. ¿Qué parte de `crear` lo hace posible: tu validación u otra cosa?
4. Alguien propone rechazar el apóstrofo y el signo `<`, «y así cerramos la inyección». Contestale en tres frases: a quién deja afuera, qué no cubre y dónde va cada arreglo.

**Para retomar:** guardá la salida y tu respuesta.

## 6. Sin ayuda: el alquiler de bicicletas (23 min)

En papel. Caso ficticio. Un local alquila bicicletas por día. El formulario tiene un `<select>` con dos planes, dos fechas que no dejan elegir días pasados y una cantidad entre 1 y 4. El servidor hace esto, y hoy es el 10 de marzo de 2027:

```python
from datetime import date

PRECIOS = {"paseo": 3000, "montaña": 5000}


def revisar(datos, hoy):
    errores = []
    if datos.get("plan") not in PRECIOS:
        errores.append("plan")
    try:
        desde = date.fromisoformat(datos.get("desde", ""))
        hasta = date.fromisoformat(datos.get("hasta", ""))
        if desde < hoy or hasta < hoy:
            errores.append("fechas")
    except ValueError:
        errores.append("fechas")
    try:
        cantidad = int(datos.get("cantidad", ""))
        if cantidad > 4:
            errores.append("cantidad")
    except ValueError:
        errores.append("cantidad")
    return errores


def total(datos):
    desde = date.fromisoformat(datos["desde"])
    hasta = date.fromisoformat(datos["hasta"])
    dias = (hasta - desde).days + 1
    return PRECIOS[datos["plan"]] * int(datos["cantidad"]) * dias
```

Si `revisar` no devuelve errores, se guarda el alquiler con lo que da `total`. Llegan seis envíos:

| | plan | desde | hasta | cantidad | otro campo |
| --- | --- | --- | --- | --- | --- |
| A | `paseo` | `2027-03-10` | `2027-03-12` | `2` | |
| B | `gratis` | `2027-03-10` | `2027-03-12` | `2` | |
| C | `paseo` | `2027-03-10` | `2027-03-12` | `-2` | |
| D | `paseo` | `2027-03-15` | `2027-03-12` | `2` | |
| E | `paseo` | `2027-03-10` | `2027-03-12` | `2` | `total` = `1` |
| F | `paseo` | `2027-03-15` | `2027-03-12` | `-2` | |

Quien lo escribió anotó: «Todos los campos se validan en el servidor y el total lo calcula el servidor, así que nadie puede pagar de menos. Además hay una prueba: manda el plan `gratis`, mira que no se guarde nada y pasa. Pasaba también antes de agregar `revisar`, y la respuesta siempre fue 403».

Entregá:

- qué pasa con cada envío y, si se guarda, con qué total;
- un dictamen de la nota: qué parte es cierta y qué conclusión no se sigue;
- las reglas que faltan, escritas en palabras o en código, y por qué no alcanza con agregar solo «el total tiene que ser mayor que cero»;
- qué dice de verdad esa prueba, y qué le cambiarías;
- qué no podés saber con lo que hay acá.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
