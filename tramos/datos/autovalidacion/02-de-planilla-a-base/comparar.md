# Para comparar · Pasar una planilla con datos repetidos a una base que no quede a medias

**Abrilo con tu trabajo terminado.** Las partes 1 y 2 traen filas y resultados para probar lo tuyo. Desde la parte 3 aparece la solución.

Sirve para validarte sin un agente. También para revisar lo que te contestó uno.

Tus tablas pueden ser otras. Adaptá cada prueba a tus columnas.

## 1. Tus tablas

**Volver a la planilla.** Tu consulta da 10 filas. Contra la planilla hay una diferencia en cada sentido, y es a propósito: Pampa, el 2027-08-02 a la tarde, tenía 555-0247 y ahora sale con 555-0288, que es el celular del día más nuevo.

**El cambio de Arce** toca una sola fila y se ve en cuatro, los renglones 1, 2, 6 y 10. Si tuviste que tocar dos o más, ese celular está en más de un lugar.

**Un lugar para cada dato.** Contestá con tus tablas a la vista. ¿Cuántas filas hay que corregir si cambia…

- el celular de una familia o sus paseos a favor;
- la familia de un perro;
- el celular de un paseador;
- la plaza de una salida ya cargada?

La respuesta es una en todos. Si guardaste la plaza junto a cada perro anotado, o al lado del nombre del paseador, revisá eso: en estos diez renglones Omar va siempre a la Norte, y ninguna regla dice que tenga que seguir así.

**El objetivo 1 queda en «logrado»** si todo eso se cumple y si podés cargar a Vera sin salidas y a una familia sin perros.

**Filas malas.** Probá cada una en una copia recién armada, con `PRAGMA foreign_keys = ON`. Todas tienen que dar error.

| Regla | Fila |
| --- | --- |
| 1 | Otra familia Arce |
| 1 | Una familia con −1 paseos a favor · con el texto `'dos'` · con `1.5` · con `NULL` |
| 2 | Otro perro con la chapa 71 |
| 2 y 6 | Un perro de una familia que no existe · un perro con la familia en `NULL` |
| 3 | Otra Julia · un paseador con el celular en `NULL` |
| 4 | Una salida en el turno `'noche'` · otra de Julia el 2027-08-02 a la mañana, a la plaza Río · una de un paseador que no existe |
| 4 y 6 | Una salida con el turno, el día o la plaza en `NULL` |
| 5 | La chapa 71 otra vez en la salida de Julia del 2027-08-02 a la mañana · la chapa 99 en esa salida · la chapa 71 en una salida que no existe |

**Filas buenas.** Todas tienen que entrar, en este orden:

| Fila | Regla que la permite |
| --- | --- |
| Vera, 555-0303, sin salidas | 3 |
| Familia Echagüe, sin celular, con 5 a favor | 1 y 6 |
| Familia Funes, con 0 a favor y el celular 555-0223, igual que Bordón | 1 |
| Chapa 91, un tercer Milo, de Echagüe | 2 |
| Salida de Vera el 2027-08-02 a la mañana, a la Norte | 4 |
| Chapa 91 en esa salida | 5 |

**Si algo no coincide,** buscalo acá:

| Qué pasó | Por qué |
| --- | --- |
| Entró `'dos'` | En una tabla sin `STRICT`, SQLite guarda el texto. Y `CHECK (a_favor >= 0)` lo deja pasar, porque para SQLite un texto es mayor que cualquier número |
| Entró un turno en `NULL` | `CHECK` frena solo lo falso. Con `NULL`, la condición es desconocida: falta `NOT NULL` |
| Entró un perro de una familia que no existe | Las claves foráneas no estaban activadas en esa conexión |
| Entró la segunda salida de Julia | La salida tiene un número propio y nadie dijo que paseador, día y turno no se repiten juntos |
| Entró la chapa 71 dos veces | La lista de anotados no tiene una clave de salida y perro |
| No entró Vera | Los paseadores se guardan solo adentro de las salidas |
| No entró el tercer Milo, o Funes | Hay un `UNIQUE` que ninguna regla pide |
| No entró la salida de Vera | Se puso como clave el día, el turno y la plaza |

**El objetivo 2 queda en «logrado»** si las malas dieron error y las buenas entraron, y si tus propias pruebas cubren las reglas 1 a 6.

## 2. Tu programa

Empezá cada caso con la base recién armada: 10 anotados y Arce 4, Bordón 1, Cueto 2, Dávila 0.

| Caso | Anotados | Arce | Bordón | Cueto | Dávila | Por qué |
| --- | --- | --- | --- | --- | --- | --- |
| a | 11 | 3 | 1 | 2 | 0 | Se anotó y se descontó |
| b | 10 | 4 | 1 | 2 | 0 | Dávila no tiene paseos a favor |
| c | 10 | 4 | 1 | 2 | 0 | Milo, el de Arce, ya estaba en esa salida |
| d | 10 | 4 | 1 | 2 | 0 | No hay ninguna chapa 99 |
| e | 10 | 4 | 1 | 2 | 0 | Esa salida no existe |
| f | 10 | 4 | 1 | 2 | 0 | El corte fue antes del `COMMIT` |

En b, c, d y e, además, el programa avisa que no anotó.

