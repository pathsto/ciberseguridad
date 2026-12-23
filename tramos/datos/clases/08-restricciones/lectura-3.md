# Que exista del otro lado

## La clave foránea

Alguien carga una visita al piano `P-99`. No hay ningún `P-99`. Ninguna de las reglas anteriores lo nota: es un texto, no falta y no está repetido. Para saber si está bien hay que mirar **otra tabla**.

Eso hace una **clave foránea** (*foreign key*):

```sql
piano  TEXT NOT NULL REFERENCES piano (codigo)
```

Se lee así: lo que haya en esta columna tiene que existir en la columna `codigo` de la tabla `piano`. Va con `NOT NULL` porque, si el dato falta, la clave foránea no lo revisa.

Cuida los dos lados. No deja cargar una visita a un piano que no existe y tampoco deja borrar un piano que tiene visitas:

```text
sqlite> PRAGMA foreign_keys = ON;
sqlite> INSERT INTO visita (piano, dia, minutos) VALUES ('P-99', '2027-04-07', 60);
Runtime error: FOREIGN KEY constraint failed (19)
sqlite> DELETE FROM piano WHERE codigo = 'P-01';
Runtime error: FOREIGN KEY constraint failed (19)
```

Este mensaje no dice la columna. Si la tabla tiene dos claves foráneas, hay que revisar las dos.

## Está escrita, pero no siempre se cumple

La primera línea de ese ejemplo importa. Una **conexión** es una sesión abierta con la base: cada vez que abrís la consola, o que un programa abre el archivo, empieza una nueva. SQLite viene con las claves foráneas **desactivadas**, y `PRAGMA foreign_keys = ON` las activa solo en la conexión que lo escribe. No queda guardado en el archivo.

Esto es el mismo archivo, un rato después, en una consola nueva:

```text
sqlite> INSERT INTO visita (piano, dia, minutos) VALUES ('P-99', '2027-04-07', 60);
sqlite> SELECT * FROM visita;
1|P-01|2027-04-06|90
2|P-99|2027-04-07|60
sqlite> PRAGMA foreign_keys = ON;
sqlite> PRAGMA foreign_key_check;
visita|2|piano|0
```

Entró. La tabla dice `REFERENCES`, y quien lea su definición va a creer que está protegida. Activar las claves después tampoco arregla lo que ya entró: hay que buscarlo con `PRAGMA foreign_key_check`, que muestra la tabla, el número interno de la fila, a qué tabla apunta y cuál de sus claves foráneas es, contando desde 0, no siempre en el orden en que las escribiste. Si no muestra nada, no hay filas así **en este momento**.

De ahí salen dos costumbres:

- Todo programa que escribe en la base activa las claves al abrir la conexión y pregunta con `PRAGMA foreign_keys;` si quedaron: 1 es sí, 0 es no.
- Para decir «esto está protegido», la prueba se hace por el mismo camino que usa el programa, no desde tu consola.

La documentación avisa además que este valor podría cambiar en otra versión. Por eso se pregunta y no se supone. Las otras restricciones de esta clase no hay que activarlas.

## Lo que estas restricciones no alcanzan a decir

Irma pone otra regla: «no más de tres visitas por día». ¿Un `CHECK`? Un `CHECK` mira la fila que está entrando y no puede tener adentro una consulta a las demás. ¿`UNIQUE`? Compara filas, pero solo sabe decir «esto ya está»: permite una o ninguna, no tres.

Para saber si una regla entra, preguntate qué hay que mirar para decidir:

- **Un solo dato, o varios de la misma fila:** `NOT NULL`, `CHECK`, `STRICT`.
- **Si ese valor, o esa combinación, ya está en otra fila:** `UNIQUE`, `PRIMARY KEY`.
- **Si existe en otra tabla:** `REFERENCES`.
- **Contar, sumar o comparar con otras filas de otra manera:** estas restricciones no alcanzan. Se escribe en otro lado, por ejemplo en el programa, o se cambian las columnas para que la regla se vuelva una de las anteriores.
- **Lo que pasó fuera de la base:** ninguna restricción puede saberlo.

Una regla que quedó afuera no desaparece. Se anota, con quién la va a cuidar y cómo se va a revisar.

## Para llevarte

- Una restricción vale para todo lo que escribe en la base, no solo para el formulario que la revisa bien.
- Para cada una, preguntate qué deja pasar. Casi siempre la respuesta empieza con `NULL`.
- En SQLite, una clave foránea escrita no se cumple hasta que cada conexión la activa.
- Que una fila entre muestra que cumple las reglas escritas. No muestra que sea verdadera.

> **Fuente:** adaptado de los §§1 y 2 de [SQLite Foreign Key Support](https://www.sqlite.org/foreignkeys.html), de la entrada `foreign_key_check` de [PRAGMA Statements](https://www.sqlite.org/pragma.html#pragma_foreign_key_check) y del §3.7 de [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), del proyecto SQLite, de [dominio público](https://www.sqlite.org/copyright.html). Las reglas que cuentan otras filas aparecen como «enterprise constraints» en el [capítulo 9 de Database Design](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.09%3A_Integrity_Rules_and_Constraints), de Adrienne Watt y Nelson Eng, CC BY. Cambios: traducción, síntesis y ejemplos propios. Las salidas son de SQLite 3.51.0.
