# Copiar una base que está en uso

## Seis radios que cambian de lugar

Caso ficticio. Un club de radioaficionados guarda sus equipos en una base de datos. Una base tiene **tablas**, y una tabla es una lista con columnas fijas donde cada fila dice un hecho. Esta es `equipos`:

| id | equipo | lugar |
| --- | --- | --- |
| 1 | Transmisor | taller |
| 2 | Receptor | taller |
| 3 | Fuente | taller |
| 4 | Antena | taller |
| 5 | Micrófono | taller |
| 6 | Acoplador | taller |

La base es de SQLite: un solo archivo, `club.db`, que un programa abre y cambia. Hoy se muda todo al depósito y el programa cambia las seis filas dentro de una **transacción**: un grupo de cambios que se guardan todos o ninguno. Empieza con `BEGIN` y termina con `COMMIT`, que los confirma, o con `ROLLBACK`, que los deshace.

Para quien pregunta a la base hay dos estados posibles: seis equipos en el taller o seis en el depósito. Nunca tres y tres.

## Lo que ve quien copia el archivo

En medio de la mudanza, un programa de copias corre esto:

```sh
cp club.db copia.db
```

`cp` no sabe qué es una transacción. Lee el archivo de punta a punta tal como está en ese momento, y SQLite puede haber escrito ahí una parte de los cambios antes del `COMMIT`. Al abrir `copia.db` puede aparecer esto:

| id | equipo | lugar |
| --- | --- | --- |
| 1 | Transmisor | depósito |
| 2 | Receptor | depósito |
| 3 | Fuente | depósito |
| 4 | Antena | taller |
| 5 | Micrófono | taller |
| 6 | Acoplador | taller |

Esa tabla **nunca existió**. Tiene una parte vieja y una nueva.

¿Y la base original? Está bien. Mientras escribe, SQLite guarda aparte cómo volver atrás, en un archivo vecino que se llama `club.db-journal`. Si se corta la luz, la próxima vez que alguien abra la base usa ese archivo y vuelve al estado anterior. La copia se hizo sin él: no tiene cómo saber que le falta algo.

## Que se abra no alcanza

A veces una copia así queda dañada y SQLite avisa: `database disk image is malformed`. Ese es el caso con suerte.

El otro es peor: se abre sin quejas. SQLite trae una revisión, `PRAGMA integrity_check`, que contesta `ok` si el archivo está bien armado. En la mezcla de arriba todas las filas están bien escritas, así que puede contestar `ok`. La revisión mira la **estructura** del archivo. No sabe que en este club los seis equipos se mudaron juntos.

## Pedírsela a la base

La salida es que la copia la haga quien conoce las transacciones:

```sql
VACUUM INTO 'copia.db';
```

Esta instrucción crea un archivo nuevo con el contenido de la base en un momento coherente: todos los cambios confirmados y ninguno a medias. Según en qué punto esté el otro programa, pasa una de dos cosas:

- **Los cambios pendientes todavía no llegaron al archivo.** La copia sale con el estado anterior completo: seis en el taller.
- **SQLite ya está escribiendo en el archivo.** Contesta `database is locked` (la base está trabada) y no copia. Hay que probar de nuevo en un rato.

El rechazo es una buena noticia. `cp` contesta siempre que sí, también cuando lo que entrega no sirve.

Tres detalles:

- Si `copia.db` ya existe y no está vacío, `VACUUM INTO` da error y no lo toca.
- Si se corta la luz mientras copia, el archivo nuevo puede quedar incompleto. No lo uses sin probarlo.
- `cp` también es seguro si el programa **se cerró bien** y nadie más abre la base mientras copia. Con el programa abierto no alcanza con que nadie esté escribiendo: puede haber cambios confirmados en otro archivo, como vas a ver abajo.

## Cuando los cambios viven en otro archivo

Muchos programas usan SQLite en modo **WAL** (*write-ahead log*). Ahí los cambios, también los ya confirmados, se escriben primero en `club.db-wal` y pasan a `club.db` más tarde. Quien copia solo `club.db` puede perder cosas que tenían su `COMMIT`. `VACUUM INTO` las incluye.

> **Fuente:** por qué una copia en medio de una transacción puede mezclar contenido, y qué formas son seguras, adaptado de los §§1.2 a 1.4 de [How To Corrupt An SQLite Database File](https://www.sqlite.org/howtocorrupt.html); qué hace `VACUUM INTO` y qué pasa si se interrumpe, del §2.1 de [VACUUM](https://www.sqlite.org/lang_vacuum.html); que el archivo `-wal` es parte de la base, de [Write-Ahead Logging](https://www.sqlite.org/wal.html). Los tres son documentación de SQLite, dominio público. Cambios: resumen, traducción y un caso propio. Lo de `integrity_check` y `database is locked` se comprobó con el laboratorio de la clase.
