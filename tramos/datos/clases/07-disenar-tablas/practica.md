# Partir una planilla y volver a unirla

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, la fuente de la parte 1 y la documentación de SQLite. Sirve para buscar cómo se escribe algo, no para que te den las tablas hechas. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 180 minutos en cinco partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar».

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Papel, la consola `sqlite3`, Python 3.9 o más nuevo y la carpeta del laboratorio. Si no tenés el camino, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/datos/labs/07-disenar-tablas
sqlite3 --version
python3 revisar.py preparar
```

La última orden crea `trabajo/`, con dos archivos para completar. Una base de SQLite es un archivo: todo lo que hagas queda en esa carpeta.

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Si `sqlite3` no aparece, instalalo desde los paquetes de tu sistema o desde sqlite.org. Si `python3` no aparece, instalá Python desde los paquetes de tu sistema o desde python.org.
- Si la consola muestra `...>`, a la instrucción le falta el `;` final. Escribilo y apretá Enter.
- Si dice que una tabla `already exists`, estás corriendo un archivo por segunda vez sobre la misma base. Borrá ese archivo `.db` de `trabajo/` y armalo de nuevo.
- Si no tenés Bash, usá `python3 revisar.py comprobar club` en lugar de `bash check.sh`.

## 1. Las tres formas en la fuente (20 min)

1. En [Database Design, capítulo 12](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.12%3A_Normalization), en inglés, seguí el ejemplo de `Student_Grade_Report` desde «First Normal Form» hasta el final de «Third Normal Form». *Primary key* (PK) es la clave primaria; *repeating group*, la lista adentro de una fila. Anotá, en cada paso, qué columnas se van, a qué tabla y con qué clave.
2. En «Second Normal Form», el capítulo explica qué se pide cuando la clave tiene varias columnas. Pero su glosario, en «Key Terms and Abbreviations», define la segunda forma normal así: «the relation must be in 1NF and the PK comprises a single attribute», es decir, la tabla está en 1FN y la clave es una sola columna. Buscá en el ejemplo una tabla que esté en segunda forma normal y no cumpla esa definición. ¿Qué parte de la definición está de más, y qué habría que pedir en su lugar?
3. Elegí uno de los tres problemas que el capítulo nombra en la primera forma normal y escribí una fila inventada que lo muestre.

Si la página no abre, hacé el punto 1 con la radio de la lectura 2 y anotá que los puntos 2 y 3 quedaron sin contrastar.

**Para retomar:** guardá las cuatro tablas finales del ejemplo, con sus claves.

## 2. La planilla del club, en papel (35 min)

Caso ficticio. Un club de observación de aves organiza recorridas. Anota todo en una planilla, con una fila por persona y por recorrida:

| recorrida | fecha | sitio | contacto | socio | nombre | telefono | tarea | trae |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | 2027-03-06 | Loma | Irma | 12 | Nadia | 555-0112 | registro | telescopio, trípode |
| R1 | 2027-03-06 | Loma | Irma | 15 | Omar | 555-0115 | mapa | binoculares |
| R2 | 2027-03-20 | Laguna | Raúl | 12 | Nadia | 555-0112 | registro | telescopio |
| R2 | 2027-03-20 | Laguna | Raúl | 21 | Sofía | 555-0121 | recepción | binoculares, manta |
| R3 | 2027-04-10 | Loma | Irma | 15 | Omar | 555-0115 | mapa | binoculares, cuaderno |
| R3 | 2027-04-10 | Loma | Irma | 21 | Sofía | 555-0121 | recepción | manta |
| R3 | 2027-04-10 | Loma | Irma | 33 | Nadia | 555-0133 | mapa | telescopio |
| R4 | 2027-04-24 | Cantera | Delia | 33 | Nadia | 555-0133 | mapa | telescopio, trípode |

Estas son las reglas del club:

1. Cada recorrida tiene un código, una fecha y un sitio. Puede haber dos recorridas en la misma fecha.
2. Cada sitio tiene una sola persona de contacto, que guarda la llave de la tranquera. Una persona puede ser contacto de varios sitios. Se anota la actual: el club no guarda quién lo fue antes.
3. Cada socio tiene un número que no se repite, un nombre y un teléfono. Dos socios pueden llamarse igual o compartir el teléfono.
4. En cada recorrida, cada socio anotado cumple una sola tarea. En otra recorrida puede cumplir otra.
5. Cada socio anotado trae al menos una cosa. Puede traer varias, y varias personas pueden traer lo mismo.

Sin computadora:

1. Pasá la planilla a la primera forma normal. Escribí las filas nuevas de R1 y R4 y contá cuántas quedan en total. ¿Cuál es la clave ahora?
2. Para cada una de estas columnas, anotá qué columna o columnas la determinan, las menos posibles, y con qué regla: `fecha`, `sitio`, `contacto`, `nombre`, `telefono`, `tarea`.
3. Estas cuatro flechas no valen: `nombre → telefono`, `fecha → recorrida`, `socio → tarea`, `sitio → recorrida`. Para cada una, decí si ya la descartan las filas, y cuáles, o si solo la descarta una regla.
4. Escribí en qué tablas la partirías, con la clave de cada una. Al lado de cada columna que movés, poné si dependía de una parte de la clave o de otra columna.

**Para retomar:** guardá la lista de flechas y tu diseño. Todavía no abras la parte 4.

## 3. Tres problemas con filas concretas (25 min)

`club.sql` carga la misma planilla en la primera forma normal, en una tabla llamada `planilla`. Usá una base de prueba, para romperla sin problema:

```sh
sqlite3 -bail trabajo/prueba.db ".read club.sql"
sqlite3 trabajo/prueba.db
```

La segunda orden abre la consola. Escribí ahí `.headers on` y `.mode column`, para ver los nombres de las columnas. Para salir, `.quit`.

1. `SELECT count(*) FROM planilla;` ¿Da lo que contaste en el papel?
2. **Un cambio a medias.** Desde ahora, la llave de Loma la tiene Bruno. Alguien se ocupa de la próxima recorrida en ese sitio, la R3, y corrige solo esa. Predecí cuántas filas va a mostrar la segunda instrucción:

   ```sql
   UPDATE planilla SET contacto = 'Bruno' WHERE recorrida = 'R3';
   SELECT DISTINCT sitio, contacto FROM planilla WHERE sitio = 'Loma';
   ```

   ¿Qué filas se contradicen? ¿Puede la base decir cuál vale?
3. **Un dato que no entra.** El club consigue un sitio nuevo, Molino, con Tito de contacto. Todavía no hay ninguna recorrida ahí. Predecí qué contesta:

   ```sql
   INSERT INTO planilla (sitio, contacto) VALUES ('Molino', 'Tito');
   ```

   La tabla se creó con `NOT NULL` en sus columnas: no acepta que falte un valor. Si se lo sacaras, la fila entraría. ¿Qué diría esa fila, y qué recorrida sería?
4. **Un dato que se pierde.** La R4 se suspende y hay que borrarla. Antes de hacerlo, anotá qué se va a perder además de esa recorrida. Después:

   ```sql
   DELETE FROM planilla WHERE recorrida = 'R4';
   SELECT DISTINCT sitio, contacto FROM planilla;
   ```

   ¿Se perdió también la socia 33? ¿Por qué?

**Para retomar:** guardá las tres salidas con la fila que muestra cada problema.

## 4. Partir, unir y comparar (55 min)

1. Abrí `trabajo/partir-club.sql` con tu editor. La tabla `socios` ya está hecha: usala de modelo. Escribí las demás según tu diseño, cada una con su `PRIMARY KEY` y su `INSERT ... SELECT DISTINCT`. Conservá los nombres de las columnas y su tipo: `INTEGER` para `socio`, `precio` y `cantidad`, y `TEXT` para las demás. Si cambiás el tipo, la misma fila puede salir en «Faltan» y en «Sobran»: para SQLite, el número 12 y el texto «12» son distintos. Una clave de dos columnas se escribe al final, así: `PRIMARY KEY (recorrida, socio)`.
2. Al final, escribí la unión. `CREATE VIEW unida AS` seguido de un `SELECT` guarda la consulta con ese nombre, y después se la usa como si fuera una tabla. Tiene que dar las nueve columnas y salir de tus tablas, no de `planilla`.
3. Predecí cuántas filas va a tener cada tabla y cuántas va a dar `unida`. Armá una base nueva y corré tu archivo:

   ```sh
   sqlite3 -bail trabajo/club.db ".read club.sql"
   sqlite3 -bail trabajo/club.db ".read trabajo/partir-club.sql"
   sqlite3 -bail trabajo/club.db ".read comparar-club.sql"
   ```

   La última muestra las dos cuentas, las filas que faltan y las que sobran. Si corregís tu archivo, borrá `trabajo/club.db` y repetí las tres.
4. **Una unión floja.** En `sqlite3 trabajo/club.db`, contá qué pasa si unís las tareas con lo que trae cada uno **solo por `socio`**, sin la recorrida. Reemplazá los nombres por los de tus tablas:

   ```sql
   SELECT count(*) FROM traen JOIN tareas ON tareas.socio = traen.socio;
   ```

   Predecí el número. Si esa unión estuviera en `unida`, con la recorrida tomada siempre de `traen`, en la columna y en las demás uniones, ¿aparecería algo en «Sobran»? Mirá qué trae cada fila de más antes de contestar.
5. **Los tres problemas, otra vez.** En la misma base, cambiá el contacto de Loma a Bruno, cargá el sitio Molino con Tito y borrá la R4 de las tablas donde aparece. Antes de cada uno, escribí cuántas filas vas a tocar. Después de cada uno, mostrá con una consulta que el problema de la parte 3 ya no está.
6. Corré `bash check.sh`. Hace tres controles, en una base aparte y en memoria: une tus tablas y las compara con la planilla; repite lo mismo con otras 30 planillas inventadas que cumplen las reglas del club, y revisa si algún dato quedó repetido. Predecí cuál te puede fallar aunque el primero dé bien.

Si `check.sh` no entiende tu diseño porque agregaste columnas propias, como un código para cada sitio, no quiere decir que esté mal. Anotá por qué las agregaste y compará con la solución.

**Para retomar:** guardá `partir-club.sql`, la comparación y la salida de `check.sh`.

## 5. Las ventas del club (45 min)

**Sin ayuda**, y sin correr nada hasta el punto 4. El mismo club ficticio vende guías y accesorios. Esta es su planilla, con una fila por artículo de cada venta. Está en `ventas.sql`.

| venta | fecha | socio | nombre | articulo | detalle | precio | cantidad |
| --- | --- | --- | --- | --- | --- | --- | --- |
| V1 | 2027-03-06 | 12 | Nadia | A1 | guía de aves | 3000 | 1 |
| V1 | 2027-03-06 | 12 | Nadia | A2 | gorra | 5000 | 1 |
| V2 | 2027-03-20 | | | A1 | guía de aves | 3000 | 2 |
| V3 | 2027-03-20 | 33 | Nadia | A3 | póster del humedal | 4000 | 1 |
| V4 | 2027-04-10 | 15 | Omar | A1 | guía de aves | 3000 | 1 |
| V4 | 2027-04-10 | 15 | Omar | A2 | gorra | 5000 | 2 |
| V5 | 2027-04-24 | | | A2 | gorra | 5000 | 1 |
| V5 | 2027-04-24 | | | A3 | póster del humedal | 4000 | 1 |

Las reglas:

1. Cada venta tiene un código y una fecha. Si compró un socio, se anota su número. Si compró alguien de afuera, el número y el nombre quedan vacíos.
2. Cada socio tiene un solo nombre. Dos socios pueden llamarse igual.
3. Cada artículo tiene un código y un solo detalle.
4. En una venta, cada artículo aparece una sola vez, con la cantidad y el precio por unidad que se cobró.
5. El club cambia los precios cuando le parece. Una venta ya hecha no cambia.

Alguien propuso este diseño:

> `articulos(articulo, detalle, precio)`, `ventas(venta, fecha, socio, nombre)` y `renglones(venta, articulo, cantidad)`. Lo uní con `JOIN` y salieron las 8 filas, sin faltantes ni sobrantes. Está bien partido.

1. Escribí un dictamen: qué prueba esa comparación, qué está mal igual y qué regla lo muestra. Para cada cosa, contá qué pasaría con un cambio concreto.
2. Diseñá tus tablas, con la clave de cada una.
3. Predecí cuántas filas da tu unión si usás solo `JOIN`. Si no son 8, decí cuáles faltan y qué hacés para que no falten.
4. Recién ahora, escribí `trabajo/partir-ventas.sql`, con las tablas y la vista `unida`. Corré los mismos tres pasos de la parte 4 con `trabajo/ventas.db`, `ventas.sql`, `trabajo/partir-ventas.sql` y `comparar-ventas.sql`. Mirá también las filas de cada tabla: ¿alguna dice algo que la planilla no decía?
5. Corré `bash check.sh ventas`. Si algo no coincide con tu predicción, explicá por qué antes de corregirlo.
6. Escribí qué evidencia te haría cambiar tu diseño, y qué no podés saber con estas ocho filas.

**Para retomar:** guardá tu dictamen y tu primer diseño, aunque lo hayas corregido, antes de abrir la solución.

> **Fuente:** el ejemplo de la parte 1, del capítulo [12](https://eng.libretexts.org/Bookshelves/Computer_Science/Databases_and_Data_Structures/Database_Design_2e_(Watt)/01%3A_Chapters/1.12%3A_Normalization) de *Database Design*, 2.ª edición, de Adrienne Watt, CC BY (la página no dice qué versión); se cita una frase. Las órdenes de la consola, de [Command Line Shell For SQLite](https://www.sqlite.org/cli.html), de dominio público. Los casos, las planillas y los programas son propios.
