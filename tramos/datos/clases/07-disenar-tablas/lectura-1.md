# Una planilla que se contradice

## La planilla de la radio

Caso ficticio. Una radio de barrio anota quién hace cada programa. Hay una fila por persona y por programa:

| programa | estudio | piso | persona | telefono | funcion |
| --- | --- | --- | --- | --- | --- |
| Faro | A | 1 | Lía | 555-0131 | conduce |
| Faro | A | 1 | Beto | 555-0132 | opera |
| Mareas | B | 2 | Lía | 555-0131 | conduce |
| Mareas | B | 2 | Ciro | 555-0133 | opera |
| Ronda | A | 1 | Beto | 555-0132 | opera |

Se lee bien y no tiene errores. Pero algunos datos están escritos varias veces: que el estudio A queda en el piso 1 aparece en tres filas. Eso trae tres problemas.

**1. Un cambio queda a medias.** Lía cambia de teléfono y alguien corrige la fila de Faro. Si después se pregunta por el teléfono de Lía en una base con esa planilla, SQLite contesta esto:

```text
persona  telefono
-------  --------
Lía      555-0139
Lía      555-0131
```

Las dos filas parecen igual de buenas. Nada en la planilla dice cuál vale.

**2. Un dato no se puede cargar.** La radio arma el estudio C en el piso 3. Todavía no tiene programas. No hay dónde anotarlo: cada fila habla de una persona en un programa, y acá no hay ninguno.

**3. Un dato se pierde al borrar.** Mareas termina y se borran sus dos filas. Con ellas se va lo único que decía que el estudio B queda en el piso 2 y cuál es el teléfono de Ciro. Nadie quiso borrar eso.

Los tres tienen la misma causa: una fila que habla de una cosa, quién participa en un programa, carga también datos de otras: el estudio y la persona.

## Quién determina a quién

Para saber qué sobra en cada fila hace falta una pregunta: **si conozco este valor, ¿queda fijado aquel otro?** Cuando la respuesta es sí, se dice que una columna **determina** a la otra, o que hay una **dependencia funcional** (*functional dependency*). Se escribe con una flecha: `persona → telefono`.

Es la misma idea que una función: a cada entrada le toca una sola salida. No hace falta que sea al revés. Dos personas pueden compartir un teléfono y la flecha sigue valiendo.

La respuesta no sale de mirar las filas. Sale de las **reglas** de quien usa los datos. Estas son las de la radio:

1. Cada programa se hace siempre en el mismo estudio. Un estudio puede tener varios programas.
2. Cada estudio está en un piso.
3. Cada persona tiene un nombre que en la radio no se repite y un solo teléfono.
4. En cada programa, cada persona cumple una sola función. En otro programa puede cumplir otra.

Con las reglas, las flechas quedan así:

| Flecha | ¿Vale? | Por qué |
| --- | --- | --- |
| `programa → estudio` | Sí | Regla 1 |
| `estudio → piso` | Sí | Regla 2 |
| `persona → telefono` | Sí | Regla 3 |
| `programa, persona → funcion` | Sí | Regla 4: hacen falta las dos |
| `estudio → programa` | No | En el A se hacen Faro y Ronda: las filas ya lo muestran |
| `persona → funcion` | No | La regla 4 permite que cambie |

Mirá la última. En las cinco filas, Lía siempre conduce y Beto siempre opera. Con las filas solas dirías que sí. **Las filas pueden descartar una flecha, pero no probarla**: muestran lo que pasó hasta hoy, y la regla dice qué puede pasar mañana.

La **clave** (*key*) de una tabla es la columna, o el grupo de columnas, que identifica cada fila. Acá es `programa, persona`: con las dos se sabe de qué fila se habla, y con una sola no.

> **Fuente:** qué es una dependencia funcional y los tres problemas (cambiar, agregar y borrar), adaptados de los capítulos [11](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.11%3A_Functional_Dependencies) y [12](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.12%3A_Normalization) de *Database Design*, 2.ª edición, de Adrienne Watt, CC BY (la página no dice qué versión). Cambios: traducción, resumen y un caso propio. La planilla, las reglas y la distinción entre descartar y probar son propias.
