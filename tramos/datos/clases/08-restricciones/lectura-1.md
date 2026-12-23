# La regla la cumple la base

## Tres renglones que nadie frenó

Caso ficticio. Irma afina pianos en escuelas y clubes, y anota cada visita en una **base de datos**: un archivo donde los datos se guardan en **tablas**. Una tabla tiene columnas, que dicen qué se anota, y filas, que son los renglones. A la base se le habla en un lenguaje, SQL. Acá la atiende un programa libre, SQLite, desde su consola.

`CREATE TABLE` crea una tabla e `INSERT INTO` le agrega una fila. `SELECT * FROM` muestra lo que hay:

```text
sqlite> CREATE TABLE visita (numero, piano, minutos);
sqlite> INSERT INTO visita VALUES (1, 'P-01', 90);
sqlite> INSERT INTO visita VALUES (1, NULL, -90);
sqlite> INSERT INTO visita VALUES (2, 'P-01', 'un rato');
sqlite> SELECT * FROM visita;
1|P-01|90
1||-90
2|P-01|un rato
```

Cada renglón del final es una fila, con las columnas separadas por barras. Las versiones más nuevas de la consola dibujan un recuadro, pero el contenido es el mismo. Entre las dos barras de la segunda fila no hay nada: ahí quedó `NULL`, la marca de que falta un dato.

La base aceptó las tres. Ahora hay dos visitas con el número 1, una visita a ningún piano que duró menos noventa minutos y otra que duró «un rato». Cuando Irma quiera sumar cuánto trabajó en el mes, la cuenta va a salir mal, y nadie le avisó el día en que se podía corregir.

## La misma tabla, con reglas

Una **restricción** (*constraint*) es una regla escrita en la propia tabla. La base la revisa cada vez que alguien agrega o cambia una fila:

```sql
CREATE TABLE visita (
  numero   INTEGER PRIMARY KEY,
  piano    TEXT NOT NULL,
  minutos  INTEGER CHECK (minutos BETWEEN 30 AND 240)
) STRICT;
```

Cada columna dice ahora su **tipo**: `INTEGER` es un número entero y `TEXT`, un texto. Después del tipo van las reglas:

- `PRIMARY KEY`: el número identifica a la visita. No se repite.
- `NOT NULL`: no puede faltar.
- `CHECK (…)`: se tiene que cumplir la condición. Acá, entre 30 y 240 minutos.
- `STRICT`, al final: el tipo es obligatorio. Sin esa palabra, SQLite guarda un texto en una columna `INTEGER` sin protestar.

Los mismos intentos, y uno más, que cambia una fila que ya estaba:

```text
sqlite> INSERT INTO visita VALUES (1, 'P-01', 90);
sqlite> INSERT INTO visita VALUES (1, 'P-02', 60);
Runtime error: UNIQUE constraint failed: visita.numero (19)
sqlite> INSERT INTO visita VALUES (2, NULL, 60);
Runtime error: NOT NULL constraint failed: visita.piano (19)
sqlite> INSERT INTO visita VALUES (2, 'P-01', -90);
Runtime error: CHECK constraint failed: minutos BETWEEN 30 AND 240 (19)
sqlite> INSERT INTO visita VALUES (2, 'P-01', 'un rato');
Runtime error: cannot store TEXT value in INTEGER column visita.minutos (19)
sqlite> UPDATE visita SET minutos = -90 WHERE numero = 1;
Runtime error: CHECK constraint failed: minutos BETWEEN 30 AND 240 (19)
sqlite> SELECT * FROM visita;
1|P-01|90
```

Cuando sale bien, la consola no dice nada. Cuando una restricción frena la fila, sale el error y la tabla queda como estaba: el `SELECT` del final muestra solo la primera.

## Leer el mensaje

El mensaje dice dos cosas: qué clase de restricción fue y en qué columna. El 19 es el código de SQLite para una restricción que no se cumplió.

Mirá el primero con atención. La columna `numero` es `PRIMARY KEY`, pero el mensaje dice `UNIQUE`. SQLite usa esa palabra para cualquier valor repetido que no se puede repetir. Por eso conviene leer el nombre de la columna y buscar en la tabla qué regla tiene.

## Por qué en la base

Irma podría poner la misma revisión en el formulario de su página. Sirve, porque avisa enseguida y con mejores palabras. Pero esa revisión cuida una sola puerta. Si mañana también carga visitas un programa que corre de noche, o un agente que lee los mensajes de los clientes, cada uno tendría que traer su propia copia de la regla, sin equivocarse. La restricción está en el único lugar por el que pasan todos.

Tiene dos límites:

- **No dice que el dato sea verdadero.** Si la visita duró 60 minutos y alguien anota 90, entra. La base sabe que 90 cumple la regla, nada más.
- **No protege de quien puede cambiar las tablas.** Esa persona también puede sacar la regla. En SQLite, cualquiera que pueda escribir el archivo puede hacerlo.

> **Fuente:** adaptado de los §§3.5 a 3.8 de [CREATE TABLE](https://www.sqlite.org/lang_createtable.html) y de los §§1 y 2 de [STRICT Tables](https://www.sqlite.org/stricttables.html) y de la entrada 19 de [Result and Error Codes](https://www.sqlite.org/rescode.html#constraint), del proyecto SQLite, de [dominio público](https://www.sqlite.org/copyright.html). Que una restricción es una regla que el sistema revisa, del [capítulo 9 de Database Design](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.09%3A_Integrity_Rules_and_Constraints), de Adrienne Watt y Nelson Eng, CC BY. Cambios: traducción, recorte y ejemplos propios. Las salidas son de SQLite 3.51.0.