- **11 anotados y Dávila en 0 en el caso b:** el programa avisó el error y después hizo `COMMIT`.
- **Arce en 3 y 10 anotados en el c o en el e:** lo mismo, con los cambios en el otro orden.
- **11 anotados en el d y nadie perdió un paseo:** el programa no activó las claves foráneas y no miró que el descuento cambió cero filas.
- **11 anotados y Bordón en 1 en el f:** no hay una transacción que junte los dos cambios.

**El objetivo 3 queda en «logrado»** si los seis casos coinciden.

## 3. Una solución

`base.sql`:

```sql
PRAGMA foreign_keys = ON;
CREATE TABLE familias (
  familia TEXT PRIMARY KEY,
  celular TEXT,
  a_favor INTEGER NOT NULL CHECK (a_favor >= 0)
) STRICT;
CREATE TABLE perros (
  chapa INT PRIMARY KEY,
  nombre TEXT NOT NULL,
  familia TEXT NOT NULL REFERENCES familias (familia)
) STRICT;
CREATE TABLE paseadores (
  paseador TEXT PRIMARY KEY,
  celular TEXT NOT NULL
) STRICT;
CREATE TABLE salidas (
  dia TEXT NOT NULL,
  turno TEXT NOT NULL CHECK (turno IN ('mañana', 'tarde')),
  paseador TEXT NOT NULL REFERENCES paseadores (paseador),
  plaza TEXT NOT NULL,
  PRIMARY KEY (dia, turno, paseador)
) STRICT;
CREATE TABLE anotados (
  dia TEXT NOT NULL,
  turno TEXT NOT NULL,
  paseador TEXT NOT NULL,
  chapa INTEGER NOT NULL REFERENCES perros (chapa),
  PRIMARY KEY (dia, turno, paseador, chapa),
  FOREIGN KEY (dia, turno, paseador) REFERENCES salidas (dia, turno, paseador)
) STRICT;

INSERT INTO familias
SELECT DISTINCT familia, cel_familia, a_favor FROM planilla
WHERE familia <> 'Dávila' OR dia = '2027-08-03';
INSERT INTO perros SELECT DISTINCT chapa, perro, familia FROM planilla;
INSERT INTO paseadores SELECT DISTINCT paseador, cel_paseador FROM planilla;
INSERT INTO salidas SELECT DISTINCT dia, turno, paseador, plaza FROM planilla;
INSERT INTO anotados SELECT dia, turno, paseador, chapa FROM planilla;
```

La clave de cada tabla sale de una regla: la familia, de la 1; la chapa, de la 2; el paseador, de la 3; el día, el turno y el paseador juntos, de la 4; y esos tres con la chapa, de la 5. La chapa es `INT` y no `INTEGER` a propósito: con `INTEGER PRIMARY KEY`, si falta el número, SQLite inventa uno.

La consulta de la parte 2:

```sql
SELECT a.dia, a.turno, a.paseador, q.celular AS cel_paseador, s.plaza,
       a.chapa, p.nombre AS perro, p.familia, f.celular AS cel_familia, f.a_favor
FROM anotados AS a
JOIN salidas AS s ON s.dia = a.dia AND s.turno = a.turno AND s.paseador = a.paseador
JOIN paseadores AS q ON q.paseador = a.paseador
JOIN perros AS p ON p.chapa = a.chapa
JOIN familias AS f ON f.familia = p.familia;
```

`anotar.py`:

```python
import os
import sqlite3
import sys

dia, turno, paseador = sys.argv[1:4]
chapa = int(sys.argv[4])
con = sqlite3.connect("paseos.db", isolation_level=None)
con.execute("PRAGMA foreign_keys = ON")
con.execute("BEGIN")
try:
    con.execute("INSERT INTO anotados VALUES (?, ?, ?, ?)", (dia, turno, paseador, chapa))
    if "--cortar" in sys.argv:
        os._exit(9)
    cambio = con.execute(
        "UPDATE familias SET a_favor = a_favor - 1 "
        "WHERE familia = (SELECT familia FROM perros WHERE chapa = ?)", (chapa,))
    if cambio.rowcount != 1:
        raise ValueError("no se descontó un paseo")
    con.execute("COMMIT")
    print("Anotado.")
except (sqlite3.Error, ValueError) as error:
    con.execute("ROLLBACK")
    print("No se anotó nada:", error)
    sys.exit(1)
```

`--cortar` está solo para el caso f. El programa mira dos cosas antes del `COMMIT`: que ninguna instrucción haya dado error y que el descuento haya cambiado una fila.

**Otra manera.** Una tabla `salidas` con un número propio y `UNIQUE (dia, turno, paseador)`, y los anotados con ese número y la chapa. Cumple las mismas reglas. Si la tuya es distinta de las dos y pasa las partes 1 y 2, vale.

## 4. Cómo seguir

- **Los tres objetivos en «logrado»:** el desafío está cumplido. Guardá tus archivos.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un agente te dijo otra cosa,** corré su fila o su pedido en una copia de tu base. Vale lo que contesta la base y lo que dice la regla.

> **Fuente:** el caso, los datos, las tablas y el programa son propios. Que un texto es mayor que cualquier número al comparar, del §4.1 de [Datatypes In SQLite](https://www.sqlite.org/datatype3.html), en inglés, del proyecto SQLite, de dominio público.
