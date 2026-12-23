# Solución: trece filas y ocho reglas

Comparala con lo tuyo después de escribirlo. Las salidas son de SQLite 3.51.0 en la consola y 3.53.4 en Python. En otra versión puede cambiar algún detalle del texto.

## 1. Lo que dice el manual

1. No admite `NULL` si es `INTEGER PRIMARY KEY`, si la tabla es `WITHOUT ROWID`, si la tabla es `STRICT` o si además dice `NOT NULL`. En los demás casos lo admite, por un error viejo que quedó.
2. Como distintos. Por eso pueden repetirse.
3. Si la condición da `NULL`, no hay violación: la fila entra. Adentro no puede haber una subconsulta, o sea, una consulta a otras filas.
4. Cada conexión, por separado.
5. 1 si están activadas y 0 si no. Si no devuelve nada, esa versión no las tiene. No conviene suponer el valor inicial porque puede cambiar en una versión futura.

## 2. De la regla a la restricción

```sql
CREATE TABLE sillon (
  codigo      TEXT PRIMARY KEY
) STRICT;

CREATE TABLE paciente (
  ficha       INTEGER PRIMARY KEY,
  nombre      TEXT NOT NULL CHECK (nombre <> ''),
  documento   TEXT UNIQUE,
  nacimiento  INTEGER
) STRICT;

CREATE TABLE turno (
  numero      INTEGER PRIMARY KEY,
  paciente    INTEGER NOT NULL REFERENCES paciente (ficha),
  sillon      TEXT NOT NULL REFERENCES sillon (codigo),
  dia         TEXT NOT NULL CHECK (dia IS date(dia)),
  hora        TEXT NOT NULL CHECK (hora IS strftime('%H:%M', hora)),
  minutos     INTEGER NOT NULL CHECK (minutos IN (20, 40, 60)),
  tipo        TEXT NOT NULL CHECK (tipo IN ('primera', 'control')),
  UNIQUE (sillon, dia, hora)
) STRICT;
```

| Regla | Qué pasaría con una sola |
| --- | --- |
| 1 | Con `PRIMARY KEY` en una tabla común, un sillón sin código. Lo frena que la tabla sea `STRICT`. |
| 2 | Con `UNIQUE` solo, un paciente sin número de ficha. `INTEGER PRIMARY KEY` no lo deja pasar: si falta, la base pone el número. |
| 3 | Con `NOT NULL` solo, el nombre `''`. Con `CHECK (nombre <> '')` solo, el nombre `NULL`. |
| 4 | Acá alcanza con una. Si agregás `NOT NULL`, dejan de entrar los pacientes sin documento, y la regla los permite. |
| 6 | Con `REFERENCES` solo, un turno sin paciente. |
| 7 | Con `CHECK` solo, un turno sin duración o sin tipo. |
| 8 | Alcanza con una, pero sobre las tres columnas juntas. `UNIQUE` en `hora` dejaría un solo turno a las 10:00 en toda la historia. |

Hay otras formas válidas, y el programa las acepta: `TEXT NOT NULL UNIQUE` en vez de `TEXT PRIMARY KEY`, o `length(trim(nombre)) > 0`, que además frena un nombre hecho solo de espacios.

**Lo que esto demuestra:** que con estas reglas y las claves activadas pasaron las filas buenas que se probaron y no las malas. **Lo que no:** que no falte una regla que el consultorio no contó.

## 3. Tres que entran y diez que no

Estas filas cumplen la consigna. Las tuyas pueden tener otros valores.

