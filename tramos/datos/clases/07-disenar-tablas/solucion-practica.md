# Una resolución de referencia

Las salidas se obtuvieron con SQLite 3.51.0. En otra versión pueden cambiar los espacios, el orden de las filas y el comienzo de los mensajes de error. Tus tablas pueden tener otros nombres.

## 1. Las tres formas en la fuente

1. Primera forma: se separa el grupo de cursos. Quedan `Student(StudentNo, StudentName, Major)` y `StudentCourse`, con clave `StudentNo, CourseNo`. Segunda: los datos del curso dependen solo de `CourseNo`, así que se van a `CourseInstructor`, y en `CourseGrade` queda la nota. Tercera: el nombre y la oficina de quien enseña dependen de `InstructorNo`, que no es la clave. Se van a `Instructor`, y `Course` se queda con `InstructorNo`.
2. `CourseGrade(StudentNo, CourseNo, Grade)` tiene una clave de dos columnas y está en segunda forma normal: la nota depende de las dos. La definición del glosario la dejaría afuera. Lo que está de más es pedir una clave de una sola columna. Lo que hay que pedir es que ninguna columna que no es clave dependa de solo una parte de la clave, como explica el mismo capítulo en «Second Normal Form». Con una clave de una sola columna no hay partes que revisar; con una de varias, hay que mirar. Una fuente buena puede tener una definición mal resumida, y se nota al probarla con su propio ejemplo.
3. Hay muchas filas posibles. Por ejemplo, un curso nuevo sin estudiantes: `StudentCourse` no lo acepta, porque `StudentNo` es parte de la clave.

## 2. La planilla del club, en papel

**Primera forma.** R1 pasa a tres filas: la 12 con telescopio, la 12 con trípode y el 15 con binoculares. R4 pasa a dos: la 33 con telescopio y la 33 con trípode. En total son **12**. La clave es `recorrida, socio, trae`.

| Columna | La determina | Regla |
| --- | --- | --- |
| `fecha`, `sitio` | `recorrida` | 1 |
| `contacto` | `sitio` | 2 |
| `nombre`, `telefono` | `socio` | 3 |
| `tarea` | `recorrida, socio` | 4 |

`recorrida → contacto` también vale, pero pasa por `sitio`.

| Flecha | ¿Quién la descarta? |
| --- | --- |
| `nombre → telefono` | Las filas: la 12 y la 33 se llaman Nadia y tienen teléfonos distintos |
| `sitio → recorrida` | Las filas: Loma está en R1 y en R3 |
| `fecha → recorrida` | Solo la regla 1. Hoy cada fecha tiene una recorrida |
| `socio → tarea` | Solo la regla 4. Hoy cada socio repite su tarea |

**El diseño:**

| Tabla | Clave | De dónde sale |
| --- | --- | --- |
| `socios(socio, nombre, telefono)` | `socio` | Dependían de una parte de la clave |
| `recorridas(recorrida, fecha, sitio)` | `recorrida` | Dependían de una parte de la clave |
| `sitios(sitio, contacto)` | `sitio` | Dependía de otra columna, `sitio` |
| `tareas(recorrida, socio, tarea)` | `recorrida, socio` | Dependía de una parte: dos de las tres columnas |
| `traen(recorrida, socio, trae)` | las tres | Lo que queda |

`tareas` es la que más se olvida. Si `tarea` se queda en `traen`, quien trae dos cosas tiene su tarea escrita dos veces.

## 3. Tres problemas con filas concretas

La cuenta da 12.

**Un cambio a medias.** Dos filas:

```text
sitio  contacto
-----  --------
Loma   Irma
Loma   Bruno
```

Las tres filas de R1 dicen Irma y las cuatro de R3, Bruno. La regla 2 pide un solo contacto. La base no sabe cuál vale: para ella son dos textos.

**Un dato que no entra.** El mensaje termina en `NOT NULL constraint failed: planilla.recorrida`. Sin `NOT NULL`, SQLite aceptaría la fila, incluso con parte de la clave vacía. Diría que en una recorrida sin código, alguien sin número tiene a Tito de contacto en Molino. Habría que acordarse de saltearla cada vez que se cuentan recorridas o personas.

