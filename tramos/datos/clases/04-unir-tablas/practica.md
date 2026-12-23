# Predecir, unir y controlar

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, la fuente de la parte 1 y la documentación de SQLite. Sirve para buscar cómo se escribe algo, no para que te den la predicción hecha. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 135 minutos en cinco partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar».

**Antes de correr** cada consulta, escribí cuántas filas esperás. **Después** compará y explicá la diferencia.

## 1. Seguir «Combining Data» (20 min)

Abrí [Combining Data](https://swcarpentry.github.io/sql-novice-survey/07-join.html), de Software Carpentry, en inglés. Leé desde el comienzo hasta la consulta que elige tres columnas (`Site.lat`, `Site.long` y `Visited.dated`). `Site` son los lugares donde se midió y `Visited`, las visitas a cada lugar. No hace falta correr nada.

1. La primera unión no tiene condición. ¿De qué cuenta salen sus 24 filas?
2. Con las 24 filas a la vista, tapá la segunda tabla y contá cuántas cumplen `Site.name = Visited.site`. Después comprobalo.
3. La visita 752 tiene la fecha vacía y sale igual en la unión. ¿Por qué ese `NULL` no la dejó afuera?
4. ¿Se perdió alguna visita o algún lugar? Escribí cómo lo sabés.
5. La página dice que en sus consultas `ON` y `WHERE` se pueden usar indistintamente. ¿Con qué tipo de unión de la lectura 2 deja de valer?

Si la página no abre, pasá a la parte 2 y anotá que esta quedó sin hacer: nada de lo que sigue depende de ella.

**Para retomar:** guardá las cinco respuestas.

## 2. Flechas antes que consultas (25 min)

En papel, sin computadora. Caso ficticio: es la misma agrupación de astronomía, un tiempo después. Copiá las dos tablas, una al lado de la otra. La columna `anotado` guarda el nombre que alguien escribió a mano al prestar: la vas a usar en la parte 4.

`prestamos`:

| id | equipo | socio | anotado |
| --- | --- | --- | --- |
| 101 | Reflector 130 | 21 | Lucía |
| 102 | Refractor 80 | 22 | Martín |
| 103 | Binoculares | 21 | Lucía |
| 104 | Reflector 200 | `NULL` | Iván |
| 105 | Refractor 102 | 24 | Martín |
| 106 | Montura | 29 | Saúl |
| 107 | Cámara | 23 | Olga |
| 108 | Ocular 25 mm | 21 | Lucía |
| 109 | Trípode | `NULL` | Renata |

`socios`:

| numero | nombre | barrio |
| --- | --- | --- |
| 21 | Lucía | Norte |
| 22 | Martín | Centro |
| 23 | Olga | `NULL` |
| 24 | Martín | Sur |
| 25 | Tobías | Centro |
| 26 | Renata | Norte |

1. Dibujá una flecha de cada préstamo a su socio, con la condición `p.socio = s.numero`.
2. Marcá con un círculo los préstamos sin flecha y con un cuadrado los socios sin flecha. Al lado de cada préstamo con círculo, anotá por qué no tiene.
3. Completá la columna del medio. La última queda para la parte 3.

| Consulta | Filas que predigo | Filas que dio |
| --- | --- | --- |
| Todas las parejas, sin `ON` | | |
| INNER JOIN | | |
| LEFT JOIN desde préstamos | | |
| LEFT JOIN desde socios | | |
| Solo préstamos sin socio | | |
| Solo socios sin préstamos | | |

4. Escribí qué préstamos y qué socios **no** se ven en cada una de las dos consultas con LEFT JOIN.

**Para retomar:** guardá el dibujo y la tabla con las predicciones. No los corrijas después de correr: anotá la corrección al lado.

## 3. Correrlas y explicar (35 min)

**Qué necesitás.** Python 3.8 o más nuevo, y la consola `sqlite3` si la tenés. Si no tenés el camino, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Después, desde donde lo clonaste:

```sh
cd ciberseguridad/tramos/datos/labs/04-unir-tablas
bash preparar.sh
sqlite3 --version
```

`preparar.sh` crea la carpeta `trabajo/` con tres bases y cinco archivos, uno por consulta. Cada archivo empieza con un comentario que dice lo que se pide, con las columnas en este orden:

- `1-con-socio.sql`: los préstamos que encuentran socio: `id` del préstamo, `equipo`, `nombre` del socio.
- `2-todos-los-prestamos.sql`: todos los préstamos, con o sin socio: `id`, `equipo`, `nombre` del socio.
- `3-todos-los-socios.sql`: todos los socios, con o sin préstamos: `numero`, `nombre`, `equipo`.
- `4-prestamos-sin-socio.sql`: solo los préstamos que no encuentran socio: `id`, `equipo`, la columna `socio`.
- `5-socios-sin-prestamos.sql`: solo los socios sin préstamos: `numero`, `nombre`.

**Elegí una vía** para correr y usala en toda la práctica:

- **Con la consola**, si la última orden mostró una versión 3.33 o más nueva:

  ```sh
  sqlite3 -readonly -box -nullvalue NULL trabajo/agrupacion.db < trabajo/1-con-socio.sql
  ```

- **Con Python**, si no la tenés o si usás PowerShell, donde `<` no funciona:

  ```sh
  python3 uniones.py correr trabajo/agrupacion.db trabajo/1-con-socio.sql
  ```

Las dos muestran las mismas filas y abren la base solo para leer. La vía de Python además las cuenta.

**Si algo falla, no sigas con el paso siguiente:**

- `command not found` o parecido: seguí con la vía de Python. Si falta Python, instalalo desde los paquetes de tu sistema o desde python.org. En Windows puede llamarse `py`, y `py uniones.py preparar` y `py uniones.py comprobar` reemplazan a los dos scripts de Bash.
- La consola no muestra nada: el archivo todavía no tiene una consulta, o la consulta no devuelve filas. Si esperabas filas, abrilo y fijate que lo hayas guardado.
- `syntax error`: SQLite dice cerca de qué palabra. Buscá una coma de más, o un `WHERE` escrito antes del `ON`.
- `no such column`: revisá el nombre y la letra que va antes del punto.
- `unable to open database file`: estás en otra carpeta o no corriste `preparar.sh`.
- Querés empezar de nuevo: mové `trabajo/` a otro lugar y corré `preparar.sh` otra vez.

1. En `trabajo/1-con-socio.sql`, debajo del comentario, escribí el INNER JOIN. Correlo, contá las filas y anotá el número en tu tabla de la parte 2.
2. Hacé lo mismo con los otros cuatro archivos. El orden de las filas puede ser distinto del de tu papel: sin `ORDER BY`, SQLite no promete ninguno. Para la fila «Todas las parejas», escribí la unión sin `ON` en un archivo nuevo dentro de `trabajo/` y correla también.
3. Escribí qué esperás que diga `bash check.sh` y correlo. Prueba tus cinco consultas con estas tablas y con otras parecidas que inventa en cada corrida. Si una dice `MAL`, la cantidad de filas que faltan y que sobran te orienta sobre dónde mirar en tu dibujo.
4. Explicá con el dibujo, en una frase cada una, estas tres diferencias: entre el INNER JOIN y el LEFT JOIN desde préstamos, entre el INNER JOIN y el LEFT JOIN desde socios, y entre los dos LEFT JOIN.
5. En una copia de tu archivo 4, cambiá la columna del `WHERE` por `s.barrio`. Predecí qué cambia, correlo y explicá de dónde sale la fila de más.

**Para retomar:** guardá la tabla completa, la salida de `check.sh` y las explicaciones.

## 4. Unir por la columna equivocada (25 min)

Alguien de la agrupación prefiere unir por el nombre anotado, «porque el número a veces falta». La consulta está en `por-nombre.sql`.

1. Volvé al papel y dibujá las flechas nuevas, con la condición `p.anotado = s.nombre`. Predecí cuántas filas da el INNER JOIN y qué préstamos salen más de una vez.
2. Corré `por-nombre.sql` sobre `trabajo/agrupacion.db`. Compará.
3. Quien la escribió dice: «Hay nueve préstamos y salen nueve filas. Está completo». Escribí y corré la consulta que muestra los préstamos que **no** encontraron socio por el nombre, en un archivo nuevo dentro de `trabajo/`. Hacé la cuenta de control de las dos uniones y completá:

| Unión | Con socio | Sin socio | Suma | Préstamos | ¿Cierra? |
| --- | --- | --- | --- | --- | --- |
| Por número | | | | | |
| Por nombre | | | | | |

4. Para que cierre, alguien propone `SELECT DISTINCT p.id, p.equipo, s.nombre` con la misma unión por nombre. Predecí cuántas filas da, correlo y rehacé la cuenta. ¿Quedó arreglado? Mirando solo ese resultado, ¿podés decir a quién reclamarle el equipo del préstamo 102?
5. El préstamo 109 no tiene número de socio y por el nombre encuentra a Renata. ¿Qué harías con ese dato antes de cargarle el préstamo?

**Para retomar:** guardá las dos cuentas de control y tu respuesta al punto 4.

## 5. El informe de accesos (30 min)

**Sin ayuda** y sin correr nada hasta el final. Caso ficticio.

Una fábrica de velas controla sus hornos desde un panel. La tabla `accesos` guarda quién entró un día:

| id | hora | cuenta |
| --- | --- | --- |
| 1 | 08:02 | pilar |
| 2 | 08:15 | mesa |
| 3 | 09:40 | soporte |
| 4 | 10:05 | dario |
| 5 | 13:20 | pilar |
| 6 | 22:47 | prueba |
| 7 | 23:10 | mesa |

La tabla `responsables` dice a qué persona corresponde cada cuenta:

| cuenta | persona |
| --- | --- |
| pilar | Pilar |
| dario | Darío |
| mesa | Elena |
| mesa | Gustavo |
| archivo | Noemí |

Alguien corrió esta consulta y escribió el informe que sigue:

```sql
SELECT a.id, a.hora, a.cuenta, r.persona
FROM accesos AS a
JOIN responsables AS r ON a.cuenta = r.cuenta;
```

> 1. Hubo 7 accesos y el resultado tiene 7 filas: están todos.
> 2. Ninguna fila quedó sin persona, así que no entró ninguna cuenta desconocida.
> 3. A las 23:10 entraron Elena y Gustavo.
> 4. La cuenta `archivo` no aparece: nadie la usa y se puede borrar.

Entregá:

- las filas que da esa consulta, escritas a mano;
- un dictamen de cada punto: qué sostiene la evidencia y qué no;
- la cuenta de control, y qué te dice sobre estas tablas;
- si las filas repetidas se arreglan uniendo por otra columna, como en la parte 4, y por qué;
- las consultas que harían falta para que el informe no esconda nada, con las filas que esperás de cada una;
- qué habría que averiguar fuera de la base, y sobre qué acceso empezarías.

Recién entonces escribí tus consultas en archivos nuevos dentro de `trabajo/` y correlas sobre `trabajo/accesos.db`. `check.sh` no revisa esta parte: compará con tus filas escritas a mano y después con la solución.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

> **Fuente:** la parte 1 sigue [Combining Data](https://swcarpentry.github.io/sql-novice-survey/07-join.html), de Software Carpentry, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: preguntas propias. Las opciones de la consola, de [Command Line Shell For SQLite](https://www.sqlite.org/cli.html), documentación de SQLite, dominio público. Los casos, las tablas y el programa son propios.
