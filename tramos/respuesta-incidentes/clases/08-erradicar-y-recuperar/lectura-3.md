# Qué copia, y cuándo se abre (8 min)

El equipo va a quedar bien. Faltan los datos. Hay copias de cada día, y la tentación es usar la última: es la que menos trabajo pierde. También es la que más chances tiene de traer el daño.

## Tres preguntas a cada copia

**1. ¿Abre?** Una copia que no abre no sirve para restaurar. Tampoco dice qué tenía: no se sabe si sus datos estaban bien.

**2. ¿Está entera?** SQLite, una base de datos que vive en un solo archivo, trae un control:

```python
import sqlite3
base = sqlite3.connect("file:copia.db?mode=ro", uri=True)
print(base.execute("PRAGMA integrity_check").fetchone()[0])
```

`mode=ro` la abre solo para leer. La respuesta de esta copia de prueba es `ok`. Adentro, un cartel que vale 4.000 figura a 40.

**3. ¿Los datos son los que tienen que ser?** `integrity_check` mira la forma: páginas, índices, filas mal armadas. **No sabe cuánto vale un cartel.** Para eso hace falta algo de afuera: una lista impresa, un registro guardado en otro equipo.

## El primer dato alterado

Se empieza por la copia más vieja y se avanza. En cada una, un dato que cambió tiene que tener una operación en el registro que lo explique. El **primer dato alterado** es el primero que nadie explica. Se restaura desde la última copia **anterior** a ese dato.

Si las copias o el registro estaban al alcance de quien entró, tampoco son una referencia. Hay que decir por qué se confía en ellos.

## Lo que pasó después de la copia

Volver a esa copia pierde todo lo que vino después, también lo bueno. El registro permite **volver a cargarlo** (*replay*). Con cada operación hay cuatro posibilidades:

| | Qué se hace |
| --- | --- |
| **Ya está** en la copia | Nada: cargarla de nuevo la duplicaría |
| **Alguien la confirma,** con un pago o porque la hizo | Se carga |
| **Se sabe que es ajena** | No se carga, y se anota |
| **No se sabe** | No se carga todavía. Queda anotada como **dudosa,** con lo que falta para resolverla |

La dudosa no es un fracaso del trabajo. Esconderla sí: alguien puede reclamar esa compra mañana.

Una venta hecha con un precio alterado **existió**. Se carga con lo que se cobró. El precio correcto va en la lista de productos.

Todo se hace en una base **nueva**. Las copias se conservan como están.

## Antes de abrir

«Parece que anda» no es un criterio. Se escribe antes, con el equipo todavía cerrado:

- **Qué tiene que cumplirse,** y cómo se prueba. «La clave vieja no entra, probado desde otro equipo».
- **Qué señal obliga a volver atrás.** «Un precio que cambia sin su operación». Con quién decide y qué se hace.
- **Hasta cuándo se vigila.** Con fecha, y que incluya lo que tarda en pasar: si una tarea corre los lunes, mirar hasta el domingo no la ve.

El NIST pide lo mismo: revisar las copias antes de usarlas, comprobar lo restaurado y arreglar la causa antes de ponerlo en producción, y dar por terminada la recuperación según criterios.

## Para decidir sin ayuda

**Caso ficticio.** Un vivero tiene tres copias de su base, de las 6:00. En la del lunes, la lavanda vale 900. En la del martes, 900. En la del miércoles, 90, y `integrity_check` da `ok`. El registro, guardado afuera, no tiene ningún cambio de precio. Entraron el martes a las 23:00. El martes a las 10:00 hubo una venta con su pago; el miércoles a las 2:00, otra que nadie reconoce ni descarta. Escribí en tu hoja desde qué copia restaurás, qué cargás y qué anotás. La respuesta está al final de la solución de la práctica.

## Para llevarte

- Lo que quedó sale de comparar. La entrada, muchas veces, no: ya estaba antes.
- Si tuvo permisos de `root`, se reinstala, y se cuida qué se pone encima.
- `ok` dice que la copia está bien formada, no que sus datos sean ciertos.
- Lo que no se miró y lo que quedó en duda se escriben. No se redondean a «limpio».

> **Fuente:** revisar las copias antes de usarlas, comprobar lo restaurado y arreglar la causa antes de producción, y terminar según criterios, de RC.RP-03, RC.RP-05 y RC.RP-06 en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), del NIST, dominio público en Estados Unidos. Qué mira el control de SQLite, de [PRAGMA integrity_check](https://www.sqlite.org/pragma.html#pragma_integrity_check), dominio público. Cambios: paráfrasis en español. La tabla de operaciones, los criterios de ejemplo y el vivero son propios.
