# La prioridad de cada arreglo

La práctica suma 175 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso es ficticio: una cooperativa de vivienda anota en una aplicación los **arreglos** que hay que hacer, es decir, las reparaciones. Ya hay cientos. Ahora quiere saber cuáles van primero, y decidió esto:

- cada arreglo tiene una prioridad: `alta`, `normal` o `baja`, y nunca queda vacía;
- los que ya están cargados quedan en `normal`;
- uno que se cargue sin decir la prioridad queda también en `normal`.

Hace falta Python 3.10 o posterior. SQLite viene con Python. La parte 4 usa además Flask, que se instala una vez por Internet; si no podés, están las **salidas guardadas** del final. Escribí igual tus predicciones antes de mirarlas, y anotá «leído», no «ejecutado». Los comandos dicen `python3`; en Windows, escribí `py`.

**Si algo falla,** no sigas con el paso siguiente. Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Los datos son inventados: si la base queda en mal estado, borrá `arreglos.db` y las copias, y repetí desde la parte 2, paso 1. Con datos de verdad, eso no se hace.

## 1. Leer y preparar (30 min)

1. Leé «ALTER TABLE ADD COLUMN» en [ALTER TABLE](https://www.sqlite.org/lang_altertable.html), en inglés: no hay edición en español. Copiá la frase que dice qué hace falta si la columna es `NOT NULL`.
2. En la misma página, leé los pasos numerados de «Making Other Kinds Of Table Schema Changes», hasta donde confirma la transacción. A mitad de camino hay dos tablas con los mismos datos. ¿Qué evita la transacción?
3. Decidí cuáles de estos cambios se pueden hacer con un solo `ADD COLUMN` en una tabla con filas, y qué línea de la página lo dice:
   - a. sumar `telefono`, que puede faltar;
   - b. sumar `codigo` con `UNIQUE`, para que no se repita;
   - c. que `estado` acepte también `en_espera`;
   - d. sumar `visto_en` con `DEFAULT CURRENT_TIMESTAMP`.
4. Leé `user_version` en [PRAGMA](https://www.sqlite.org/pragma.html#pragma_user_version), también en inglés. ¿Qué hace SQLite con ese número?
5. Conseguí el laboratorio. `git clone --depth 1 https://github.com/pathsto/ciberseguridad` trae el repositorio; si no tenés Git, bajá [el .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip). Entrá en `tramos/desarrollo-web/labs/15-cambiar-la-base`, armá tu copia y entrá en ella:

   ```sh
   python3 laboratorio.py preparar
   cd trabajo
   ```

   **Desde acá, todo se corre en `trabajo`.**

**Para retomar:** guardá tus respuestas.

## 2. Predecir y escribir la migración (35 min)

1. Creá la base de práctica y mirá cuántos arreglos tiene. `consultar.py` corre lo que le pidas sobre una **copia en memoria**, así que nada de lo que pruebes con él cambia el archivo:

   ```sh
   python3 crear.py arreglos.db
   python3 consultar.py arreglos.db "SELECT count(*) FROM arreglos" "PRAGMA user_version"
   ```

2. Abrí `cuentas.txt`. **Antes de seguir**, completá «previsto» en las cuentas 1 a 6. La 7 y la 8 van en la parte 5. Desde que pruebes una cuenta, no cambies su «previsto».
3. **Predecí** qué pasa con cada uno de estos tres pedidos y después corrélos. El último empieza por vaciar la tabla, en la memoria:

   ```sh
   python3 consultar.py arreglos.db "ALTER TABLE arreglos ADD COLUMN prioridad TEXT" "SELECT prioridad, count(*) FROM arreglos GROUP BY prioridad"
   python3 consultar.py arreglos.db "ALTER TABLE arreglos ADD COLUMN prioridad TEXT NOT NULL"
   python3 consultar.py arreglos.db "DELETE FROM arreglos" "ALTER TABLE arreglos ADD COLUMN prioridad TEXT NOT NULL"
   ```

   ¿Qué diferencia hay entre el segundo y el tercero? ¿Qué le dirías a quien prueba sus migraciones en una base recién creada?
4. Escribí la instrucción `ALTER TABLE` que cumple lo que decidió la cooperativa y probala con `consultar.py`. En `esquema.sql`, la columna `estado` ya tiene una regla parecida: mirá su `CHECK`. En el mismo pedido, sumá un `UPDATE` que ponga `'urgente'` en un arreglo: la base lo tiene que rechazar.
5. Abrí `migrar.py`. Trae hechas `leer_version` y `copiar`, y falta `migrar`. Escribila siguiendo los tres comentarios y sacá el `raise NotImplementedError`. Si un cambio falla, el programa tiene que volver atrás y terminar con error, por ejemplo con `raise`. Todavía no la corras, y no cambies `copiar`: su problema aparece en la parte 3.

**Para retomar:** guardá `migrar.py` y `cuentas.txt`.

## 3. Cortar, reintentar y repetir (25 min)

1. `cortar.py` corre tu migración y mata el proceso a la mitad: deja pasar el primero de los dos cambios y corta justo antes del segundo. Corrélo sobre la base sin migrar:

   ```sh
   python3 cortar.py arreglos.db
   ```

2. Mirá qué quedó y completá «observado» en las cuentas 1, 2 y 3:

   ```sh
   python3 consultar.py arreglos.db "SELECT count(*) FROM arreglos" "SELECT name FROM pragma_table_info('arreglos')" "PRAGMA user_version"
   ```

   Si quedó la columna, tus dos cambios no están en la misma transacción. Corregí `migrar.py`, borrá `arreglos.db` y la copia, creá la base otra vez y repetí el corte.

   Puede quedar también un `arreglos.db-journal`: es lo que SQLite usa para deshacer. No lo borres; lo limpia SQLite cuando la base se vuelve a cambiar.
3. **Predecí** qué va a pasar y corré la migración completa:

   ```sh
   python3 migrar.py arreglos.db
   ```

   Se frena. Leé la última línea del error y comprobá con `consultar.py` que la base sigue igual. ¿Por qué falló, si el corte no dejó nada a medias?
4. Cambiá `copiar` para que cada intento use un nombre nuevo, también si pasa un solo segundo entre uno y otro. No borres la copia anterior desde el programa. Corré la migración otra vez y completá las cuentas 4 y 5:

   ```sh
   python3 migrar.py arreglos.db
   python3 consultar.py arreglos.db "SELECT count(*) FROM arreglos" "SELECT prioridad, count(*) FROM arreglos GROUP BY prioridad" "PRAGMA user_version"
   ```

5. Contá los archivos `.db`. Corré `migrar.py` una vez más, contalos de nuevo y completá la cuenta 6.

**Para retomar:** guardá la carpeta entera. Hacen falta la base migrada y las dos copias.

## 4. El código viejo y el nuevo (35 min)

1. Compará `app_vieja.py` con `app_nueva.py` y anotá las diferencias. Son dos versiones recortadas de la aplicación, con dos rutas: `GET /arreglos` muestra la lista y `POST /arreglos` carga uno y responde 303. Están hechas para esta prueba, sin cuentas ni permisos: no las pongas en marcha para otras personas.
2. **Predecí** en esta tabla el código de cada respuesta y qué prioridad queda guardada. Un error del programa se ve como 500:

   | Código | Base | `GET /arreglos` | `POST /arreglos` | Prioridad guardada |
   | --- | --- | --- | --- | --- |
   | viejo | vieja | | | |
   | viejo | nueva | | | |
   | nuevo | vieja | | | |
   | nuevo | nueva | | | |

3. Creá un **entorno virtual**, una carpeta con su propio Python y sus paquetes, activalo e instalá Flask 3.1.3 con las versiones y los hashes de `requirements.txt`. En Linux y macOS:

   ```sh
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -r requirements.txt
   ```

   En Windows, las dos primeras líneas son `py -m venv .venv` y `.venv\Scripts\activate`.
4. `probar_codigo.py` hace esos ocho pedidos directamente a la aplicación, sin levantar un servidor, y trabaja sobre copias. Primero va la base vieja, que es una de tus copias, y después la migrada:

   ```sh
   python probar_codigo.py antes-de-1.db arreglos.db
   ```

   Compará con tu tabla. Para cada 500, anotá qué dice el error.
5. ¿Qué parte del `INSERT` de `app_vieja.py` hace que siga funcionando con la base nueva? Escribí una versión de ese `INSERT` que se rompería.
6. La cooperativa va a hacer el cambio un domingo. Escribí **los pasos en orden**: cerrar, migrar, comprobar, poner el código nuevo. Al lado de cada uno, qué pasaría si se hiciera antes o después de su lugar.

**Para retomar:** guardá la tabla y los pasos.

## 5. El camino de vuelta (25 min)

1. Pasaron unos días. Abrí `despues.py`: hace lo que habría hecho la gente con el código nuevo. **Predecí** las cuentas 7 y 8. Después corrélo una vez:

   ```sh
   python3 despues.py arreglos.db
   ```

2. Tenés dos copias. ¿Cuál usarías para volver, y por qué? En esta práctica las dos dicen lo mismo; decí en qué caso no.
3. Compará la base con la copia que elegiste. Con `--copia`, `consultar.py` abre las dos, y a la segunda se la nombra `copia.arreglos`. Los arreglos que no están en la copia:

   ```sh
   python3 consultar.py arreglos.db --copia NOMBRE-DE-LA-COPIA.db "SELECT id, titulo FROM arreglos WHERE id NOT IN (SELECT id FROM copia.arreglos)"
   ```

4. Escribí vos la segunda consulta: los arreglos que están en las dos y tienen **otro estado**. Completá las cuentas 7 y 8.
5. ¿Qué más se perdería, que ninguna de las dos consultas muestra?
6. Ensayá la vuelta sin tocar `arreglos.db`: pasá la copia a un archivo nuevo, `vuelta.db`, con `cp` (en Windows, `copy`). Con `consultar.py`, pedile `PRAGMA integrity_check`, la versión y la cuenta de filas. ¿Qué código tiene que usar esa base? Mirá tu tabla de la parte 4.
7. Escribí tu **plan de vuelta** en cinco o seis renglones. Tiene que decir:
   - en qué caso alcanza con volver al código viejo, y qué se pierde;
   - en qué caso volverías a la copia, a cuál, en qué archivo, y qué se pierde, con números;
   - qué hacés con la base migrada;
   - hasta cuándo sirve el plan.
8. **Antes de revisar**, anotá qué parte te da más dudas. Después corré, sin salir de `trabajo`:

   ```sh
   python3 ../laboratorio.py revisar
   ```

   No usa tus bases: crea otras, corta tu migración, la reintenta y la repite. Haber previsto mal no es un error. Tu orden y tu plan no los mira.

**Para retomar:** guardá `migrar.py`, `cuentas.txt` y el plan.

## 6. La encuadernación (25 min)

En papel, sin ayuda. Caso ficticio: el código se escribió para la clase.

Un taller de encuadernación lleva sus trabajos en una base que está en la versión 3 y tiene 120 filas:

```sql
CREATE TABLE trabajos (
  id           INTEGER PRIMARY KEY,
  titulo       TEXT NOT NULL,
  paginas      INTEGER NOT NULL,
  entregar_el  TEXT NOT NULL
);
```

Rufina escribió la migración 4, para anotar la tapa de cada trabajo:

```python
def migrar(ruta):
    con = sqlite3.connect(ruta)
    if con.execute("PRAGMA user_version").fetchone()[0] >= 4:
        return
    momento = datetime.now().strftime("%Y%m%d-%H%M%S")
    con.execute("VACUUM INTO ?", (str(Path(ruta).with_name(f"antes-de-4-{momento}.db")),))
    with con:
        con.execute("ALTER TABLE trabajos ADD COLUMN tapa TEXT NOT NULL DEFAULT 'sin elegir'")
        con.execute("PRAGMA user_version = 4")
```

En esa computadora, el módulo `sqlite3` abre una transacción por su cuenta solo antes de `INSERT`, `UPDATE`, `DELETE` o `REPLACE`.

El programa que se usa hoy, el viejo, hace dos cosas:

```python
con.execute("SELECT id, titulo, paginas, entregar_el FROM trabajos ORDER BY entregar_el, id")
con.execute("INSERT INTO trabajos VALUES (NULL, ?, ?, ?)", (titulo, paginas, entregar_el))
```

El programa nuevo hace lo mismo con la tapa y nombra todas las columnas. Rufina escribió seis frases:

1. «Si el proceso muere entre el `ALTER` y el `PRAGMA`, la base queda como antes: están dentro del `with con`.»
2. «Después de un corte ahí, alcanza con correr la migración otra vez.»
3. «Los 120 trabajos van a decir `sin elegir`, y ninguno va a quedar en `NULL`.»
4. «El programa viejo puede seguir mostrando la lista con la base migrada.»
5. «El programa viejo puede seguir cargando trabajos con la base migrada.»
6. «Si la migración terminó bien, correrla de nuevo no deja otra copia.»

Entregá:

- cada frase, cierta o falsa, con la línea que lo decide; si es falsa, qué se vería;
- los cambios que harías en la migración y en el programa viejo: escribí solo las líneas que cambian y dónde van;
- el orden de los pasos para hacer el cambio, y qué lo hace distinto del de los arreglos;
- esta decisión: migraron el martes, ya con todo corregido, y el jueves hay 9 trabajos más. La página nueva muestra las tapas cortadas, y en la base están bien. ¿Volvés a la copia?

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido por su `probar.sh` el 26 de diciembre de 2026 en Ubuntu 24.04, con la migración de la solución. Miralas recién después de predecir. En las copias, la fecha y la hora van a ser otras.

**A. La base de práctica** (parte 2, paso 1):

```text
personas: 4, arreglos: 300, user_version: 0
```

```text
sql> SELECT count(*) FROM arreglos
count(*)
300
sql> PRAGMA user_version
user_version
0
```

**B. Los tres pedidos** (parte 2, paso 3). El último no contestó nada: terminó bien.

```text
sql> ALTER TABLE arreglos ADD COLUMN prioridad TEXT
sql> SELECT prioridad, count(*) FROM arreglos GROUP BY prioridad
prioridad | count(*)
NULL | 300
```

```text
sql> ALTER TABLE arreglos ADD COLUMN prioridad TEXT NOT NULL
error: Cannot add a NOT NULL column with default value NULL
```

```text
sql> DELETE FROM arreglos
sql> ALTER TABLE arreglos ADD COLUMN prioridad TEXT NOT NULL
```

**C. El corte y lo que quedó** (parte 3, pasos 1 y 2):

```text
Copia: antes-de-1.db
Corte, justo antes de / Cut, right before: PRAGMA user_version = 1
```

```text
sql> SELECT count(*) FROM arreglos
count(*)
300
sql> SELECT name FROM pragma_table_info('arreglos')
name
id
titulo
detalle
sector
estado
creado_por
creado_en
clave_operacion
sql> PRAGMA user_version
user_version
0
```

**D. El reintento con el mismo nombre de copia** (parte 3, paso 3). Es la última línea del error:

```text
sqlite3.OperationalError: output file already exists
```

**E. Con otro nombre** (parte 3, paso 4):

```text
Copia: antes-de-1-20261226-185653.db
Migrada a la versión 1
```

```text
sql> SELECT count(*) FROM arreglos
count(*)
300
sql> SELECT prioridad, count(*) FROM arreglos GROUP BY prioridad
prioridad | count(*)
normal | 300
sql> PRAGMA user_version
user_version
1
```

**F. Una vez más** (parte 3, paso 5). Había tres archivos `.db` y siguió habiendo tres:

```text
Nada que hacer: la base ya está en la versión 1
```

**G. Los dos códigos con las dos bases** (parte 4, paso 4):

```text
código / code: viejo / old | base / database: vieja / old
  GET /arreglos: 200 | POST /arreglos: 303 | prioridad guardada / stored priority: sin columna / no column
código / code: viejo / old | base / database: nueva / new
  GET /arreglos: 200 | POST /arreglos: 303 | prioridad guardada / stored priority: normal
código / code: nuevo / new | base / database: vieja / old
  GET /arreglos: 500 | POST /arreglos: 500 | prioridad guardada / stored priority: nada / nothing
  error: no such column: prioridad
  error: table arreglos has no column named prioridad
código / code: nuevo / new | base / database: nueva / new
  GET /arreglos: 200 | POST /arreglos: 303 | prioridad guardada / stored priority: alta
```

**H. Los días siguientes y lo que no está en la copia** (parte 5, pasos 1 y 3):

```text
Listo. / Done.
```

```text
sql> SELECT id, titulo FROM arreglos WHERE id NOT IN (SELECT id FROM copia.arreglos)
id | titulo
301 | Caño roto
302 | Timbre mudo
303 | Enchufe suelto
304 | Pintura saltada
305 | Portón trabado
```

La segunda consulta la escribís vos, y su salida está en la solución. Si no podés correrla, buscala en `despues.py`: ahí se ve qué dos arreglos cambian de estado.

> **Fuente:** [ALTER TABLE](https://www.sqlite.org/lang_altertable.html) y [PRAGMA](https://www.sqlite.org/pragma.html), del proyecto SQLite, de dominio público, se enlazan y se leen en la parte 1. Los entornos virtuales, del [tutorial de Python](https://docs.python.org/es/3/tutorial/venv.html), que solo se enlaza. Pedirle una página a la aplicación sin levantar un servidor, de [Testing Flask Applications](https://flask.palletsprojects.com/en/stable/testing/), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). El laboratorio y los casos son propios.
