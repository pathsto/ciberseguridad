# Los fallos de acceso, contados

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, la lección de Software Carpentry y la documentación de SQLite. Sirve para buscar cómo se escribe algo, no para que te den el resultado. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 150 minutos en cinco partes: podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar».

La primera cuenta se hace **a mano**. SQL entra después, para contrastar. **Antes de correr cada consulta** escribí qué esperás ver. **Después** compará y explicá la diferencia.

Todo es ficticio: el taller, las cuentas y los registros. Trabajás con archivos en tu computadora, sin abrir ninguna conexión.

**Qué necesitás.**

- Python 3.7 o más nuevo (`python3 --version`; en Windows puede ser `py --version`).
- La consola de SQLite (`sqlite3 --version`). macOS la trae. En Debian y Ubuntu se instala con `sudo apt install sqlite3`. Para Windows está en la [página de descargas de SQLite](https://www.sqlite.org/download.html). Si no la tenés, no hace falta instalarla: mirá el primer punto de «Si algo falla».
- Una copia de este camino: `git clone https://github.com/pathsto/ciberseguridad`.

**Si algo falla:**

- Si no tenés la consola, escribí cada consulta en un archivo, por ejemplo `trabajo/prueba.sql`, y corré `python3 taller.py consulta trabajo/prueba.sql`. Muestra las mismas filas.
- Si la consola dice `unable to open database file`, no estás en la carpeta del laboratorio o falta correr `preparar`.
- Si dice `no such column`, revisá el nombre y que los textos estén entre comillas simples, como `'falla'`. Si dice `ambiguous column name`, la columna está en las dos tablas: escribí de cuál, como `intentos.cuenta`.
- Si apretás Enter y la consola no muestra filas ni un error, sino otro renglón para seguir escribiendo, falta el punto y coma del final. Escribilo y apretá Enter.
- Si tu cuenta a mano y la consulta no coinciden, no cambies ninguna de las dos todavía: buscá una fila que una cuente y la otra no.

## 1. Leer y preparar (30 min)

1. En [«Aggregation»](https://swcarpentry.github.io/sql-novice-survey/06-agg.html), en inglés, leé hasta el desafío «Averaging with NULL», incluido. Contestá:
   - El texto dice que en vez de `count(reading)` se podía usar `count(*)`. ¿De qué depende que den lo mismo?
   - ¿Por qué aparece `lake` al lado del 7, si hay lecturas de más de una persona?
   - ¿Qué se agrega para no quedarse con un nombre elegido al azar?

   Si la página no abre, seguí con lo que viste en las lecturas y anotá que este punto quedó sin hacer.
2. Prepará el laboratorio y abrí la base en modo de solo lectura:

   ```sh
   cd ciberseguridad/tramos/datos/labs/05-contar-y-resumir
   python3 taller.py preparar
   sqlite3 -readonly -box -nullvalue NULL trabajo/taller.db
   ```

3. En la consola, `.tables` muestra las tablas y `.quit` sale. Repetí el resumen de visitas por torre de la primera lectura y comprobá que da lo mismo.

En `trabajo/` hay seis archivos `.sql`, uno por pedido. Cada uno dice qué se pide y qué columnas tiene que devolver. Escribí la consulta debajo de los comentarios. Desde la consola se corre con `.read trabajo/por-cuenta.sql`.

**Para retomar:** guardá las tres respuestas.

## 2. A mano y con GROUP BY (35 min)

El sistema del taller anota cada intento de entrar en la tabla `intentos`. `cuenta` guarda lo que se escribió, exista o no esa cuenta. `equipo` queda en `NULL` si el sistema no reconoció desde dónde se probó.

1. Corré `SELECT * FROM intentos;`. Son 24 filas. Con papel, contá los que tienen `falla`:
   - por cuenta;
   - por hora de cada día, por ejemplo «14 de septiembre, de 9 a 10».

   Cada tabla tiene que sumar lo mismo. Si no, recontá antes de seguir.
2. Completá `por-cuenta.sql` y `por-hora.sql`. Corré las dos y compará fila por fila con el papel.
3. ¿Qué cuenta está en `intentos` y no aparece en `por-cuenta`? ¿Por qué no sale con un 0?
4. En la consola, corré tu consulta por hora usando solo `%H`. Antes, predecí cuántas filas da y cuánto suman. ¿La suma coincide con el total de fallos? ¿Sirve ese resumen para saber en qué momento hubo más?
5. En otra terminal, en la misma carpeta, comprobá las dos:

   ```sh
   python3 taller.py comprobar por-cuenta
   python3 taller.py comprobar por-hora
   ```

   El programa cuenta sin SQL y compara. Usa primero estos datos y después otros: si escribiste los números en lugar de una consulta que los calcula, lo vas a ver.

**Para retomar:** guardá las dos tablas a mano y las dos consultas.

## 3. Tres o más, y qué cuenta COUNT (30 min)

1. Con tu tabla a mano, buscá qué cuentas fallaron tres veces o más **en una misma hora de un mismo día**. Después completá `tres-o-mas.sql` y comprobala.
2. Los fallos de ese resultado no suman 14. Mostrá dónde están los que faltan sin usar `HAVING`.
3. Un compañero quiere una alerta con otra regla: cuentas con cuatro fallos o más en total. ¿A quién muestra? ¿A quién deja de mostrar, comparada con la tuya? Decí qué pregunta contesta cada regla.
4. Predecí `COUNT(*)`, `COUNT(equipo)` y `COUNT(DISTINCT equipo)` para la cuenta `admin` y para `deposito`, sobre todos sus intentos. Completá `equipos.sql` con todas las cuentas y comprobala.
5. Si alguien cuenta los fallos con `COUNT(equipo)`, ¿cuántos informa? ¿Qué cuenta queda en 0 y por qué eso importa en un registro de accesos?
6. De los tres fallos de `admin`, escribí una cosa que el registro muestra y dos que no.

**Para retomar:** guardá las dos consultas y las respuestas 3 y 6.

## 4. Catorce fallos que se vuelven veinte (30 min)

La tabla `permisos` tiene una fila por cada área que una cuenta puede abrir. Mirala con `SELECT * FROM permisos;`. Alguien presentó este informe de fallos por área:

```sql
SELECT area, COUNT(*) AS fallos
FROM intentos
JOIN permisos ON permisos.cuenta = intentos.cuenta
WHERE resultado = 'falla'
GROUP BY area;
```

1. Sin correrlo, calculá con tu tabla por cuenta cuántas filas quedan después de unir. Hacelo cuenta por cuenta.
2. Corré la consulta y sumá las tres áreas. Explicá la diferencia con 14 en dos partes: qué cuentas suman de más y cuál desapareció.
3. ¿Los números por área están mal? Escribí qué quiere decir el de `repuestos` y qué no se puede hacer con los tres.
4. ¿Qué total daría con `LEFT JOIN`? Predecilo y comprobalo.
5. Completá `con-areas.sql`: por cuenta, cuántos fallos y cuántas áreas puede abrir. Los fallos tienen que volver a sumar 14. Comprobala.

**Para retomar:** guardá la consulta y la explicación del punto 2.

## 5. La puerta del depósito (25 min)

Sin ayuda. Podés usar la consola y tus consultas anteriores.

La puerta del depósito se abre con tarjeta. El sistema guarda los rechazos en la tabla `rechazos`: cuando una misma tarjeta es rechazada varias veces en el mismo minuto, las junta en una sola fila, con la hora de la primera en `desde` y la cantidad en `veces`. La tabla `turnos` tiene una fila por cada turno en el que trabaja una persona.

Delfina presentó este informe:

> El 3 de octubre la puerta rechazó tarjetas 15 veces: 9 en el turno mañana y 6 en el turno tarde. Uní `rechazos` con `turnos` y lo comprobé: antes y después de unir hay 9 filas, y las dos veces suman 15. No se perdió ni se repitió nada. Propongo revisar el lector a la mañana, que es cuando más falla.

Entregá un dictamen de no más de diez renglones: qué parte del informe se sostiene, qué parte no, la evidencia de cada cosa y qué dato pedirías antes de tocar el lector. Incluí la cuenta correcta de rechazos por tarjeta en `puerta.sql`.

Al terminar, comprobá los seis archivos:

```sh
python3 taller.py comprobar
```

**Para retomar:** guardá el dictamen y las seis consultas.

---

Cuando termines, pegá tus tablas a mano, las seis consultas, lo que contestó el programa y tu dictamen. Después podés abrir la resolución de referencia.
