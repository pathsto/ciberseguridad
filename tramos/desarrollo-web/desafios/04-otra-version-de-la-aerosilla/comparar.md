Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

## 1. Los paquetes

**a. pip frena y no instala nada.** Un solo `--hash` en la lista obliga a todos. Falta:

- `aerofila`: nada.
- `tablerito`: su hash. La versión ya está fijada.
- `fechacorta`: el renglón entero, `fechacorta==0.9.2` con su hash. Nadie la pidió, pero `aerofila` la necesita.

**b. Las dos partes son falsas.** `Requirement already satisfied` quiere decir que esa versión ya estaba, y pip no comprobó ningún hash. Para que cuente, se instala en un entorno vacío. Y aunque coincida, el hash dice que el archivo es el mismo, no que el paquete sea bueno.

**c. Las notas:**

| Nota | ¿Se usa? | Qué se vería distinto | ¿Una prueba lo mira? |
| --- | --- | --- | --- |
| 1 | Sí, en cada parada | Se guarda `05/04/2027`. Quedan dos formas mezcladas en la tabla, y `ORDER BY fecha` compara textos: la lista sale desordenada | **No.** La de paradas usa la tabla vacía |
| 2 | Se usa `exportar`, sin `separador` | Nada: sigue la coma | Sí, la que compara el archivo |
| 3 | No, por lo que dice el caso | Nada | No hace falta |

**d. La prueba:** manda una parada con la fecha `5/4/2027` y espera encontrar `2027-04-05` en la fila guardada. Con 2.0.4 pasa y con 2.1.0 falla. También vale una que cargue dos paradas y mire el orden, si con la versión nueva falla de verdad: por ejemplo, 9/3/2027 y 5/4/2027. Con la forma nueva, `09/03/2027` queda antes que `05/04/2027`, y no va.

La decisión es tuya. Valen dos:

- **Actualizar y adaptar:** después de `leer_fecha`, volver a la forma de siempre antes de guardar. En el commit entran las versiones, los hashes, ese cambio y la prueba.
- **Quedarse en 2.0.4** y anotar por qué. En ese caso la lista completa y la prueba igual se guardan.

No vale cambiar la prueba para que espere `05/04/2027`: las filas viejas siguen de la otra forma.

**Queda la que estaba instalada.** Git cambia `requirements.txt`, no el entorno. Si habías instalado la 2.1.0 en ese entorno, sigue ahí hasta que lo vuelvas a armar desde la lista. Si la probaste en otro entorno, el de siempre nunca cambió.

**El objetivo 1 queda en «logrado»** con los dos renglones que faltan, las dos partes de la frase, las tres notas, una prueba que falle con la versión nueva, una decisión de las dos y el entorno que no cambia con Git.

## 2. La puesta en marcha

**a.**

```python
import sys
from pathlib import Path


def leer(entorno):
    ruta = entorno.get("SILLAS_DATABASE", "")
    if not Path(ruta).is_absolute():
        sys.exit("SILLAS_DATABASE tiene que ser la ruta completa de la base.")
    puerto = entorno.get("SILLAS_PUERTO", "8050")
    if not puerto.isdecimal() or not 1 <= int(puerto) <= 65535:
        sys.exit("SILLAS_PUERTO tiene que ser un entero de 1 a 65535.")
    avisos = entorno.get("SILLAS_AVISOS", "false")
    if avisos not in ("true", "false"):
        sys.exit("SILLAS_AVISOS tiene que ser true o false.")
    return {"DATABASE": ruta, "PUERTO": int(puerto), "AVISOS": avisos == "true"}
```

**b.**

| | Contesta |
| --- | --- |
| 1 | No arranca: `SILLAS_DATABASE` |
| 2 | No arranca: `SILLAS_DATABASE`. Es una ruta relativa |
| 3 | Arranca en 8050, avisos apagados |
| 4 | No arranca: `SILLAS_PUERTO` |
| 5 | No arranca: `SILLAS_AVISOS` |
| 6 | Arranca en 8050, avisos apagados |

**Hoy, con las variables del 6, los avisos quedan prendidos:** `bool("false")` da verdadero, porque el texto no está vacío. Y usa `aerosilla.db` de la carpeta en la que esté la terminal, sin mirar `SILLAS_DATABASE`.

**c.**

```python
@app.get("/estado")
def estado():
    try:
        fila = conexion().execute("SELECT id FROM sillas LIMIT 1").fetchone()
    except sqlite3.Error:
        fila = None
    if fila is None:
        return "no disponible", 503
    return "bien"


serve(app, host="127.0.0.1", port=app.config["PUERTO"])
```

Hoy, con el archivo vacío, `/estado` contesta **«bien», con un 200**: `SELECT 1` no lee ninguna tabla. Hay que leer una que la aplicación necesite. Sin `host`, Waitress escucha en todas las direcciones de la máquina.

Vale que una tabla `sillas` sin filas dé 200, si lo decidís y lo decís: la base contesta. Vale otro mensaje, mientras no muestre la ruta ni el error.

**d. Faltan tres cosas:**

```text
1. git clone /srv/repos/aerosilla aerosilla
2. cd aerosilla
3. python -m venv .venv, y activarlo
4. python -m pip install -r requirements.txt
5. poner SILLAS_DATABASE con la ruta completa: export SILLAS_DATABASE=/srv/cerro/aerosilla.db
6. python crear_base.py
7. python servir.py
```

La base no viene en el clon: está en `.gitignore`. La variable va antes de crearla, en la misma terminal. Vale sumar las pruebas y las otras dos variables, que pueden faltar.

**El objetivo 2 queda en «logrado»** si `leer` contesta lo de la tabla, `/estado` lee una tabla y da 503 si no puede, `serve` queda en `127.0.0.1`, y el `README` tiene los tres pasos en un orden que ande.