```sql
-- v2 espera: entra
INSERT INTO paciente (ficha, nombre, documento, nacimiento) VALUES (15, 'Darío Funes', NULL, 1990);
-- v3 espera: entra
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (14, 'S1', '2027-03-03', '10:00', 20, 'control');
-- m2 espera: PRIMARY KEY
INSERT INTO sillon (codigo) VALUES (NULL);
-- m3 espera: NOT NULL
INSERT INTO paciente (ficha, nombre, documento, nacimiento) VALUES (15, NULL, 'D-503', 1990);
-- m4 espera: CHECK
INSERT INTO paciente (ficha, nombre, documento, nacimiento) VALUES (15, '', 'D-503', 1990);
-- m5 espera: UNIQUE
INSERT INTO paciente (ficha, nombre, documento, nacimiento) VALUES (15, 'Darío Funes', 'D-501', 1990);
-- m6 espera: STRICT
INSERT INTO paciente (ficha, nombre, documento, nacimiento) VALUES (15, 'Darío Funes', 'D-503', 'no sabe');
-- m7 espera: FOREIGN KEY
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (99, 'S2', '2027-03-02', '10:00', 40, 'control');
-- m8 espera: CHECK
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (14, 'S2', '2027-03-02', '10:00', 30, 'control');
-- m9 espera: CHECK
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (14, 'S2', '2027-03-02', '10:00', NULL, 'control');
-- m10 espera: UNIQUE
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (14, 'S1', '2027-03-02', '10:00', 20, 'control');
```

```text
v1   esperabas entra        pasó entra
v2   esperabas entra        pasó entra
v3   esperabas entra        pasó entra
m1   esperabas PRIMARY KEY  pasó PRIMARY KEY  UNIQUE constraint failed: sillon.codigo
m2   esperabas PRIMARY KEY  pasó NOT NULL     NOT NULL constraint failed: sillon.codigo
m3   esperabas NOT NULL     pasó NOT NULL     NOT NULL constraint failed: paciente.nombre
m4   esperabas CHECK        pasó CHECK        CHECK constraint failed: nombre <> ''
m5   esperabas UNIQUE       pasó UNIQUE       UNIQUE constraint failed: paciente.documento
m6   esperabas STRICT       pasó STRICT       cannot store TEXT value in INTEGER column paciente.nacimiento
m7   esperabas FOREIGN KEY  pasó FOREIGN KEY  FOREIGN KEY constraint failed
m8   esperabas CHECK        pasó CHECK        CHECK constraint failed: minutos IN (20, 40, 60)
m9   esperabas CHECK        pasó NOT NULL     NOT NULL constraint failed: turno.minutos
m10  esperabas UNIQUE       pasó UNIQUE       UNIQUE constraint failed: turno.sillon, turno.dia, turno.hora
Predicciones que coinciden: 11 de 13.
```

Las dos predicciones equivocadas quedaron a propósito, porque son las más comunes:

- **`m2`.** Lo que la frena viene de la clave primaria, y la idea es correcta. Pero en una tabla `STRICT` la clave trae un `NOT NULL` adentro, y eso es lo que nombra el mensaje.
- **`m9`.** El `CHECK` no la frena nunca: `NULL IN (20, 40, 60)` da `NULL`. La frena el `NOT NULL`. Si no lo hubieras escrito, entraba.

En `m1`, el mensaje dice `UNIQUE` y el programa, `PRIMARY KEY`. El programa mira qué columnas forman la clave de esa tabla, que es lo que tenés que hacer vos cuando leés el mensaje en la consola.

**Punto 5.** Sin `STRICT` en `sillon`, `m2` entra: una clave primaria de texto en una tabla común admite `NULL`. Las otras doce dan lo mismo.

## 4. La misma base, otra conexión

La primera consola:

```text
sqlite> PRAGMA foreign_keys;
0
sqlite> PRAGMA foreign_keys = ON;
sqlite> INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (99, 'S2', '2027-03-04', '10:00', 20, 'control');
Runtime error: FOREIGN KEY constraint failed (19)
sqlite> .quit
```

La segunda, sin el turno de 30 minutos, que sigue dando `CHECK constraint failed: minutos IN (20, 40, 60) (19)`:

