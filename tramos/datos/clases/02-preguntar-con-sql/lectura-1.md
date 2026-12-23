# Una condición para cada fila

## Seis avisos

Caso ficticio. El funicular de un cerro anota los problemas de sus equipos. Seis de esos avisos, en una tabla:

| id | equipo | tipo | gravedad | fecha | estado |
| --- | --- | --- | --- | --- | --- |
| 1 | consola | acceso | 3 | 2026-03-02 | abierto |
| 2 | boletera | red | 1 | 2026-03-02 | cerrado |
| 3 | camaras | acceso | 1 | 2026-03-05 | abierto |
| 4 | boletera | red | 2 | 2026-03-09 | abierto |
| 5 | consola | disco | 3 | 2026-03-11 | cerrado |
| 6 | camaras | acceso | 2 | 2026-03-14 | cerrado |

Cada **fila** cuenta un hecho: la 4 dice que el 9 de marzo se avisó un problema de red en la boletera, de gravedad 2, y que sigue abierto. Cada **columna** guarda el mismo dato de todas las filas. `id` es el número que distingue a una fila de las demás.

Una **base de datos** guarda tablas como esta, y un programa contesta preguntas sobre ellas. Acá ese programa es **SQLite**, que guarda la base entera en un archivo. Las preguntas se llaman **consultas** (*queries*) y se escriben en un lenguaje, **SQL**.

## La primera pregunta

Irene, que coordina el mantenimiento, quiere saber qué avisos siguen abiertos. Así se ve en la consola de SQLite:

```text
sqlite> SELECT id, equipo, fecha FROM avisos WHERE estado = 'abierto';
id  equipo    fecha
--  --------  ----------
1   consola   2026-03-02
3   camaras   2026-03-05
4   boletera  2026-03-09
```

`sqlite>` lo escribe la consola cuando espera una pregunta. Lo que sigue lo escribió Irene, y las cinco líneas de abajo son la respuesta. La consulta tiene tres partes:

1. `FROM avisos`: de qué tabla salen las filas.
2. `WHERE estado = 'abierto'`: la condición. Se evalúa **una vez por cada fila**, y pasan solo aquellas en las que da verdadero.
3. `SELECT id, equipo, fecha`: qué columnas se muestran de las filas que pasaron.

Hacelo a mano con la tabla. Fila 1: ¿`abierto` es igual a `abierto`? Sí, pasa. Fila 2: ¿`cerrado` es igual a `abierto`? No, queda afuera. Así hasta la 6: pasan la 1, la 3 y la 4.

`estado` decidió qué filas salían y no aparece en la respuesta. Se puede filtrar por una columna que no se muestra, porque la condición mira la fila completa. Sin `WHERE` salen todas las filas; con `SELECT *`, todas las columnas.

Una consulta `SELECT` no cambia la tabla. Podés probar, equivocarte y volver a preguntar.

## Cómo se escribe

- **El punto y coma** cierra la consulta. Si falta, la consola no contesta: muestra `...>` y espera. Escribí `;` y Enter.
- **Los textos van entre comillas simples**: `'abierto'`. Sin ellas, SQLite busca una columna que se llame `abierto` y avisa `no such column`. Los números van sin comillas: `gravedad = 3`.
- **Las palabras de SQL** se pueden escribir en minúsculas o mayúsculas. Los datos no: `'Abierto'` y `'abierto'` son textos distintos.
- **Las comparaciones** son `=`, `<>` (distinto), `<`, `<=`, `>` y `>=`. Para comparar se usa un solo `=`, no dos como en Python.

Las fechas de esta tabla son textos. Se pueden comparar igual, porque están escritas año, mes y día, y siempre con dos cifras para el mes y el día. En ese formato, el orden de los textos y el de las fechas coinciden: `fecha < '2026-03-05'` deja pasar los avisos anteriores al 5 de marzo. El del 5 queda afuera; para incluirlo va `<=`.

## Que no dé error no alcanza

SQLite avisa si no entiende lo que escribiste: una columna que no existe, una palabra mal puesta. No sabe qué quería averiguar Irene. Si pide los avisos de tipo `'redes'`, no hay ningún error y no sale ninguna fila, porque en la tabla dice `red`.

Por eso conviene tener una expectativa **antes** de correr la consulta: qué filas tienen que salir y por qué. En las tablas de hoy no falta ningún dato. Cuando falta uno, la condición puede no dar ni verdadero ni falso, y estas cuentas a mano necesitan una regla más.

> **Fuente:** adaptado de «Selecting Data» y «Filtering», en [Databases and SQL](https://swcarpentry.github.io/sql-novice-survey/03-filter.html), de The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, recorte, otra tabla y ejemplos propios. Que la condición se evalúa en cada fila y que SELECT no cambia la base, de §1 y §2.3 de [SELECT](https://www.sqlite.org/lang_select.html), documentación de SQLite, de dominio público.
