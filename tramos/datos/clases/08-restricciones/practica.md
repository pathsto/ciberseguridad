# Trece filas y ocho reglas

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el `README.md` del laboratorio y las dos páginas de SQLite de la parte 1. Sirve para buscar cómo se escribe algo, no para que te den las restricciones hechas. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 125 minutos en cinco partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar». Si la hacés en dos días, el mejor corte es después de la parte 3.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Qué necesitás.** Python 3.9 o más nuevo, la consola `sqlite3` y la carpeta del laboratorio. Si no tenés el camino, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/datos/labs/08-restricciones
sqlite3 --version
bash preparar.sh
```

La versión tiene que ser 3.37 o más nueva. `preparar.sh` crea la carpeta `trabajo/`, con dos archivos para completar: `reglas.sql`, con las tablas, y `filas.sql`, con las filas de prueba. Todo queda en tu computadora. Las personas y los documentos son inventados: no cargues datos reales.

**Si algo falla, no sigas con el paso siguiente.** Anotá la orden y el mensaje.

- Si `sqlite3` no aparece, el `README.md` dice cómo instalarlo y con qué reemplazarlo. Hace falta solo en la parte 4.
- Si `turnos.py` dice que «la base no entendió las tablas», falta una coma, sobra una o quedó un paréntesis sin cerrar. Las comas van entre renglones, y el último no lleva.
- Si dice `foreign key mismatch`, una clave foránea apunta a una columna que todavía no es clave. Completá primero esa.
- Si dice que tus reglas no dejan entrar un dato que el consultorio ya tiene, una de tus reglas pide más de lo que corresponde. El mensaje nombra la columna.
- Si `preparar.sh` dice que ya hay algo en `trabajo`, cambiale el nombre: ahí están tus respuestas.

## 1. Lo que dice el manual (20 min)

Las dos páginas están en inglés.

En [CREATE TABLE](https://www.sqlite.org/lang_createtable.html), leé los §§3.5 a 3.8. Salteá lo que hable de «conflict» o de índices. Contestá con el texto delante:

1. ¿En qué casos una columna que es `PRIMARY KEY` **no** admite `NULL`? El texto nombra cuatro.
2. Para `UNIQUE`, ¿dos `NULL` cuentan como iguales o como distintos?
3. ¿Qué pasa si la condición de un `CHECK` da `NULL`? ¿Qué no puede haber adentro de un `CHECK`?

En [SQLite Foreign Key Support](https://www.sqlite.org/foreignkeys.html), leé el §2:

4. ¿Quién tiene que activar las claves foráneas, y cada cuánto?
5. ¿Qué contesta `PRAGMA foreign_keys;` en cada caso? ¿Por qué el texto recomienda no suponer nada sobre el valor inicial?

Si una página no abre, contestá con las lecturas y anotá que quedó sin cotejar.

**Para retomar:** guardá las cinco respuestas.

## 2. De la regla a la restricción (35 min)

Caso ficticio. Un consultorio de podología tiene dos sillones y anota sus turnos en una base. Los turnos los cargan Elvira, que es la podóloga, la página web y un agente que lee los mensajes de los pacientes. Estas son las reglas:

| # | Regla |
| --- | --- |
| 1 | Cada sillón tiene un código, como `S1`. No falta y no se repite. |
| 2 | Cada paciente tiene un número de ficha que no se repite. |
| 3 | De cada paciente se sabe el nombre. No falta ni queda vacío. |
| 4 | El documento puede faltar. Si está, no hay dos pacientes con el mismo. |
| 5 | El año de nacimiento puede faltar. Si está, es un número entero. |
| 6 | Cada turno es de un paciente y de un sillón que existen. |
| 7 | Cada turno dura 20, 40 o 60 minutos y es de tipo `primera` o `control`. Ninguno de los dos datos falta. |
| 8 | Un mismo sillón no tiene dos turnos que empiecen el mismo día a la misma hora. |
| 9 | El día y la hora existen y están bien escritos. |

La 9 ya está escrita. `date(dia)` devuelve el día en su forma normal, o `NULL` si no lo entiende, y `CHECK (dia IS date(dia))` pide que sea igual a lo que se cargó. `IS` compara como `=`, pero con `NULL` contesta sí o no. `hora` hace lo mismo con `strftime`. No tenés que cambiar ninguna de las dos ni escribir algo así.

1. **En papel**, hacé una tabla con cada regla, de la 1 a la 8: qué restricción o restricciones la cumplen, en qué columna, y **qué fila mala pasaría si pusieras solo la primera que se te ocurrió**. En al menos dos reglas hace falta más de una.
2. Abrí `trabajo/reglas.sql` con un editor de texto. Escribí las restricciones y convertí las tres tablas en `STRICT`. No cambies los nombres ni el orden de las columnas.
3. Contá cuántas de las ocho esperás tener bien y corré:

   ```sh
   python3 turnos.py reglas
   ```

   El programa arma una base nueva con tus reglas y prueba filas con valores que cambian en cada corrida. Si algo no da lo previsto, dice qué regla fue y qué fila entró, o cuál no pudo entrar. No te dice qué restricción escribir.
4. Corregí **una cosa por vez**. Para cada aviso, anotá qué habías escrito y qué dejaba pasar.

Que una regla frene de más también es un error: una base que rechaza un turno bueno manda a la gente a anotarlo en un papel.

**Para retomar:** guardá tu tabla y `trabajo/reglas.sql`.

## 3. Tres que entran y diez que no (35 min)

Que el programa no avise nada es la prueba de otro. Ahora escribí la tuya, en `trabajo/filas.sql`. Cada fila es un `INSERT` con una línea arriba que dice cómo se llama y qué esperás:

```sql
-- m1 espera: PRIMARY KEY
INSERT INTO sillon (codigo) VALUES ('S1');
```

Las `v` tienen que entrar. Las `m`, no. Después de `espera:` va `entra` o la restricción que creés que **va a nombrar la base**: `PRIMARY KEY`, `NOT NULL`, `UNIQUE`, `CHECK`, `FOREIGN KEY` o `STRICT`. La `v1` y la `m1` ya están. Una diferencia con la consola: si se repite una clave primaria, la base dice `UNIQUE` y este programa lo muestra como `PRIMARY KEY`. Por eso la `m1` espera eso.

El consultorio ya tiene cargado lo que ves en `base.sql`: los sillones `S1` y `S2`, los pacientes 12, 13 y 14, y dos turnos. Cada fila tuya se prueba contra esos datos, en una base recién armada: no se molestan entre sí.

1. Escribí dos filas más que **tienen que entrar**:
   - `v2`: otro paciente sin documento, cuando ya hay uno;
   - `v3`: un turno en el mismo sillón y a la misma hora que uno cargado, otro día.
2. Escribí las nueve que faltan, que **no tienen que entrar**:
   - `m2`: un sillón sin código;
   - `m3`: un paciente sin nombre;
   - `m4`: un paciente con el nombre vacío;
   - `m5`: un paciente con el documento de otro;
   - `m6`: un paciente con el año de nacimiento escrito con letras;
   - `m7`: un turno de un paciente que no existe;
   - `m8`: un turno de 30 minutos;
   - `m9`: un turno sin duración;
   - `m10`: un turno en un sillón que ya está dado a esa hora.

   Un consejo: copiá una fila que entra y cambiale **un solo dato**. Si cambiás dos, no vas a saber cuál la frenó.
3. Con las predicciones escritas, corré:

   ```sh
   python3 turnos.py filas
   ```

4. No cambies las predicciones que fallaron. Para cada una, escribí al lado, en un comentario que empiece con `--`, qué dijo la base y por qué.
5. Elegí una restricción y sacala en una copia, `trabajo/reglas-copia.sql`. Predecí qué filas van a entrar y comprobalo con `python3 turnos.py filas trabajo/reglas-copia.sql`. Si sacás `STRICT` de la tabla `sillon`, ¿qué cambia?
6. Corré `bash check.sh`. Mira las reglas y las filas juntas. No pide que hayas acertado las predicciones.

**Para retomar:** guardá `trabajo/filas.sql` con tus comentarios.

## 4. La misma base, otra conexión (15 min)

1. `python3 turnos.py crear` deja la base en un archivo, `trabajo/consultorio.db`. Abrilo con la consola:

   ```sh
   sqlite3 trabajo/consultorio.db
   ```

2. Escribí, de a una, mirando qué contesta cada línea:

   ```sql
   PRAGMA foreign_keys;
   PRAGMA foreign_keys = ON;
   INSERT INTO turno (paciente, sillon, dia, hora, minutos, tipo) VALUES (99, 'S2', '2027-03-04', '10:00', 20, 'control');
   .quit
   ```

3. **Antes de seguir**, predecí: si abrís la consola de nuevo y repetís ese `INSERT` sin activar nada, ¿entra? ¿Y un turno de 30 minutos del paciente 14?
4. Abrí la consola otra vez y probá los dos, empezando por `PRAGMA foreign_keys;`. Mirá la tabla con `SELECT * FROM turno;`.
5. En esa misma consola, activá las claves. ¿Desapareció el turno del paciente 99? Buscalo con `PRAGMA foreign_key_check;`, borralo con `DELETE FROM turno WHERE paciente = 99;` y volvé a buscar.
6. Escribí en dos oraciones qué le pedirías a quien hizo la página web y al que hizo el agente, y qué prueba te convencería de que lo hicieron.

Si `PRAGMA foreign_keys;` contesta 1 en una consola recién abierta, tu SQLite viene configurado de otra manera. Anotalo y en el punto 4 escribí `PRAGMA foreign_keys = OFF;` apenas abras la consola. Si se cortó a la mitad o no sabés qué quedó cargado, `python3 turnos.py crear` arma el archivo de nuevo.

**Para retomar:** guardá lo que contestó cada consola y tus dos oraciones.

## 5. Cuatro reglas más (20 min)

**Sin ayuda.** Elvira pide sumar estas reglas, sin agregar tablas ni columnas:

- **A.** Una primera visita dura siempre 60 minutos.
- **B.** Un paciente no tiene dos turnos el mismo día.
- **C.** Dos turnos del mismo sillón no se pisan. Si uno empieza a las 10:00 y dura 60 minutos, no puede haber otro a las 10:20.
- **D.** El documento anotado es de verdad el del paciente.

1. Para cada una, decidí si se puede cumplir con las restricciones de esta clase. Escribí qué hay que mirar para saber si una fila la cumple.
2. Copiá tus reglas en `trabajo/reglas-2.sql` y sumá las que se pueda. En `trabajo/filas-2.sql`, escribí una fila mala por cada una que agregaste, con su predicción.
3. Para una de las que **no** se pueden, escribí en `trabajo/filas-3.sql` una fila que la rompe y entra igual. Si ninguna fila puede mostrarlo, explicá por qué.
4. Comprobá:

   ```sh
   python3 turnos.py reglas trabajo/reglas-2.sql
   python3 turnos.py filas trabajo/reglas-2.sql trabajo/filas-2.sql
   python3 turnos.py filas trabajo/reglas-2.sql trabajo/filas-3.sql
   ```

5. Elvira pregunta: «Entonces, ¿la base ya nos cuida de los turnos mal dados?». Contestale en cinco renglones: qué cuida, qué no, y quién va a revisar lo que quedó afuera y cómo.

**Para retomar:** guardá los tres archivos y tu respuesta antes de abrir la solución.

> **Fuente:** los §§3.5 a 3.8 de [CREATE TABLE](https://www.sqlite.org/lang_createtable.html) y el §2 de [SQLite Foreign Key Support](https://www.sqlite.org/foreignkeys.html), del proyecto SQLite, de dominio público. Qué devuelve `date()`, de [Date And Time Functions](https://www.sqlite.org/lang_datefunc.html), del mismo proyecto. El caso, las reglas, las filas y el programa son propios.