## 3. La migración

**a. Los cortes, hoy:**

| Se corta después de | La base | La copia | Si se corre otra vez |
| --- | --- | --- | --- |
| `ALTER TABLE` | **Con** la columna, versión 2 | Ninguna | Falla: `duplicate column name` |
| `VACUUM INTO` | **Con** la columna, versión 2 | `copia.db`, **que ya tiene la columna** | Falla igual |

`with con:` no abre ninguna transacción, y Python no la abre sola antes de un `ALTER TABLE`: queda guardado apenas termina. La copia se hace tarde, así que no sirve para volver. Y como se llama siempre igual, un segundo intento chocaría también con ella.

**b.** Dirían que las 64 sillas se revisaron el 1 de abril, y nadie lo averiguó. En una aerosilla, alguien puede creerlo y no revisar una. Va `revisada_en TEXT`, sin valor: `NULL` no afirma nada. También vale `NOT NULL DEFAULT 'sin dato'`.

**c.**

```python
def migrar(ruta):
    con = sqlite3.connect(ruta, isolation_level=None)
    if con.execute("PRAGMA user_version").fetchone()[0] >= 3:
        return
    con.execute("VACUUM INTO ?", (nombre_nuevo(ruta),))
    con.execute("BEGIN")
    try:
        con.execute("ALTER TABLE sillas ADD COLUMN revisada_en TEXT")
        con.execute("PRAGMA user_version = 3")
        con.execute("COMMIT")
    except Exception:
        con.execute("ROLLBACK")
        raise
```

Si se corta después del `ALTER TABLE`, la base queda **sin la columna y en la versión 2**, con una copia hecha antes de empezar. Se puede correr otra vez, y la copia nueva lleva otro nombre.

**También vale** otra manera de deshacer, si el error igual se ve, y no atrapar el error, si la conexión se cierra sin confirmar. **No vale** dejar el `VACUUM INTO` adentro de la transacción: SQLite se niega. Tampoco subir el número antes del `BEGIN` o después del `COMMIT`.

**d. Los cruces:**

| | Qué pasa |
| --- | --- |
| Viejo con base nueva, mostrar | Anda: pide las columnas que conoce |
| Viejo con base nueva, **agregar una silla** | **Falla:** la tabla tiene 4 columnas y recibe 3 valores |
| Viejo con base nueva, cambiar el estado | Anda |
| Nuevo con base vieja, mostrar | Falla: `no such column: revisada_en` |

**e. El plan:**

1. Probar la migración y el código nuevo sobre una copia de la base.
2. Cerrar la aplicación.
3. Correr la migración, que hace la copia antes de tocar nada.
4. Comparar la copia y la base: 64 filas en las dos, y los mismos `id`, `numero` y `estado` en cada una. La versión es 3 y `revisada_en` está vacía.
5. Poner en marcha el código nuevo y mirar la página y `/estado`.

Entre el 4 y el 5 **no** se reabre con el código viejo tal como está: agregar una silla fallaría. Se podría si antes se corrige esa consulta, `INSERT INTO sillas (numero, estado) VALUES (?, ?)`. El paso 1 suma, y no hace falta para el «logrado».

**El objetivo 3 queda en «logrado»** con los dos cortes, un valor que no invente, `migrar` con la copia antes y la columna y el número en una transacción abierta a mano, los cuatro cruces y un plan que cierre, migre, compare y abra, en ese orden.

## 4. El camino de vuelta

**a. Se perderían cinco cosas:**

- las sillas 65 y 66, que se agregaron después;
- que la 12 está en el taller: la copia la da **en uso**;
- las dos fechas de revisión, la de la 12 y la de la 30.

Contando filas se ven solo las dos primeras: 64 contra 66. Lo de la 12 es lo más peligroso, y no cambia ninguna cuenta.

**b. No se vuelve a la copia:** los datos están bien, y se perdería todo lo de arriba. Lo que está mal es la página. Lo más corto es **corregir el código nuevo**. También se puede volver al viejo con la base migrada, si primero se corrige su `INSERT` o se acepta y se avisa que mientras tanto no se pueden agregar sillas. No se borra ninguna columna.

**c. Acá sí sirve la copia.** Los datos se arruinaron y nadie cargó nada después: la aplicación estaba cerrada. **No se pierde nada.** La copia se pasa a un archivo nuevo, y se reabre con el código **viejo**, porque esa base está en la versión 2. También vale corregir la migración, correrla sobre esa copia, comparar y abrir con el nuevo. La base que quedó mal se guarda aparte, para averiguar qué pasó.

**El objetivo 4 queda en «logrado»** con las cinco cosas y qué muestra la cuenta; en b, una salida que conserve los datos y no deje fallando el agregado sin decirlo; en c, la copia, el código que va con esa base, que no se pierde nada y la base mala guardada.

## Cómo seguir

- **Los cuatro en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí esa parte y volvé a compararla. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** pedile el caso concreto y seguilo vos.

> **Fuente:** el caso y las soluciones son propios. `leer`, las dos migraciones, los cortes y los cruces se corrieron con Python y SQLite; `/estado`, `serve` y los pasos con pip no se corrieron. Que un solo hash los exige para todos, de «[Hash-checking Mode](https://pip.pypa.io/en/stable/topics/secure-installs/#hash-checking-mode)», en la documentación de pip. Cuándo abre Python una transacción, de [sqlite3](https://docs.python.org/3/library/sqlite3.html#transaction-control). Las condiciones de `VACUUM INTO`, de [VACUUM](https://www.sqlite.org/lang_vacuum.html). En qué direcciones escucha Waitress, de [sus argumentos](https://docs.pylonsproject.org/projects/waitress/en/stable/arguments.html). En inglés y solo como enlace.
