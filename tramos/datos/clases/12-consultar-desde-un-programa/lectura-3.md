# Lo que el programa no delega

## Un nombre no es un valor

Quien atiende quiere elegir cómo se ordena la lista: por nombre o por apellido. Parece un caso para otro `?`:

```python
con.execute("SELECT apellido FROM socios ORDER BY ?", ("apellido",))
```

Corre sin error y la lista sale sin ordenar. El parámetro llegó como lo que es, un valor: el texto `apellido`. La consulta pide ordenar todas las filas por un texto fijo, el mismo para todas, y eso no pone a ninguna antes que otra. En el lugar de una tabla es más visible: `SELECT * FROM ?` da un error de sintaxis.

La razón es la misma que protege a `D'Angelo`. SQLite interpreta la consulta **antes** de recibir los valores, y para hacerlo tiene que saber qué tablas y columnas usa. Un parámetro solo puede ocupar el lugar de un valor. Si pudiera ser un nombre, el dato volvería a decidir qué hace la consulta.

Entonces el nombre lo pone el programa, eligiendo entre consultas que ya escribió. Este ejemplo ordena los equipos:

```python
CONSULTAS_EQUIPOS = {
    "nombre": "SELECT nombre, disponibles FROM equipos ORDER BY nombre",
    "disponibles": "SELECT nombre, disponibles FROM equipos ORDER BY disponibles, nombre",
}

def equipos_ordenados(con, columna):
    if columna not in CONSULTAS_EQUIPOS:
        raise ValueError("columna no permitida")
    return con.execute(CONSULTAS_EQUIPOS[columna]).fetchall()
```

Lo que escribió la persona se usa para **buscar** en el diccionario. Nunca llega a la base.

## Una función para un agente

La agrupación quiere que un agente conteste «¿qué hay para prestar?». Un agente es un programa que usa un modelo de IA y puede llamar a las funciones que le des. Puede equivocarse, o seguir un texto que no debía. Conviene que la función haga una sola cosa y que ni ella pueda escribir.

SQLite permite abrir un archivo en **modo de solo lectura**. En lugar de la ruta se le pasa una dirección, una URI, con `mode=ro` (*read-only*):

```python
from pathlib import Path

def abrir_solo_lectura(ruta):
    direccion = Path(ruta).resolve().as_uri() + "?mode=ro"
    return sqlite3.connect(direccion, uri=True)
```

- `from pathlib import Path` trae una sola cosa del módulo `pathlib`: `Path`, que maneja rutas. `resolve()` da la ruta completa y `as_uri()` la escribe como dirección, por ejemplo `file:///home/ana/datos12/agrupacion.db`. También resuelve los espacios y signos como `#`.
- `uri=True` avisa que eso es una dirección. Si falta, según cómo esté compilado SQLite, puede tomarla como el nombre de un archivo nuevo.
- Si el archivo no existe, da un error en lugar de crear una base vacía.

## Cómo se comprueba que no puede escribir

Intentando escribir. Pero un intento que falla no alcanza: pudo fallar por otra cosa, como un socio que no existe o una tabla mal escrita. Hacen falta dos cosas:

1. **Un control:** la misma instrucción, con los mismos valores, funciona en una conexión común.
2. **El motivo:** en la conexión de solo lectura, el error dice `attempt to write a readonly database`.

## Hasta dónde llega

`mode=ro` limita **esa conexión**. No limita al agente ni al archivo:

- **Lee todo.** La misma conexión puede leer los correos de los socios. Lo que protege los correos es que la función tenga su consulta fija y no los devuelva.
- **Depende de que la consulta sea fija.** Si la función ejecutara cualquier SQL que le manden, el modo no alcanzaría: se podría leer cualquier tabla. Y si la conexión queda abierta, también escribir: la instrucción `ATTACH` agrega otra base a la conexión, y el modo de solo lectura no se le aplica. Por eso la función recibe un valor y nunca una consulta.
- **Lo elige el programa.** Si el agente puede correr sus propios programas con un usuario que tiene permiso de escritura sobre el archivo, puede abrirlo de otra manera.

SQLite no tiene usuarios ni permisos propios: valen los del archivo. Las bases con servidor, como PostgreSQL, sí tienen, y ahí el límite lo pone la base.

## Decidí vos

El agente ahora tiene que avisar si un socio, del que le dan el número, tiene préstamos. Antes del chequeo, pensá qué recibiría la función, qué devolvería y qué no hace falta que devuelva.

## Para llevarte

- La consulta es fija y los valores viajan aparte. Así, ningún dato se lee como SQL.
- Un parámetro reemplaza un valor, nunca un nombre de tabla o de columna. Los nombres salen de una lista del programa.
- `with con` guarda todo o nada si la excepción sale del bloque. El `try` va afuera.
- Un intento que falla prueba un límite solo si falló por ese límite.

> **Fuente:** que un parámetro ocupa el lugar de un valor, del §4 de [SQL Language Expressions](https://www.sqlite.org/lang_expr.html); `mode=ro`, que no pasa a las bases sumadas con `ATTACH`, y que las direcciones vienen desactivadas si no se piden, de [Uniform Resource Identifiers](https://www.sqlite.org/uri.html); que en SQLite valen los permisos del archivo, de «GRANT and REVOKE» en [SQL Features That SQLite Does Not Implement](https://www.sqlite.org/omitted.html). Las tres son de dominio público. `uri=True` y el error de solo lectura, de «Como trabajar con URIs SQLite» en la [guía de sqlite3](https://docs.python.org/es/3/library/sqlite3.html), que solo se enlaza. Dar a cada acceso los permisos que necesita, de [Acceso Seguro a Bases de Datos](https://devguide.owasp.org/es/04-design/02-web-app-checklist/03-secure-database-access/), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen de un punto de la lista. El caso y los programas son propios.
