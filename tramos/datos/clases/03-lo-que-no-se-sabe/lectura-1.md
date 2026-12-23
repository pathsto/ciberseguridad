# Una fila que no sale en ninguna respuesta

## Siete días y dos consultas

Caso ficticio. Un mariposario anota cada día la temperatura de la sala donde cría sus orugas. Si hace menos de 20 grados, hay que prender la estufa. Los datos están en una **tabla**, `mediciones`, dentro de una base de datos. Cada fila es un día y cada columna, un dato de ese día.

A una tabla se le pregunta con una **consulta** (*query*). `SELECT` dice qué columnas mostrar, `FROM`, de qué tabla, y `WHERE`, qué condición tiene que cumplir una fila para salir. Primero, los días fríos:

```text
sqlite> SELECT dia, grados FROM mediciones WHERE grados < 20;
dia      grados
-------  ------
martes   17
viernes  19
```

Y después, los demás:

```text
sqlite> SELECT dia, grados FROM mediciones WHERE grados >= 20;
dia      grados
-------  ------
lunes    24
jueves   22
domingo  25
```

Parece completo: un día tiene menos de 20 grados, o tiene 20 o más. Pero salieron dos filas y tres filas. La semana tiene siete días.

## La tabla entera

Sin `WHERE` salen todas las filas:

```text
sqlite> SELECT * FROM mediciones;
id  dia        grados  estufa
--  ---------  ------  ------
1   lunes      24      no
2   martes     17      no
3   miércoles  -null-  no
4   jueves     22      no
5   viernes    19      sí
6   sábado     -null-  sí
7   domingo    25      sí
```

El miércoles y el sábado nadie anotó la temperatura. La base lo guarda con una marca especial, **NULL**, que quiere decir «acá no hay un valor». No es un número ni un texto.

El `-null-` de la pantalla lo elegimos nosotros, con una orden de la consola que vas a usar en la práctica. Sin ella, la consola de SQLite deja el lugar en blanco y es fácil no verlo.

## Por qué no salen

`WHERE` evalúa la condición en cada fila y deja pasar **solo las que dan verdadero**. Podés ver el resultado de la condición si la ponés como una columna más. En SQLite, 1 es verdadero y 0 es falso. `AS` le pone nombre a la columna:

```text
sqlite> SELECT dia, grados < 20 AS menos_de_20 FROM mediciones;
dia        menos_de_20
---------  -----------
lunes      0
martes     1
miércoles  -null-
jueves     0
viernes    1
sábado     -null-
domingo    0
```

¿El miércoles hizo menos de 20 grados? No se sabe. La base no contesta sí ni no: contesta NULL, que acá se lee **desconocido** (*unknown*). A «¿20 o más?» contesta lo mismo. Como ninguna de las dos condiciones da verdadero, el miércoles no sale en ninguna de las dos consultas. No hubo ningún error ni ningún aviso.

## Cómo se pide lo que falta

Lo primero que uno prueba es esto:

```text
sqlite> SELECT dia, grados FROM mediciones WHERE grados = NULL;
sqlite>
```

No sale nada. Comparar un valor con algo desconocido da desconocido, también si los dos son NULL: no se sabe si dos datos que no conocés son iguales. Y con `<> NULL`, que pregunta si son distintos, pasa lo mismo.

Para preguntar si falta el dato hay una condición aparte, `IS NULL`, que siempre da verdadero o falso:

```text
sqlite> SELECT dia, grados FROM mediciones WHERE grados IS NULL;
dia        grados
---------  ------
miércoles  -null-
sábado     -null-
```

Su opuesta es `IS NOT NULL`.

## La cuenta de control

Ahora sí: 2 fríos, 3 que no y 2 que no se sabe. **2 + 3 + 2 = 7**, el total de la tabla.

Esa suma es barata y encuentra algo que mirar las filas no muestra: las que faltan no están a la vista. Hacela cada vez que separes una tabla en grupos.

## Lo que NULL no es

- **No es cero.** Si el miércoles dijera 0, alguien habría medido un frío terrible.
- **No es un texto vacío.** Un texto vacío, que se escribe `''`, es un valor: alguien guardó un texto sin letras. En la consola, sin la orden que muestra `-null-`, los dos se ven en blanco.
- **No dice por qué falta.** Se rompió el termómetro, nadie fue, o se midió y no se anotó. La tabla no lo sabe.

> **Fuente:** adaptado de [Missing Data](https://swcarpentry.github.io/sql-novice-survey/05-null.html), en *Databases and SQL*, de The Carpentries, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Se tomó la idea de las dos consultas que dejan afuera una fila, `IS NULL` y la diferencia con cero y con el texto vacío. Cambios: traducción, caso y tablas propias y la cuenta de control. Que 1 es verdadero y 0 es falso, de [SQL Language Expressions](https://www.sqlite.org/lang_expr.html), del proyecto SQLite, de dominio público.
