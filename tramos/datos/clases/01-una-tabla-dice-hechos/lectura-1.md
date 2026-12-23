# Cada fila afirma un hecho

## Una planilla chica

Caso ficticio. En un concurso de mermeladas hay varios jurados. Cada uno prueba los frascos y les pone un puntaje entero, del 1 al 10. Quien organiza lo anota así:

| frasco | jurado | puntaje |
| --- | --- | --- |
| 14 | Inés | 8 |
| 14 | Omar | 8 |
| 21 | Inés | 6 |
| 21 | Omar | 9 |

Leé la primera fila en voz alta, como una oración completa: «Inés le puso 8 puntos al frasco 14». La segunda: «Omar le puso 8 puntos al frasco 14». Cambian los datos y la oración es siempre la misma:

> «___ le puso ___ puntos al frasco ___.»

Esa oración con huecos dice qué significa la planilla. Conviene escribirla antes que nada, porque sirve para tres cosas:

- **Saber qué afirma cada fila.** Una **fila** (*row*, también *record*) es un hecho: los datos que van juntos.
- **Saber qué no afirma.** La fila no dice qué día se probó el frasco ni si Inés lo probó de verdad. Dice lo que alguien anotó.
- **Encontrar lo que no corresponde.** Si al final hay una fila que dice «Total, 31», no entra en la oración. No es un puntaje: es otra clase de dato y va en otro lado.

Una **columna** (*column*, también *field*) es uno de los huecos: guarda siempre el mismo tipo de dato. Una **tabla** (*table*) son las filas que se leen con la misma oración. Ni el orden de las filas ni el de las columnas cambian lo que dice.

## Qué valores puede tener una columna

Los puntajes van del 1 al 10. Ese conjunto de valores aceptables es el **dominio** (*domain*) de la columna. El dominio de `frasco` son los números de los frascos inscriptos. El 70 es un número, pero no está en el dominio de `puntaje`.

## La misma planilla en una base de datos

Una **base de datos** guarda tablas y contesta preguntas sobre ellas. En este tramo vas a usar **SQLite**, un programa libre que corre en tu computadora. Se le habla en **SQL**, un lenguaje hecho para eso. No hace falta que hoy escribas SQL: alcanza con leerlo.

```sql
CREATE TABLE puntajes (
  frasco   INTEGER NOT NULL,
  jurado   TEXT NOT NULL,
  puntaje  INTEGER NOT NULL
) STRICT;

INSERT INTO puntajes VALUES (14, 'Inés', 8);
INSERT INTO puntajes VALUES (14, 'Omar', 8);
INSERT INTO puntajes VALUES (21, 'Inés', 6);
INSERT INTO puntajes VALUES (21, 'Omar', 9);
INSERT INTO puntajes VALUES (14, 'Inés', 8);
INSERT INTO puntajes VALUES (30, 'Inés', 'siete');
INSERT INTO puntajes VALUES (30, 'Inés', 70);

SELECT * FROM puntajes;
```

- `CREATE TABLE` crea la tabla `puntajes` con sus tres columnas. `INTEGER` es un número entero y `TEXT`, un texto. `NOT NULL` pide que no falte el dato. `STRICT` pide que se respete el tipo de cada columna.
- Cada `INSERT` intenta agregar una fila, con los valores en el orden de las columnas.
- `SELECT * FROM puntajes` muestra todo lo que quedó.

Las tres últimas filas no estaban en la planilla: las agregamos para ver qué hace la base. Esta es la salida, tal como aparece:

```text
Runtime error near line 12: cannot store TEXT value in INTEGER column puntajes.puntaje (19)
14|Inés|8
14|Omar|8
21|Inés|6
21|Omar|9
14|Inés|8
30|Inés|70
```

La primera línea es un aviso: en la línea 12, la de `'siete'`, se quiso guardar un texto en una columna de enteros. Esa fila no entró. La consola avisó **y siguió** con la próxima. Abajo están las seis que sí entraron, con los valores separados por `|`.

Mirá las dos últimas. La base aceptó otra vez la fila de Inés y el frasco 14, igual a la primera. Y aceptó un 70, porque es un entero: **el tipo es más amplio que el dominio**.

La fila repetida no agrega ningún hecho: dice lo mismo dos veces. Pero quien sume los puntajes del frasco 14 va a contar 24 en lugar de 16. En un registro de accesos pasa lo mismo: si una carga se repite, aparecen intentos que no existieron. ¿Cómo le decís a la base que esa fila ya estaba? Eso sigue en la próxima lectura.

> **Fuente:** las definiciones de fila, columna, tabla y dominio, y que el orden no importa, adaptadas de [Database Design, 2.ª edición, capítulo 7](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.07%3A_The_Relational_Data_Model), de Adrienne Watt, con licencia CC BY (la página no dice la versión). Cambios: traducción, recorte y ejemplo propio. Qué hace `STRICT`, de [STRICT Tables](https://www.sqlite.org/stricttables.html), de SQLite, en el dominio público. Las dos en inglés. La salida es real, de SQLite 3.51.0; en otras versiones el aviso cambia un poco, por ejemplo `Error: near line 12` en la 3.37 o `Error near line 12` en la 3.53.
