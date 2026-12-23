# Solución: el mostrador de los telescopios

Las salidas de esta página son reales. Se obtuvieron el 23 de diciembre de 2026 corriendo estos mismos programas con Python 3.13 y SQLite 3.53 en macOS. El laboratorio las vuelve a comparar en Ubuntu 24.04, con SQLite 3.45. En Windows no se probó nada.

Tus programas no tienen que ser iguales a estos. Importa qué devuelven, qué queda guardado y qué error sale.

## 1. Leer la guía

1. Con signos de pregunta, que llevan una secuencia, como una tupla o una lista; y con nombre, como `:apellido`, que llevan un diccionario.
2. Con `?`, sale `ProgrammingError`: la cantidad tiene que ser la misma.
3. Si del bloque sale una excepción sin atrapar, y si falla el propio `COMMIT`.
4. Al entrar no abre una transacción. Al salir no cierra la conexión.

`equipos` tiene `CHECK (disponibles >= 0)`. `prestamos` tiene dos claves foráneas. Todas las columnas de texto son `NOT NULL`: no admiten un valor faltante, pero sí un texto vacío. El préstamo cargado es el de Celia Luna (3), que tiene el único trípode (3).

## 2. Un apellido que rompe la búsqueda

`Luna`:

```text
consulta: SELECT id, nombre, apellido FROM socios WHERE apellido = 'Luna' ORDER BY id
filas: [(1, 'Marta', 'Luna'), (3, 'Celia', 'Luna')]
```

`D'Angelo`, sin las líneas del medio, que cambian según la versión de Python:

```text
consulta: SELECT id, nombre, apellido FROM socios WHERE apellido = 'D'Angelo' ORDER BY id
sqlite3.OperationalError: near "Angelo": syntax error
```

El texto termina en la segunda comilla: `'D'`. El texto vacío:

```text
consulta: SELECT id, nombre, apellido FROM socios WHERE apellido = '' ORDER BY id
filas: []
```

Con tu función, los que ya andaban dan lo mismo y `D'Angelo` aparece. `Quiroga` y el texto vacío dan `[]`: ninguno es un error.

El error de `("Luna")` sin coma:

```text
sqlite3.ProgrammingError: Incorrect number of bindings supplied. The current statement uses 1, and there are 4 supplied.
```

Son 4 porque `Luna` tiene cuatro letras. Con un apellido de una sola letra no habría error, y por eso conviene revisar la coma aunque una prueba haya salido bien.

**Demuestra** que esa función encuentra un apellido con apóstrofo. **No demuestra** que las demás consultas del programa estén bien hechas: hay que mirarlas una por una.

## 3. Todo o nada

`prestamos.py` completo, con las funciones de las partes 4 y 5:

```python
# prestamos.py
import sqlite3
from pathlib import Path


def abrir(ruta):
    con = sqlite3.connect(ruta)
    con.execute("PRAGMA foreign_keys = ON")
    return con


def buscar_socio(con, apellido):
    consulta = "SELECT id, nombre, apellido FROM socios WHERE apellido = ? ORDER BY id"
    return con.execute(consulta, (apellido,)).fetchall()


def registrar_prestamo(con, socio_id, equipo_id, nota):
    with con:
        cursor = con.execute(
            "INSERT INTO prestamos (socio_id, equipo_id, nota) VALUES (?, ?, ?)",
            (socio_id, equipo_id, nota))
        con.execute(
            "UPDATE equipos SET disponibles = disponibles - 1 WHERE id = ?",
            (equipo_id,))
    return cursor.lastrowid


def abrir_solo_lectura(ruta):
    direccion = Path(ruta).resolve().as_uri() + "?mode=ro"
    return sqlite3.connect(direccion, uri=True)


def equipos_disponibles(ruta, minimo):
    con = abrir_solo_lectura(ruta)
    filas = con.execute(
        "SELECT nombre, disponibles FROM equipos WHERE disponibles >= ? ORDER BY nombre",
        (minimo,)).fetchall()
    con.close()
    return filas


CONSULTAS_SOCIOS = {
    "nombre": "SELECT id, nombre, apellido FROM socios ORDER BY nombre, id",
    "apellido": "SELECT id, nombre, apellido FROM socios ORDER BY apellido, id",
}


def socios_ordenados(con, columna):
    if columna not in CONSULTAS_SOCIOS:
        raise ValueError("columna no permitida")
    return con.execute(CONSULTAS_SOCIOS[columna]).fetchall()
```

