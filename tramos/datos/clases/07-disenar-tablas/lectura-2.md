# Tres preguntas para partir una planilla

Partir una planilla para que cada dato quede en un solo lugar se llama **normalizar** (*normalization*). Se hace en pasos. A cada paso se le dice **forma normal** (*normal form*), y cada uno contesta una pregunta. Seguimos con la radio, que es ficticia.

## Primera: ¿hay un solo valor en cada casilla?

La planilla original de la radio no era la que viste. Era así:

| programa | estudio | piso | equipo |
| --- | --- | --- | --- |
| Faro | A | 1 | Lía (conduce), Beto (opera) |
| Mareas | B | 2 | Lía (conduce), Ciro (opera) |
| Ronda | A | 1 | Beto (opera) |

En `equipo` hay una lista. Una persona la entiende, pero para saber en qué programas está Beto hay que leer adentro del texto de cada casilla.

La **primera forma normal** (1FN) pide un solo valor en cada casilla. Se logra escribiendo una fila por cada elemento de la lista. De tres filas salen cinco, y la clave pasa a ser `programa, persona`. Es la planilla del bloque anterior.

Poner `persona1`, `persona2` y `persona3` no lo arregla. Es la misma lista, acostada: hay que buscar a Beto en tres columnas y la cuarta persona no entra.

## Segunda: ¿cada columna depende de toda la clave?

Esta pregunta importa cuando la clave tiene más de una columna. En la planilla de cinco filas, la clave es `programa, persona`. Miramos las demás, de a una:

| Columna | ¿Qué hace falta para conocerla? | ¿Toda la clave? |
| --- | --- | --- |
| `funcion` | `programa` y `persona` | Sí: se queda |
| `telefono` | `persona` | No, una parte: se va |
| `estudio` | `programa` | No, una parte: se va |
| `piso` | `programa`, a través de `estudio` | No, una parte: se va |

La **segunda forma normal** (2FN) pide que ninguna columna dependa de solo una parte de la clave. La que no cumple se va a otra tabla, **junto con una copia de la parte que la determina**. Esa parte es la clave de la tabla nueva:

- `personas(persona, telefono)`, con clave `persona`;
- `programas(programa, estudio, piso)`, con clave `programa`;
- `equipo(programa, persona, funcion)`, con clave `programa, persona`.

`persona` no desaparece de `equipo`. Tiene que quedar: es lo que permite volver a encontrar el teléfono.

## Tercera: ¿alguna columna depende de otra que no es la clave?

Queda algo repetido. Esta es `programas`:

| programa | estudio | piso |
| --- | --- | --- |
| Faro | A | 1 |
| Mareas | B | 2 |
| Ronda | A | 1 |

La clave es una sola columna, así que la segunda pregunta ya está contestada. Pero que el A queda en el piso 1 sigue escrito dos veces. El camino es `programa → estudio → piso`: al piso se llega pasando por el estudio.

La **tercera forma normal** (3FN) pide que ninguna columna que no es clave dependa de otra que tampoco lo es.

**Para completar.** Usá lo mismo que en el paso anterior: la columna que no cumple se va, junto con una copia de la que la determina.

| Pregunta | Tu respuesta |
| --- | --- |
| ¿Qué columna se va de `programas`? | … |
| ¿Con cuál se va, y cuál de las dos es la clave de la tabla nueva? | … |
| ¿Qué queda en `programas`, y por qué `estudio` no se puede sacar? | … |
| ¿Dónde se anota ahora el estudio C, del piso 3, que no tiene programas? | … |

## Qué repeticiones se quedan

Después de partir, `Lía` sigue escrita más de una vez: en `personas` y en cada fila de `equipo` donde participa. Eso no es un dato repetido. Cada fila de `equipo` dice algo distinto: que está en Faro, que está en Mareas. Si borrás una, se pierde un hecho.

La prueba es esa: **¿hay algo que, si cambia, haya que corregirlo en dos lugares?** El teléfono, antes, sí. Ahora no.

> **Fuente:** las tres formas normales, adaptadas del capítulo [12](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.12%3A_Normalization) de *Database Design*, 2.ª edición, de Adrienne Watt, CC BY (la página no dice qué versión). Cambios: traducción, resumen, las definiciones como preguntas y un caso propio. Los nombres en español, de [Normalización de bases de datos](https://es.wikipedia.org/wiki/Normalizaci%C3%B3n_de_bases_de_datos), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es).
