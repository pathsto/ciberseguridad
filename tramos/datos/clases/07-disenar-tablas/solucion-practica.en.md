---
original: 081d3ca413c4
---
# A reference solution

The outputs were obtained with SQLite 3.51.0. In another version the spacing, the order of the rows and the beginning of the error messages may change. Your tables may have other names.

## 1. The three forms in the source

1. First form: the group of courses is separated. That leaves `Student(StudentNo, StudentName, Major)` and `StudentCourse`, with key `StudentNo, CourseNo`. Second: the course’s data depend only on `CourseNo`, so they go to `CourseInstructor`, and the grade stays in `CourseGrade`. Third: the instructor’s name and office depend on `InstructorNo`, which isn’t the key. They go to `Instructor`, and `Course` keeps `InstructorNo`.
2. `CourseGrade(StudentNo, CourseNo, Grade)` has a two-column key and is in second normal form: the grade depends on both. The glossary’s definition would leave it out. What shouldn’t be there is asking for a single-column key. What it should ask for is that no column outside the key depend on only a part of the key, as the same chapter explains under “Second Normal Form.” With a single-column key there are no parts to check; with a key of several columns, you have to look. A good source can have a badly summarized definition, and you notice when you test it against its own example.
3. There are many possible rows. For example, a new course with no students: `StudentCourse` doesn’t accept it, because `StudentNo` is part of the key.

## 2. The club’s spreadsheet, on paper

**First form.** R1 becomes three rows: 12 with the telescope, 12 with the tripod and 15 with binoculars. R4 becomes two: 33 with the telescope and 33 with the tripod. In total there are **12**. The key is `recorrida, socio, trae`.

| Column | Determined by | Rule |
| --- | --- | --- |
| `fecha`, `sitio` | `recorrida` | 1 |
| `contacto` | `sitio` | 2 |
| `nombre`, `telefono` | `socio` | 3 |
| `tarea` | `recorrida, socio` | 4 |

`recorrida → contacto` also holds, but it goes through `sitio`.

| Arrow | What rules it out? |
| --- | --- |
| `nombre → telefono` | The rows: 12 and 33 are both called Nadia and have different phone numbers |
| `sitio → recorrida` | The rows: Loma is in R1 and in R3 |
| `fecha → recorrida` | Only rule 1. Today each date has one walk |
| `socio → tarea` | Only rule 4. Today each member repeats their task |

**The design:**

| Table | Key | Where it comes from |
| --- | --- | --- |
| `socios(socio, nombre, telefono)` | `socio` | They depended on a part of the key |
| `recorridas(recorrida, fecha, sitio)` | `recorrida` | They depended on a part of the key |
| `sitios(sitio, contacto)` | `sitio` | It depended on another column, `sitio` |
| `tareas(recorrida, socio, tarea)` | `recorrida, socio` | It depended on a part: two of the three columns |
| `traen(recorrida, socio, trae)` | all three | What is left |

`tareas` is the one most often forgotten. If `tarea` stays in `traen`, whoever brings two things has their task written twice.

## 3. Three problems with specific rows

The count gives 12.

**A change half done.** Two rows:

```text
sitio  contacto
-----  --------
Loma   Irma
Loma   Bruno
```

The three rows of R1 say Irma and the four of R3, Bruno. Rule 2 asks for a single contact. The database doesn’t know which one holds: to it they are two texts.

**A fact that doesn’t go in.** The message ends in `NOT NULL constraint failed: planilla.recorrida`. Without `NOT NULL`, SQLite would accept the row, even with part of the key empty. It would say that on a walk with no code, someone with no number has Tito as their contact at Molino. You would have to remember to skip it every time you count walks or people.

**A fact that is lost.** Two rows are deleted, and the Cantera is no longer in the list. What was lost is that its contact is Delia. Member 33 is still there: they’re also in R3. They were saved by chance, not by the design.

**What this doesn’t prove:** that it has happened in a real spreadsheet. It shows that this way of storing the data allows it.

## 4. Split, join and compare

This goes after `socios`, which was already there:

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