**Un dato que se pierde.** Se borran dos filas y en la lista ya no está la Cantera. Se perdió que su contacto es Delia. La socia 33 sigue: también está en R3. Se salvó por casualidad, no por el diseño.

**Lo que esto no demuestra:** que haya pasado en una planilla real. Muestra que esta forma de guardar los datos lo permite.

## 4. Partir, unir y comparar

Esto va después de `socios`, que ya estaba:

```sql
CREATE TABLE sitios (
  sitio    TEXT NOT NULL PRIMARY KEY,
  contacto TEXT NOT NULL
);
INSERT INTO sitios SELECT DISTINCT sitio, contacto FROM planilla;

CREATE TABLE recorridas (
  recorrida TEXT NOT NULL PRIMARY KEY,
  fecha     TEXT NOT NULL,
  sitio     TEXT NOT NULL
);
INSERT INTO recorridas SELECT DISTINCT recorrida, fecha, sitio FROM planilla;

CREATE TABLE tareas (
  recorrida TEXT    NOT NULL,
  socio     INTEGER NOT NULL,
  tarea     TEXT    NOT NULL,
  PRIMARY KEY (recorrida, socio)
);
INSERT INTO tareas SELECT DISTINCT recorrida, socio, tarea FROM planilla;

CREATE TABLE traen (
  recorrida TEXT    NOT NULL,
  socio     INTEGER NOT NULL,
  trae      TEXT    NOT NULL,
  PRIMARY KEY (recorrida, socio, trae)
);
INSERT INTO traen SELECT DISTINCT recorrida, socio, trae FROM planilla;

CREATE VIEW unida AS
SELECT traen.recorrida, recorridas.fecha, recorridas.sitio, sitios.contacto, traen.socio,
       socios.nombre, socios.telefono, tareas.tarea, traen.trae
FROM traen
JOIN tareas ON tareas.recorrida = traen.recorrida AND tareas.socio = traen.socio
JOIN recorridas ON recorridas.recorrida = traen.recorrida
JOIN sitios ON sitios.sitio = recorridas.sitio
JOIN socios ON socios.socio = traen.socio;
```

`socios` tiene 4 filas; `sitios`, 3; `recorridas`, 4; `tareas`, 8; `traen`, 12, y `unida`, 12. La comparación:

```text
en_planilla  en_unida
-----------  --------
12           12

Faltan (están en planilla y no en unida):

Sobran (están en unida y no en planilla):

Fin de la comparación.
```

**La unión floja** da 24. Cada socio está en dos recorridas, así que cada cosa que trae encuentra sus dos tareas. En «Sobran» no aparecería nada: como hoy cada socio repite su tarea, las filas de más son copias exactas de otras que ya están, y `EXCEPT` no muestra repetidas. Lo delata la cuenta, 12 contra 24. Eso vale si la recorrida sale siempre de `traen`. Si sale de `tareas`, en «Sobran» aparecen filas falsas: por ejemplo, la 12 con el trípode en la R2. Son cuatro si también unís `recorridas` por `tareas`, y doce si cambiás solo la columna, porque además la fecha queda de otra recorrida.

**Los tres problemas:**

| Cambio | Filas que se tocan | Cómo se ve |
| --- | --- | --- |
| `UPDATE sitios SET contacto = 'Bruno' WHERE sitio = 'Loma';` | 1 | En `unida`, R1 y R3 dicen Bruno |
| `INSERT INTO sitios VALUES ('Molino', 'Tito');` | 1 | Está en `sitios`. No aparece en `unida`, que solo muestra recorridas |
| `DELETE` de la R4 en `recorridas`, `tareas` y `traen` | 1, 1 y 2 | `sitios` conserva la Cantera con Delia |

**`check.sh`** dice:

```text
1. Con la planilla de la clase: 12 filas; al unir, 12. Faltan 0 y sobran 0.
2. Con otras 30 planillas que cumplen las mismas reglas: salen las mismas filas.
3. Cada dato en un solo lugar: sí.
Está bien.
```