```text
sqlite> PRAGMA foreign_keys;
0
sqlite> INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (99, 'S2', '2027-03-04', '10:00', 20, 'control');
sqlite> SELECT * FROM turno;
1|12|S1|2027-03-02|10:00|60|primera
2|13|S1|2027-03-02|11:00|20|control
3|99|S2|2027-03-04|10:00|20|control
sqlite> PRAGMA foreign_keys = ON;
sqlite> PRAGMA foreign_key_check;
turno|3|paciente|1
sqlite> DELETE FROM turno WHERE paciente = 99;
sqlite> PRAGMA foreign_key_check;
sqlite> .quit
```

El turno del paciente 99 entra, y activar las claves después no lo saca ni avisa: hay que buscarlo. El `CHECK` sigue frenando, porque no hay que activarlo.

**Punto 6.** Les pediría que activen las claves cada vez que abren la conexión y que, si `PRAGMA foreign_keys;` no contesta 1, no escriban. Me convencería que la página y el agente intenten cargar, cada uno por su camino, un turno de un paciente que no existe en una copia de la base, y ver que falla. Que falle en mi consola no dice nada de ellos.

## 5. Cuatro reglas más

| Regla | Qué hay que mirar | ¿Se puede? |
| --- | --- | --- |
| A | Dos datos de la misma fila | Sí: `CHECK (tipo <> 'primera' OR minutos = 60)` |
| B | Si ese par ya está en otra fila | Sí: `UNIQUE (paciente, dia)` |
| C | El comienzo **y la duración** de los otros turnos del sillón | No, con estas columnas |
| D | El documento en papel | No, con ninguna columna |

**A** es una promesa con «si»: solo la rompe una primera visita que no dura 60. La condición dice «no es primera, o dura 60».

**B** parece pedir una cuenta de otras filas, y por eso es fácil descartarla. Pero «no hay dos con el mismo» es justo lo que sabe hacer `UNIQUE`. En el medio de un tratamiento puede ser una regla mala, si alguien necesita volver a la tarde. Eso se le pregunta a Elvira, no a la base.

**C** es la que estas restricciones no expresan. `UNIQUE` compara si son iguales, no si se pisan. Esta fila entra:

```sql
-- m1 espera: entra
INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (14, 'S1', '2027-03-02', '10:20', 20, 'control');
```

```text
m1   esperabas entra        pasó entra           <- ENTRÓ
```

De 10:20 a 10:40 el sillón `S1` está ocupado por el turno de las 10:00, que dura 60 minutos. La fila cumple las ocho reglas, la A y la B. Si la tuya no entró, mirá qué restricción la frenó: quizá el paciente que elegiste ya tenía un turno ese día y la paró la B.

¿Hay salida? Sí, cambiando las columnas: si cada fila fuera un bloque de 20 minutos y no un turno entero, `UNIQUE (sillon, dia, bloque)` alcanzaría. También se puede revisar en el programa, con cuidado de que dos no carguen a la vez, o con un *trigger*, código que la base corre en cada cambio. Las tres quedan afuera de esta clase. PostgreSQL tiene además una restricción para casos así, `EXCLUDE`: está en la bibliografía.

**D** no la puede mostrar ninguna fila. Una con el documento equivocado es igual, para la base, a una con el correcto.

**Una respuesta para Elvira:** «La base no deja cargar un turno de un paciente o un sillón que no existen, de una duración rara, ni dos que empiecen juntos en el mismo sillón. Lo de los pacientes y sillones depende de que la página y el agente activen las claves, y hay que probarlo en cada uno. No cuida que dos turnos se pisen si empiezan a distinta hora: hasta que cambiemos la tabla, eso lo revisa la página antes de cargar, y vos mirás la agenda del día siguiente. Tampoco sabe si el documento es el correcto: se compara con el papel en la primera visita».

**Qué me haría cambiar de idea:** una fila que rompa una de las ocho reglas y entre con las claves activadas, o un turno bueno que la base rechace.