`socios` has 4 rows; `sitios`, 3; `recorridas`, 4; `tareas`, 8; `traen`, 12; and `unida`, 12. The comparison:

```text
en_planilla  en_unida
-----------  --------
12           12

Faltan (están en planilla y no en unida):

Sobran (están en unida y no en planilla):

Fin de la comparación.
```

**The loose join** gives 24. Each member is in two walks, so each thing they bring finds both their tasks. Nothing would appear under `Sobran`: since today each member repeats their task, the extra rows are exact copies of others that are already there, and `EXCEPT` doesn’t show repeated ones. What gives it away is the count, 12 against 24. That holds if the walk always comes from `traen`. If it comes from `tareas`, false rows appear under `Sobran`: for example, 12 with the tripod in R2. There are four if you also join `recorridas` through `tareas`, and twelve if you change only the column, because the date is then also from another walk.

**The three problems:**

| Change | Rows touched | How you see it |
| --- | --- | --- |
| `UPDATE sitios SET contacto = 'Bruno' WHERE sitio = 'Loma';` | 1 | In `unida`, R1 and R3 say Bruno |
| `INSERT INTO sitios VALUES ('Molino', 'Tito');` | 1 | It’s in `sitios`. It doesn’t appear in `unida`, which shows only walks |
| `DELETE` of R4 in `recorridas`, `tareas` and `traen` | 1, 1 and 2 | `sitios` keeps the Cantera with Delia |

**`check.sh`** says:

```text
1. Con la planilla de la clase: 12 filas; al unir, 12. Faltan 0 y sobran 0.
2. Con otras 30 planillas que cumplen las mismas reglas: salen las mismas filas.
3. Cada dato en un solo lugar: sí.
Está bien.
```

The second and the third can fail even if the first is fine. With `tarea` stored in `socios`, today you get the 12 rows, and in another spreadsheet the same person has two tasks and the key is repeated: `UNIQUE constraint failed: socios.socio`. With `contacto` stored in `recorridas`, the first two are fine and the third warns that it’s repeated.

If you gave each site a code of your own, the design can be just as good. Answer the same question: is there anything that, if it changes, you have to correct in two places?

## 5. The club’s sales

**The verdict.** The comparison proves that with these eight rows nothing was lost or made up. The design has two problems:

- **`precio` doesn’t belong to the item.** It’s what was charged in that sale: it depends on `venta, articulo` (rules 4 and 5). If the field guide goes up to 3500 and `articulos` is corrected, sales V1, V2 and V4 now say 3500, and 3000 was charged. The rows don’t show it, because today each item appears with a single price.
- **`nombre` depends on `socio`, not on the sale** (rule 2). If Omar corrects their name and has two sales, it has to be changed in both. Today you don’t see it, because each member bought only once.

Here, having the price written in each line isn’t a repeated fact: three lines that say 3000 are three different facts. If the club also wants to store the current list price, that’s another column, in `articulos`.

**A design that complies:**

| Table | Key |
| --- | --- |
| `socios(socio, nombre)` | `socio` |
| `articulos(articulo, detalle)` | `articulo` |
| `ventas(venta, fecha, socio)` | `venta` |
| `renglones(venta, articulo, precio, cantidad)` | `venta, articulo` |

**The count.** With only `JOIN` you get 5. The one from V2 and the two from V5 are missing: their `socio` is empty and an empty value isn’t equal to any other, so they find no match. `LEFT JOIN` keeps the rows on the left even if they don’t find one:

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

**The row nobody stated.** Without `WHERE socio IS NOT NULL`, the empty row also goes into `socios`. If `nombre` accepts empty values too, in an `INTEGER PRIMARY KEY` column SQLite changes the empty value into a new number: a member who doesn’t exist appears. The join still gives 8, so the comparison doesn’t see it. You see it by looking at the table, and `check.sh ventas` flags it too.

**What would make me change the design:** a different rule. For example, that an item can change its description and you have to remember which one was sold. **What you can’t know from eight rows:** whether the rules are complete, and whether the data are true. Splitting a spreadsheet correctly doesn’t fix a price that was written down wrong.
