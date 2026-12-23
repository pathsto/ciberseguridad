# Dos filas alcanzan para descartar una clave

## Qué es una clave

Para que la base reconozca una fila repetida hay que decirle qué distingue a una de otra. Eso es una **clave** (*key*): una columna, o varias juntas, cuyos valores no se repiten en dos filas. Si sabés la clave, sabés de qué fila se habla.

Cuando hacen falta varias columnas, la clave es **compuesta** (*composite key*) y se mira la combinación entera. En (frasco, jurado) puede repetirse el 14 y puede repetirse Inés. Lo que no puede repetirse es «14, Inés».

La que se elige para la tabla se llama **clave primaria** (*primary key*).

## Un caso resuelto

Seguimos con los cuatro puntajes del concurso ficticio. Numeramos las filas solo para nombrarlas:

| fila | frasco | jurado | puntaje |
| --- | --- | --- | --- |
| 1 | 14 | Inés | 8 |
| 2 | 14 | Omar | 8 |
| 3 | 21 | Inés | 6 |
| 4 | 21 | Omar | 9 |

Para probar una clave, buscá **dos filas distintas que tengan lo mismo en todas las columnas de la clave**. Si aparecen, la clave queda descartada, y no hace falta seguir.

- `frasco`: las filas 1 y 2 tienen 14. Descartada.
- `jurado`: las filas 1 y 3 tienen a Inés. Descartada.
- (frasco, puntaje): las filas 1 y 2 tienen «14, 8». Descartada.
- (frasco, jurado): «14, Inés», «14, Omar», «21, Inés», «21, Omar». Ninguna se repite.

En (frasco, jurado) no encontramos ese par de filas. Anotalo así, **«no la descarté con estos datos»**, y no «es la clave». La diferencia es el tema de la lectura que sigue.

## Qué hace la base

Al crear la tabla se agrega una línea. Acá, a propósito, con una clave que ya sabemos que no sirve:

```sql
CREATE TABLE puntajes (
  frasco   INTEGER NOT NULL,
  jurado   TEXT NOT NULL,
  puntaje  INTEGER NOT NULL,
  PRIMARY KEY (frasco)
) STRICT;
```

Después van los mismos cuatro `INSERT`, en las líneas 8 a 11, y al final un `SELECT` que cuenta las filas. La salida:

```text
Runtime error near line 9: UNIQUE constraint failed: puntajes.frasco (19)
Runtime error near line 11: UNIQUE constraint failed: puntajes.frasco (19)
14|Inés|8
21|Inés|6
filas que entraron|2
```

`UNIQUE constraint failed: puntajes.frasco` quiere decir que ese valor de `frasco` ya estaba. La fila de la línea 9 es la de Omar y el frasco 14; la de la línea 11, la de Omar y el 21.

Hay tres cosas para mirar:

1. **La base compara cada fila con las que ya entraron.** De cada valor de la clave entra la primera, y se rechazan las que lo repiten. Por eso quedaron 2: hay dos frascos distintos.
2. **La consola siguió después de cada aviso.** Que haya llegado al final no quiere decir que se cargó todo. Hay que contar: entraron 2 de 4.
3. **Las filas rechazadas no eran falsas.** Omar puso esos dos puntajes. Lo que está mal es la clave, y la consecuencia es una tabla donde faltan hechos verdaderos.

## Para completar: los turnos de una cancha

Caso ficticio. Un club anota quién usa cada cancha:

| fila | cancha | día | hora | persona |
| --- | --- | --- | --- | --- |
| 1 | norte | lunes | 18:00 | Fede |
| 2 | norte | lunes | 19:00 | Gala |
| 3 | sur | lunes | 18:00 | Gala |
| 4 | norte | martes | 18:00 | Fede |

Alguien propone tres claves. Completá la tabla en papel:

| Clave | Dos filas que la descartan | Cuántas entrarían |
| --- | --- | --- |
| `cancha` | 1 y 2 | 2: norte y sur |
| (cancha, hora) | … | … |
| (cancha, día, hora) | … | … |

El chequeo te pregunta por la segunda.

> **Fuente:** la idea de clave, clave compuesta y clave primaria, adaptada de [Database Design, 2.ª edición, capítulo 8, «Types of Keys»](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.08%3A_The_Entity_Relationship_Data_Model), de Adrienne Watt, con licencia CC BY (la página no dice la versión). Cambios: traducción, recorte y ejemplos propios. Qué exige `PRIMARY KEY`, del §3.5 de [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), y que la consola sigue después de un error, de la opción `.bail` en [Command Line Shell For SQLite](https://www.sqlite.org/cli.html), las dos en el dominio público. Todas en inglés. La salida es real, de SQLite 3.51.0.
