# La consulta por un lado, el valor por el otro

## El apellido que rompe la búsqueda

Caso ficticio. Una agrupación de aficionados a la astronomía presta telescopios y binoculares a sus socios. Los datos están en una base de SQLite. Quien atiende escribe un apellido y un programa en Python arma la consulta pegando ese texto en el medio:

```python
consulta = "SELECT id, nombre, apellido FROM socios WHERE apellido = '" + apellido + "' ORDER BY id"
```

Con `Luna` anda bien. Con `D'Angelo`, la base recibe esto:

```text
SELECT id, nombre, apellido FROM socios WHERE apellido = 'D'Angelo' ORDER BY id
```

Y el programa se corta con un error:

```text
sqlite3.OperationalError: near "Angelo": syntax error
```

En SQL, un texto va entre comillas simples. La base leyó `'D'` como el texto completo y se encontró con `Angelo`, que ahí no significa nada. Bruno D'Angelo no hizo nada raro: tiene ese apellido. El problema es que **una parte del dato se leyó como parte de la consulta**.

Esta vez hubo un error a la vista. Otro texto podría dar una consulta válida y distinta de la que se quería. Ese riesgo se llama **SQL injection** (inyección SQL). La causa es la misma, y se corrige de la misma manera.

## Un marcador en lugar del valor

La consulta se escribe completa y fija, con un `?` donde va el valor. El valor se entrega aparte:

```python
consulta = "SELECT id, nombre, apellido FROM socios WHERE apellido = ? ORDER BY id"
filas = con.execute(consulta, (apellido,)).fetchall()
```

El `?` es un **marcador de posición** (*placeholder*), y el valor que lo ocupa, un **parámetro**. SQLite interpreta la consulta sin el valor: ya sabe qué tabla y qué columna va a mirar. Después recibe `D'Angelo` como un texto para comparar. El apóstrofo es una letra más de ese texto, porque nadie vuelve a leerlo como SQL.

Dos detalles:

- El `?` va **sin comillas**. `'?'` es un texto que contiene un signo de pregunta.
- No hace falta borrar ni cambiar nada en el apellido. Si lo cambiaras, buscarías a otra persona.

## El programa completo, línea por línea

```python
import sqlite3

con = sqlite3.connect("agrupacion.db")
consulta = "SELECT id, nombre, apellido FROM socios WHERE apellido = ? ORDER BY id"
filas = con.execute(consulta, ("Luna",)).fetchall()
for fila in filas:
    print(fila)
con.close()
```

```text
(1, 'Marta', 'Luna')
(3, 'Celia', 'Luna')
```

1. **`import sqlite3`** trae un **módulo**: un archivo con funciones que ya escribió alguien. Este viene con Python y sabe hablar con SQLite. Sus funciones se usan con el nombre adelante: `sqlite3.connect`.
2. **`sqlite3.connect(...)`** abre la base y devuelve una **conexión**. La guardamos en `con`. Si el archivo no existe, lo crea vacío y no avisa: un error de tipeo en el nombre se nota recién después, con `no such table: socios`.
3. **`con.execute(consulta, valores)`** le pide a esa conexión que ejecute la consulta. El punto quiere decir «de esta conexión».
4. **`("Luna",)`** es una **tupla** (*tuple*): una lista de valores que no se modifica. Lleva un valor por cada `?`, en el mismo orden. **La coma es obligatoria cuando hay un solo valor.** Sin ella, `("Luna")` es un texto entre paréntesis, y el módulo toma cada letra como un valor.
5. **`.fetchall()`** trae todas las filas en una lista. Cada fila es otra tupla, con una columna por posición: `fila[2]` es el apellido.
6. **`con.close()`** cierra la conexión.

## Cuando no hay filas

Si nadie tiene ese apellido, `fetchall()` devuelve `[]`, una lista vacía. **No es un error.** Tampoco lo es buscar `""`, un texto vacío: es un valor como cualquier otro, y ningún socio lo tiene de apellido.

El programa es el que decide qué hacer con cero filas. Si sigue de largo y pide `filas[0]`, se corta ahí, lejos de la causa. Y al avisar conviene decir lo que se sabe: «no encontré ese apellido». «No es socio» promete más, porque la comparación con `=` es exacta y `luna` no es igual a `Luna`.

> **Fuente:** marcadores, tuplas y conexión, de «Cómo usar marcadores de posición para vincular valores en consultas SQL» y de `connect()` y `execute()` en la [guía de sqlite3](https://docs.python.org/es/3/library/sqlite3.html), de Python Software Foundation; solo se enlaza. La idea de recorrer un programa corto línea por línea, de [Programming with Databases - Python](https://swcarpentry.github.io/sql-novice-survey/10-prog.html), de The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: otro caso, otro programa y explicaciones propias. Qué es un parámetro para SQLite, del §4 de [SQL Language Expressions](https://www.sqlite.org/lang_expr.html), de dominio público. El caso y las salidas son propios.
