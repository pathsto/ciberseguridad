# Dos escrituras que valen juntas

## Un préstamo son dos cambios

Prestar un telescopio cambia dos tablas: se agrega una fila en `prestamos` y se resta uno en `equipos`. Si se guarda solo la primera parte, la base dice que quedan dos telescopios cuando hay uno.

Para eso existe la **transacción** (*transaction*): un grupo de cambios que se guarda entero o no se guarda. `COMMIT` guarda; `ROLLBACK` deshace. Falta decidir quién elige entre los dos cuando el programa está en el medio y algo falla.

## Qué puede fallar

La base tiene reglas propias, llamadas **restricciones** (*constraints*):

- `CHECK (disponibles >= 0)`: no puede quedar una cantidad negativa.
- `REFERENCES socios (id)`: el socio del préstamo tiene que existir. Es una **clave foránea** (*foreign key*).

SQLite no controla las claves foráneas si no se lo pedís, y hay que hacerlo **en cada conexión**. Por eso el programa abre siempre con una función propia:

```python
def abrir(ruta):
    con = sqlite3.connect(ruta)
    con.execute("PRAGMA foreign_keys = ON")
    return con
```

`PRAGMA` es la instrucción de SQLite para cambiar sus ajustes. Otro programa que abra el mismo archivo sin esa línea puede guardar un préstamo para un socio que no existe.

## Un error que se puede atrapar

Cuando una regla no se cumple, `execute` no devuelve un valor: lanza una **excepción** (*exception*). El programa deja de seguir las líneas en orden y busca quién la atienda. Si no hay nadie, se corta y muestra el error. Para atenderla:

```python
try:
    numero = registrar_prestamo(con, 99, 1, "de noche")
    print("préstamo", numero)
except sqlite3.IntegrityError as error:
    print("rechazado:", error)
```

```text
rechazado: FOREIGN KEY constraint failed
```

Python intenta lo que está en `try`. En la línea que falla, salta a `except` y no hace el resto: el primer `print` no se ejecuta. `sqlite3.IntegrityError` es la excepción de las restricciones. Solo se atrapa esa: un error de tipeo en la consulta es otra, `OperationalError`, y conviene que se vea.

## Quién guarda y quién deshace

La conexión se puede usar con `with`, que marca un bloque y hace algo al salir de él:

```python
with con:
    ...  # primera escritura
    ...  # segunda escritura
```

- Si el bloque termina bien, `with con` hace `COMMIT`.
- Si una excepción **sale** del bloque, hace `ROLLBACK`, y la excepción sigue viaje hasta quien la atrape.

El módulo abre la transacción solo, antes del primer `INSERT`, `UPDATE` o `DELETE`. Y `with con` no cierra la conexión: eso lo sigue haciendo `con.close()`.

La palabra clave es «sale». Si ponés el `try` **adentro** del `with`, el `except` atrapa la excepción antes de llegar al borde. Para `with`, el bloque terminó bien: hace `COMMIT` y guarda la mitad. El `try` va afuera, alrededor de la llamada.

## Para completar: registrar un préstamo

Faltan cinco partes. Las vas a completar en la práctica:

```python
def registrar_prestamo(con, socio_id, equipo_id, nota):
    ____:
        cursor = con.execute(
            "INSERT INTO prestamos (socio_id, equipo_id, nota) VALUES (____)",
            ____)
        con.execute(
            "UPDATE equipos SET disponibles = disponibles - 1 WHERE id = ____",
            ____)
    return cursor.lastrowid
```

`execute` devuelve un **cursor**, el objeto que lleva el resultado. `cursor.lastrowid` es el `id` de la fila que se acaba de agregar.

La función no atrapa nada. Avisa que falló dejando salir la excepción, y quien la llama decide qué mostrar.

## Lo que ninguna excepción avisa

Un `UPDATE` cuyo `WHERE` no encuentra ninguna fila **no falla**: cambia cero filas y sigue. `with con` lo da por bueno. Acá no hace falta más, porque un equipo inexistente ya frenó el `INSERT` por su clave foránea. Donde no haya una regla así, el programa tiene que mirar cuántas filas cambió, con `cursor.rowcount`, y lanzar él mismo una excepción si no es la cantidad esperada:

```python
if cursor.rowcount != 1:
    raise ValueError("no existe ese equipo")
```

`raise` lanza una excepción. `ValueError` es la que trae Python para un valor que no sirve.

**Si leés la guía de Python,** vas a ver que desde la versión 3.12 recomienda abrir con `autocommit=False`. Esta clase usa el modo por defecto. No los mezcles sin mirar: con `autocommit=False` siempre hay una transacción abierta, y ahí el `PRAGMA` de `abrir` no tiene efecto ni da error.

> **Fuente:** qué hace `with con`, cuándo se abre la transacción y qué recomienda la versión 3.12, de «Como usar la conexión con un administrador de contexto» y «Control transaccional» en la [guía de sqlite3](https://docs.python.org/es/3/library/sqlite3.html); `try`, `except` y `raise`, de [Errores y excepciones](https://docs.python.org/es/3/tutorial/errors.html), §§8.3 y 8.4. Las dos son de Python Software Foundation y solo se enlazan. Que las claves foráneas se activan por conexión y no se pueden cambiar en medio de una transacción, del §2 de [SQLite Foreign Key Support](https://www.sqlite.org/foreignkeys.html); que una restricción deshace solo su instrucción, de [ON CONFLICT](https://www.sqlite.org/lang_conflict.html). Las dos son de dominio público. El caso y los programas son propios.