`casos.py` completo:

```python
# casos.py
import sqlite3

from prestamos import abrir, buscar_socio, registrar_prestamo

con = abrir("agrupacion.db")

# repr muestra el texto entre comillas: así se ve también el texto vacío.
for apellido in ["Luna", "D'Angelo", "", "Quiroga"]:
    print(repr(apellido), "->", buscar_socio(con, apellido))


def probar(titulo, socio_id, equipo_id, nota):
    try:
        numero = registrar_prestamo(con, socio_id, equipo_id, nota)
        print(titulo, "-> préstamo", numero)
    except sqlite3.IntegrityError as error:
        print(titulo, "-> rechazado:", error)


probar("A", 2, 2, "")
probar("B", 99, 1, "de noche")
probar("C", 1, 2, "de noche")
probar("D", 1, 1, "para el eclipse")
con.close()
```

El `try` está en quien llama por dos razones. La excepción tiene que salir del `with` para que se deshaga la transacción. Y quien llama sabe qué mostrarle a la persona.

| Caso | Resultado | Qué lo frena | Qué se alcanzó a hacer |
| --- | --- | --- | --- |
| A | Se registra. La nota vacía es un texto válido | — | Las dos escrituras |
| B | Rechazado | La clave foránea del socio | Ninguna: falla el `INSERT` |
| C | Rechazado: A se llevó los únicos binoculares | El `CHECK` de `disponibles` | El `INSERT`, que después se deshace |
| D | Se registra | — | Las dos escrituras |

```text
'Luna' -> [(1, 'Marta', 'Luna'), (3, 'Celia', 'Luna')]
"D'Angelo" -> [(2, 'Bruno', "D'Angelo")]
'' -> []
'Quiroga' -> []
A -> préstamo 2
B -> rechazado: FOREIGN KEY constraint failed
C -> rechazado: CHECK constraint failed: disponibles >= 0
D -> préstamo 3
```

```text
equipos:
   (1, 'telescopio', 1)
   (2, 'binoculares', 0)
   (3, 'trípode', 0)
préstamos:
   (1, 3, 3, 'pata floja')
   (2, 2, 2, '')
   (3, 1, 1, 'para el eclipse')
```

La cuenta de control da: telescopio 1 + 1 = 2, binoculares 0 + 1 = 1, trípode 0 + 1 = 1. Son los totales del principio.

**El que prueba que algo se deshizo es C.** Su `INSERT` se hizo y no quedó. En B la primera escritura ya falló, así que no había nada para deshacer: daría lo mismo sin `with`. Si escribiste el `UPDATE` antes que el `INSERT`, es al revés: B prueba que se deshizo el descuento, y C falla en la primera escritura. También está bien.

`a_medias.py` escribe:

```text
rechazado: CHECK constraint failed: disponibles >= 0
```

Parece igual de correcto que el caso C. Pero `estado.py` muestra:

```text
equipos:
   (1, 'telescopio', 2)
   (2, 'binoculares', 1)
   (3, 'trípode', 0)
préstamos:
   (1, 3, 3, 'pata floja')
   (2, 1, 3, 'de noche')
```

Hay dos préstamos del único trípode: 0 + 2 = 2, y el total era 1. El `except` atrapó la excepción adentro del bloque, `with con` no la vio y guardó. Se corrige sacando el `try` afuera: primero `try:`, adentro `with con:`, y el `except` a la altura del `try`.

**Demuestra** que estos cuatro casos quedan enteros o no quedan. **No demuestra** qué pasa si dos programas prestan el mismo equipo a la vez: acá hubo uno solo.

## 4. Solo consulta, y un nombre que no es un valor

`lectura.py`:

```python
# lectura.py
import sqlite3

from prestamos import abrir, abrir_solo_lectura, equipos_disponibles

print("para el agente:", equipos_disponibles("agrupacion.db", 1))

alta = "INSERT INTO prestamos (socio_id, equipo_id, nota) VALUES (?, ?, ?)"
valores = (4, 1, "prueba")

con = abrir("agrupacion.db")
con.execute(alta, valores)
print("conexión común: el alta funciona")
con.rollback()
con.close()

con = abrir_solo_lectura("agrupacion.db")
try:
    con.execute(alta, valores)
    print("solo lectura: el alta funciona")
except sqlite3.OperationalError as error:
    print("solo lectura:", error)
print("solo lectura, correos:", con.execute("SELECT correo FROM socios WHERE id = ?", (4,)).fetchall())
con.close()
```

