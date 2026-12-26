# Tres fallas y un registro

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, las guías de OWASP y la documentación de Python y de Flask. Sirven para buscar cómo se escribe algo, no para que te den las pruebas o el arreglo hechos. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

La práctica suma 195 minutos en seis partes. El mejor lugar para cortar es al terminar la parte 3: hasta ahí son las tres fallas, y después viene el registro. Los minutos de cada parte no cuentan la preparación.

**Las fallas se provocan solo en esta copia del taller,** que corre en tu máquina con datos inventados. Provocar errores en una aplicación ajena, sin autorización escrita, no es parte de esta práctica ni está bien.

**Qué necesitás.** Una terminal, un editor de texto y Python 3.10 o posterior. Hace falta conexión una sola vez, para instalar Flask, la herramienta con la que está escrita la aplicación.

**Los archivos.** Bajá el repositorio y copiá la carpeta inicial. Después armá un **entorno virtual**: una carpeta, `.venv`, donde se instala Flask sin tocar el Python de tu sistema.

```sh
git clone https://github.com/pathsto/ciberseguridad
cp -R ciberseguridad/tramos/seguridad-web/labs/15-fallar-sin-abrir-la-puerta/inicial taller15
cd taller15
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

`cp -R` copia una carpeta con todo lo que tiene adentro. `-m venv .venv` crea el entorno, y `. .venv/bin/activate` lo activa en esa terminal. `pip` es el instalador de Python, y `requirements.txt` dice qué versión de Flask instalar. Si cerrás la terminal, volvé a la carpeta y repetí solo la línea que activa.

Sin `git`, bajá el ZIP desde la página del repositorio y copiá esa carpeta a mano. En Windows, creá el entorno con `py -m venv .venv`, activalo con `.venv\Scripts\activate` y después escribí `python` donde dice `python3`. No probamos la práctica en Windows ni en Mac: si algo da distinto, anotalo.

| Archivo | Qué es |
| --- | --- |
| `taller/permisos.py` | Quién puede ver cada reparación |
| `taller/trabajo.py` | Terminar una reparación: tres cambios en la base |
| `taller/errores.py` y `taller/templates/error.html` | La página que se ve cuando algo falla. El segundo es su **plantilla**: el HTML, con huecos `{{ }}` que completa el programa |
| `taller/registro.py` | Anota los eventos |
| `taller/ingreso.py` | Entrar y salir. Se cambian dos renglones |
| `provocar.py` | Provoca las tres fallas y muestra qué quedó |
| `apoyo.py` | Arma un taller de prueba, con una base y un registro temporales |
| `pruebas/test_modelo.py` | La prueba del permiso, para tomar de modelo, y los controles del uso común |
| `pruebas/test_fallas.py` | Acá van tus ocho pruebas |
| `servir.py` | Optativo: abre el taller en el navegador |

El resto funciona y no hace falta leerlo. El caso, las cuentas y los datos son ficticios. Ana y Bruno son clientes, Tomás repara y Carla coordina. Las reparaciones 1, 3 y 5 son de Ana, y la 2 y la 4, de Bruno. Bruno autorizó a Ana a ver la 2. En la 4, la lista de autorizadas quedó vacía por error. Quedan dos pantallas y ninguna batería.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje.

- `No module named 'flask'`: el entorno no está activado, o falta instalar.
- `No module named 'apoyo'` o `'taller'`: no estás en la carpeta `taller15`.
- `ensurepip is not available`: en Ubuntu y Debian, el módulo `venv` se instala aparte, con el paquete `python3-venv`.
- `NameError`: falta un `import` al comienzo de ese archivo.
- Si una prueba dice `ERROR` y no `FAIL`, se cortó antes de comparar: leé el último renglón de ese bloque.
- Si una página da 500 y no sabés por qué, mirá en el registro el campo `error`, o corré la prueba y leé lo que muestra la terminal.

**Si no podés instalar Flask,** leé los programas, hacé las predicciones, escribí igual las pruebas y los arreglos, y compará con las salidas de la solución. En tu informe anotá «leído» en lo que no corriste.

## 1. Dónde está la duda (25 min)

Leé tres secciones cortas, las tres en inglés:

- «How to prevent», en [A10 de OWASP Top 10:2025](https://top10.owasp.org/2025/A10_2025-Mishandling_of_Exceptional_Conditions/).
- «Which events to log» y «Data to exclude», en la [guía de registros de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html).

Contestá con tus palabras:

1. Según A10, ¿qué hay que hacer con una operación que falló por la mitad? ¿Qué riesgo tiene tratar de seguirla?
2. De la lista de lo que siempre conviene anotar, elegí tres eventos que existan en este taller.
3. ¿Qué dice la guía sobre los identificadores de sesión? ¿Hay una manera de seguir una sesión sin escribirlo?

Ahora leé `permisos.py`, `trabajo.py`, `errores.py` y `registro.py`, y completá un renglón por cada uno:

| Archivo | Qué puede fallar o llegar | Qué hace hoy el programa | Qué tendría que hacer |
| --- | --- | --- | --- |

Si las páginas no abren, contestá con las lecturas y anotá que no lo cotejaste.

**Para retomar:** guardá la tabla.

## 2. Provocar las tres (25 min)

1. **Predicción.** `provocar.py` hace esto en un taller de prueba: Ana pide la reparación 4, que es de Bruno; Tomás termina la 3 sin baterías en el depósito; alguien prueba entrar con distintos nombres y claves, y Ana le pide un resumen al agente. Escribí qué código va a recibir cada pedido, cómo va a quedar la 3 y qué renglones va a tener el registro.
2. Corré `python3 provocar.py`, guardá la salida y compará. La base muestra el estado de la reparación, cuántos comentarios tiene y los repuestos que quedan.
3. ¿Qué mostró la página de error que no hacía falta? Marcá una consulta y una ruta.
4. En el registro, buscá: un dato que no tendría que estar, un renglón que no corresponde a ningún pedido, algo que hizo el agente y figura como hecho por Ana, y qué quedó anotado de la falla de Tomás.
5. ¿Por qué Ana vio la 4 sin que nadie le diera permiso? Señalá el renglón de `permisos.py`.

**Para retomar:** guardá la salida.

## 3. Negar, deshacer y no contar (40 min)

**Todavía no toques la carpeta `taller`.**

1. Leé `pruebas/test_modelo.py`. La prueba del permiso ya está escrita.
2. En `pruebas/test_fallas.py` escribí dos:
   - que, si terminar la 3 falla, todo quede **como estaba**. `self.tomas.post("/reparaciones/3/terminar")` manda el pedido. `self.taller.como_quedo(3)` da el estado, la cantidad de comentarios y los repuestos: guardalo antes y compará después;
   - que la página de error no muestre la consulta, la ruta ni el traceback.
3. **Predicción.** ¿Cuáles van a fallar? Corré las pruebas y guardá la salida:

   ```sh
   python3 -m unittest discover -s pruebas 2> antes-fallas.txt
   ```

   `discover -s pruebas` busca los archivos de esa carpeta que empiezan con `test` y corre sus pruebas. `2>` manda al archivo la salida de errores, que es donde escribe `unittest`.
4. Arreglá las tres fallas. Estas son las reglas:

   | Qué | Regla |
   | --- | --- |
   | El permiso | Si la lista de autorizadas no se puede leer, no autoriza a nadie. No alcanza con prever el texto vacío: también puede decir `5` o `null`, que son JSON y no son una lista. Un dato roto en una reparación no deja a nadie sin la lista de las demás |
   | La operación | Los tres cambios se guardan juntos o no se guarda ninguno, falle el que falle. La respuesta avisa que no se pudo |
   | La página | Ante algo inesperado, código 500, un mensaje general y la referencia. Nada de consultas, rutas, nombres de archivo ni tipos de excepción. Los 403 y los 404 siguen igual |

   Para la referencia, `registro.py` ya trae la función `referencia()`: da un código al azar, el mismo durante todo el pedido. En `errores.py` se importa con `from .registro import referencia`. Lo que le pasás a `render_template` con un nombre se muestra en la plantilla con ese nombre: `{{ referencia }}`.
5. Corré las pruebas de nuevo.
6. Alguien propone otro arreglo para la operación: descontar primero el repuesto y dejar los tres `commit` como están. ¿Tu prueba pasa con eso? ¿Qué puede quedar a medias igual?

**Si te trabás:** `with con:` va en lugar de los `commit`, con los tres cambios adentro. Si después del arreglo todas las pruebas dan `ERROR`, leé el último renglón del primer bloque: suele faltar un `import`.

**Si preferís contestarle a Tomás «no quedan baterías»** con un código 400 o 409, vale: es un error previsto, y en la parte 4 va al registro como `negado`. Contestalo solo si lo que falló es el depósito: `IntegrityError` también sale cuando se rompe otra regla de la base. Para probar la página general provocá otra falla, por ejemplo con `self.taller.en_la_base("DROP TABLE comentarios")`, que borra esa tabla en la base de prueba, y pidiendo después `/reparaciones/1` con la cuenta de Ana.

**Para retomar:** guardá los archivos y las dos salidas.

## 4. Un registro que se pueda leer (60 min)

1. Estas son las reglas. Un evento por renglón, cada uno un objeto JSON:

   | Campo | Regla |
   | --- | --- |
   | `hora` | UTC, terminada en `+00:00` o en `Z`. Se obtiene con `datetime.now(timezone.utc).isoformat(timespec="seconds")` |
   | `actor` | El nombre de la cuenta que entró. `agente`, si actúa el agente. `null`, si nadie entró. En Python, `null` se escribe `None` |
   | `a_nombre_de` | Con el agente, el nombre de la persona. Si no, `null` |
   | `accion`, `objeto`, `resultado` | Los que ya recibe `anotar` |
   | `referencia` | La de `referencia()` |

   Los errores llevan un campo más, `error`, con qué excepción fue y en qué función: lo arma `lugar(error)`. No entra ningún otro dato: ni claves, ni cookies, ni tokens, ni el mensaje de la excepción, ni lo que va después del `?` en una dirección.
2. En `test_fallas.py` escribí seis pruebas más:
   - que, cuando Ana pide la 4, quede un evento con resultado `error` sobre `reparacion:4`;
   - que la referencia de la página de error sea la de su evento;
   - que, cuando Ana ve la 1, el evento tenga los siete campos con lo que corresponde;
   - que un nombre con un salto de línea, `"ana\n10/03 09:00 carla salir cuenta:carla"`, deje un solo evento y sin `actor`;
   - que no se anoten las claves ni la cookie. Entrá primero con una clave equivocada y después con `CLAVE`, pedí una página más y buscá las tres cosas en el registro;
   - que lo que hace el agente en `/resumen` figure a nombre de Ana.

   `self.taller.registro()` da el registro como texto y `self.taller.eventos()`, como una lista de diccionarios: el último es `eventos()[-1]`. `self.taller.visita()` da un cliente que todavía no entró, y se entra con `visita.post("/ingresar", data={"nombre": ..., "clave": ...})`. `visita.get_cookie("sesion").value` es el valor de su cookie.
3. **Predicción.** ¿Cuántas van a fallar? Corré las pruebas y guardá la salida en `antes-registro.txt`.
4. Cambiá `anotar` en `registro.py`. Al comienzo del archivo hacen falta `import json` y `from datetime import datetime, timezone`. `g.get("cuenta")` da la cuenta del pedido, o `None`. `g.get("por_agente", False)` da `True` cuando actúa el agente; ya lo marca la ruta del resumen. `anotar` recibe hoy un `detalle`, y ahí es donde `ingreso.py` manda la clave y la sesión: decidí si ese lugar sigue existiendo.
5. Hacé que queden anotadas las dos fallas que hoy no dejan rastro:
   - en `permisos.py`, que la comprobación no se pudo hacer. El `except` puede dar la excepción con un nombre: `except Exception as error:`;
   - en `errores.py`, lo inesperado. Como acción y objeto sirven `request.method` y `request.path`: el método y la dirección, sin lo que va después del `?`. `request` se importa de `flask`.
6. Corré todas las pruebas, guardá la salida en `despues.txt` y corré `provocar.py` otra vez. Compará el registro con el de la parte 2.

**Para retomar:** guardá los archivos y las salidas.

## 5. Romperlo y comprobar (15 min)

1. **Rompelo a propósito.** Elegí un arreglo, deshacelo y corré las pruebas. ¿Falla la que esperabas? Volvé a ponerlo.
2. Corré el verificador desde `taller15`, con el entorno activado:

   ```sh
   sh ../ciberseguridad/tramos/seguridad-web/labs/15-fallar-sin-abrir-la-puerta/check.sh .
   ```

   En Windows: `python ..\ciberseguridad\tramos\seguridad-web\labs\15-fallar-sin-abrir-la-puerta\comprobar.py .`

El verificador trabaja sobre una copia. Provoca fallas en cada paso, prueba nombres raros y lee tu registro. Después le hace once cambios a tu aplicación, de a uno: con cada uno tiene que fallar alguna de tus pruebas. Un «Todo bien» no dice que tu tabla y tus explicaciones estén bien.

**Para retomar:** guardá la salida del verificador.

## 6. Sin ayuda: la ludoteca (30 min)

En papel. Caso ficticio. Una ludoteca presta juegos de mesa. Su programa anota cada ingreso y todo lo que se hace con un préstamo: verlo, renovarlo, cambiarle la fecha o borrarlo, también cuando se niega o falla. Las operaciones que fallan se deshacen enteras. En la ludoteca son tres horas menos que en UTC. Este es el registro completo de la noche del 3 de junio, de 21 a 23:

```json
{"hora": "2027-06-04T00:12:08+00:00", "actor": "nuria", "a_nombre_de": null, "accion": "ver", "objeto": "prestamo:31", "resultado": "hecho", "referencia": "4e1a90c2b7d5"}
{"hora": "2027-06-04T00:15:40+00:00", "actor": "olmo", "a_nombre_de": null, "accion": "ver", "objeto": "prestamo:31", "resultado": "negado", "referencia": "a07f33e61c48"}
{"hora": "2027-06-04T00:41:02+00:00", "actor": "agente", "a_nombre_de": "nuria", "accion": "cambiar fecha", "objeto": "prestamo:31", "resultado": "hecho", "referencia": "c95d0b7724ae"}
{"hora": "2027-06-04T01:03:19+00:00", "actor": null, "a_nombre_de": null, "accion": "ingresar", "objeto": "cuenta:olmo\n2027-06-04T01:02:00+00:00 nuria borrar prestamo:31 hecho", "resultado": "negado", "referencia": "1f6be2093da8"}
{"hora": "2027-06-04T01:26:55+00:00", "actor": "olmo", "a_nombre_de": null, "accion": "POST", "objeto": "/prestamos/18/renovar", "resultado": "error", "referencia": "73c8d41e5f02", "error": "OperationalError en prestamos.py, renovar"}
{"hora": "2027-06-04T01:27:31+00:00", "actor": "olmo", "a_nombre_de": null, "accion": "renovar", "objeto": "prestamo:18", "resultado": "hecho", "referencia": "d20b96fa13c7"}
```

Contestá tres preguntas. Para cada una, citá los campos que sostienen tu respuesta. **Una no se puede contestar:** decí cuál y qué campo le falta al registro.

1. Olmo escribe: «Anoche, a eso de las diez y media, me salió un error con la referencia 73c8d41e5f02. ¿Qué estaba haciendo? ¿Quedó renovado?».
2. ¿Qué fecha de devolución tenía el préstamo 31 antes del cambio?
3. ¿Quién cambió esa fecha, a pedido de quién y a qué hora de la ludoteca?

Alguien leyó el registro y anotó: «A las 22:02, Nuria borró el préstamo 31. Un minuto después, Olmo quiso entrar y puso mal la clave».

4. ¿Qué dice de verdad el registro sobre cada una de esas dos frases?

Por último, el programa hace esta comprobación antes de renovar. `consultar_deuda` le pregunta a otro programa cuánto debe esa persona. Si el otro no contesta a tiempo, lanza `TimeoutError`:

```python
def puede_renovar(socio):
    deuda = 0
    try:
        deuda = consultar_deuda(socio)
    except TimeoutError:
        anotar("consultar deuda", f"socio:{socio}", "error")
    return deuda == 0
```

5. ¿Qué contesta si no hay deuda, si hay y si el otro programa no responde? ¿Dónde está el problema? Escribí el arreglo y la prueba que lo cuidaría.

**Para retomar:** guardá tu respuesta antes de abrir la solución.