Pueden fallar el segundo y el tercero aunque el primero dé bien. Con `tarea` guardada en `socios`, hoy salen las 12 filas, y en otra planilla la misma persona tiene dos tareas y la clave se repite: `UNIQUE constraint failed: socios.socio`. Con `contacto` guardado en `recorridas`, los dos primeros dan bien y el tercero avisa que se repite.

Si le pusiste un código propio a cada sitio, el diseño puede ser igual de bueno. Contestá la misma pregunta: ¿hay algo que, si cambia, tengas que corregir en dos lugares?

## 5. Las ventas del club

**El dictamen.** La comparación prueba que con estas ocho filas no se perdió ni se inventó nada. El diseño tiene dos problemas:

- **`precio` no es del artículo.** Es lo que se cobró en esa venta: depende de `venta, articulo` (reglas 4 y 5). Si la guía pasa a 3500 y se corrige `articulos`, las ventas V1, V2 y V4 pasan a decir 3500, y se cobraron 3000. Las filas no lo muestran, porque hoy cada artículo aparece con un solo precio.
- **`nombre` depende de `socio`, no de la venta** (regla 2). Si Omar corrige su nombre y tiene dos ventas, hay que cambiarlo en las dos. Hoy no se ve, porque cada socio compró una sola vez.

Acá tener el precio escrito en cada renglón no es un dato repetido: tres renglones que dicen 3000 son tres hechos distintos. Si el club quiere guardar además el precio de lista actual, es otra columna, en `articulos`.

**Un diseño que cumple:**

| Tabla | Clave |
| --- | --- |
| `socios(socio, nombre)` | `socio` |
| `articulos(articulo, detalle)` | `articulo` |
| `ventas(venta, fecha, socio)` | `venta` |
| `renglones(venta, articulo, precio, cantidad)` | `venta, articulo` |

**La cuenta.** Con solo `JOIN` salen 5. Faltan la de V2 y las dos de V5: su `socio` está vacío y un valor vacío no es igual a ningún otro, así que no encuentran pareja. `LEFT JOIN` conserva las filas de la izquierda aunque no la encuentren:

```sql
CREATE TABLE socios (socio INTEGER PRIMARY KEY, nombre TEXT NOT NULL);
INSERT INTO socios
SELECT DISTINCT socio, nombre FROM planilla WHERE socio IS NOT NULL;

CREATE TABLE articulos (articulo TEXT NOT NULL PRIMARY KEY, detalle TEXT NOT NULL);
INSERT INTO articulos SELECT DISTINCT articulo, detalle FROM planilla;

CREATE TABLE ventas (venta TEXT NOT NULL PRIMARY KEY, fecha TEXT NOT NULL, socio INTEGER);
INSERT INTO ventas SELECT DISTINCT venta, fecha, socio FROM planilla;

CREATE TABLE renglones (
  venta    TEXT    NOT NULL,
  articulo TEXT    NOT NULL,
  precio   INTEGER NOT NULL,
  cantidad INTEGER NOT NULL,
  PRIMARY KEY (venta, articulo)
);
INSERT INTO renglones SELECT DISTINCT venta, articulo, precio, cantidad FROM planilla;

CREATE VIEW unida AS
SELECT renglones.venta, ventas.fecha, ventas.socio, socios.nombre,
       renglones.articulo, articulos.detalle, renglones.precio, renglones.cantidad
FROM renglones
JOIN ventas ON ventas.venta = renglones.venta
JOIN articulos ON articulos.articulo = renglones.articulo
LEFT JOIN socios ON socios.socio = ventas.socio;
```

**La fila que nadie dijo.** Sin `WHERE socio IS NOT NULL`, la fila vacía también entra en `socios`. Si además `nombre` acepta vacíos, en una columna `INTEGER PRIMARY KEY` SQLite cambia el vacío por un número nuevo: aparece un socio que no existe. La unión sigue dando 8, así que la comparación no lo ve. Se ve mirando la tabla, y `check.sh ventas` también lo marca.

**Qué me haría cambiar el diseño:** una regla distinta. Por ejemplo, que un artículo pueda cambiar de detalle y haya que recordar cuál se vendió. **Qué no se sabe con ocho filas:** si las reglas están completas, y si los datos son ciertos. Partir bien una planilla no corrige un precio mal anotado.