```text
para el agente: [('binoculares', 1), ('telescopio', 2)]
conexión común: el alta funciona
solo lectura: attempt to write a readonly database
solo lectura, correos: [('omar@example.org',)]
```

`estado.py` muestra la base como al principio: el control se deshizo y el otro intento no escribió.

Con el socio 99, el control habría fallado por la clave foránea. Quedaría sin mostrar que esa instrucción **puede** funcionar, y el rechazo de la otra conexión diría menos.

El último punto muestra que «solo lectura» no quiere decir «solo lo necesario». Quien tenga esa conexión puede leer los correos. Quien tenga solo la función recibe nombres y cantidades.

`columna.py`:

```text
fija:     [('Acosta',), ("D'Angelo",), ('Luna',), ('Luna',)]
con ?:    [('Luna',), ("D'Angelo",), ('Luna',), ('Acosta',)]
SELECT ?: [('apellido',), ('apellido',), ('apellido',), ('apellido',)]
```

La segunda línea salió en el orden en que estaban guardadas, pero nada lo promete: si te dio otro orden, también es válido. La tercera deja ver qué recibió la base: el texto `apellido`, una vez por fila.

Una explicación posible: «La base interpreta la consulta antes de recibir los valores, y para eso ya tiene que saber qué columnas usa. Lo que llega por el `?` es un valor, aunque sea igual al nombre de una columna. No da error porque ordenar por un valor fijo está permitido: no sirve para nada, pero es válido».

## 5. Sin ayuda: que elijan el orden

La función está al final de `prestamos.py`. Por `nombre` salen Bruno, Celia, Marta y Omar. Por `apellido`, Acosta, D'Angelo, Luna (Marta, 1) y Luna (Celia, 3).

También sirve un `if` por cada columna, o armar la consulta con el nombre **después** de comprobar que está en una lista fija. Lo que no sirve es revisar que el texto «no tenga nada raro»: `correo` no tiene nada raro y la función no tiene que aceptarlo.

## 6. Sin ayuda: las duchas del camping

| Llamada | `descontar` | `anotar` | Queda guardado |
| --- | --- | --- | --- |
| `(1, 1)` | Iris pasa de 3 a 2 | Anota el uso | Todo |
| `(1, 9)` | Iris pasa de 2 a 1 | Falla: no existe la ducha 9 | **La mitad:** Iris perdió una ficha y no hay uso |
| `(2, 1)` | Falla el `CHECK`: Teo tiene 0 | No se llama | Nada |
| `(7, 1)` | Cambia cero filas, sin error | Falla: no existe el visitante 7 | Nada |

Corrimos el programa con esos datos. Al final, Iris tiene 1 ficha, Teo 0, y `usos` tiene una sola fila:

```text
1 1 -> anotado
1 9 -> rechazado: FOREIGN KEY constraint failed
2 1 -> rechazado: CHECK constraint failed: fichas >= 0
7 1 -> rechazado: FOREIGN KEY constraint failed
[('Iris', 1), ('Teo', 0)]
[(1, 1)]
```

**El dictamen.** Es cierto que todas las consultas usan `?` y que cada escritura está en un `with con`. No se sigue que no haya nada que corregir. Son **dos** transacciones: cuando `anotar` falla, `descontar` ya guardó. Los `?` resuelven otro problema.

**La corrección.** Las dos escrituras van en un solo bloque:

```python
def usar_ducha(visitante_id, ducha_id):
    with con:
        con.execute("UPDATE visitantes SET fichas = fichas - 1 WHERE id = ?", (visitante_id,))
        con.execute("INSERT INTO usos (visitante_id, ducha_id) VALUES (?, ?)", (visitante_id, ducha_id))
```

No alcanza con agregar un `with con` alrededor de las dos llamadas y dejar los de adentro: el primero que termina ya hace `COMMIT`. Cambiar el orden, primero `anotar` y después `descontar`, tampoco: arregla la ducha 9 y rompe a Teo, que tendría un uso anotado sin ficha.

**La prueba mínima** es `usar_ducha(1, 9)`, mirando las fichas de Iris antes y después. En la versión original bajan; en la corregida, no. Las otras tres llamadas dejan lo mismo en las dos versiones, así que no las distinguen.

**Qué no se puede saber:** si hay otras partes del programa que escriben en estas tablas, si alguna abre la conexión sin activar las claves foráneas y cuántas veces pasó esto con datos anteriores.
