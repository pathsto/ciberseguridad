# Copiar, romper y restaurar

**Ayuda permitida: documentación** en las partes 1 a 3 y 5 a 7: los textos de la clase, las dos fuentes que se leen y los manuales de SQLite y PostgreSQL. Sirve para buscar cómo se escribe algo, no para que te den la predicción hecha. En la parte 4, **sin ayuda**. Todo es gratis y sin cuenta.

Son 196 minutos en dos tramos, pensados para días distintos:

- **Tramo 1, SQLite** (partes 1 a 4, 92 minutos). Se hace completo en cualquier computadora.
- **Tramo 2, PostgreSQL** (partes 5 a 7, 104 minutos). Va en una máquina virtual tuya con Debian. Si no la tenés, al final dice qué hacer.

**Antes de correr** cada cosa, escribí qué esperás ver. **Después** compará y explicá la diferencia.

## 1. Leer cómo se arruina una copia (12 min)

Abrí [How To Corrupt An SQLite Database File](https://www.sqlite.org/howtocorrupt.html), en inglés, y leé el §1.2 y la lista del §1.4. *Rollback journal* es el archivo `-journal` y *live database*, una base en uso.

1. ¿Qué puede contener una copia hecha en medio de una transacción? Escribilo con tus palabras.
2. Nombrá las formas seguras que da. ¿Con qué condición es seguro también copiar el archivo a secas?
3. ¿Cuándo dice que hay que copiar también el archivo `-journal` o `-wal`?
4. ¿Qué acción de la lista del §1.4 hace alguien que corre `cp club.db copia.db` durante una escritura?

Si la página no abre, seguí con la parte 2 y anotá que esta quedó pendiente.

**Para retomar:** guardá las cuatro respuestas.

## 2. Tres momentos de una escritura (30 min)

Caso ficticio. Un orquideario anota sus 600 plantas y sus floraciones. Cada tanto abona **todas** en una ronda, y el programa anota el número de ronda en las 600 dentro de una sola transacción. Todas están en la ronda 7 y hoy toca la 8. Regla de la casa: si la base está bien, todas las plantas tienen la misma ronda.

**Qué necesitás.** Python 3.8 o más nuevo y, si la tenés, la consola `sqlite3` 3.27 o más nueva. Si no tenés el camino, corré `git clone https://github.com/pathsto/ciberseguridad.git`. Abrí **dos terminales** y, en las dos, entrá en la carpeta del laboratorio:

```sh
cd ciberseguridad/tramos/datos/labs/14-copias-que-se-restauran
```

En la primera, prepará las bases y arrancá el programa del orquideario:

```sh
bash preparar.sh
python3 orquideas.py usar
```

El programa se detiene en tres momentos y espera Enter. Mientras espera, trabajás en la **segunda** terminal.

**Elegí una vía** para hablar con las bases y usala siempre. Con la consola:

```sh
sqlite3 trabajo/orquideario.db "VACUUM INTO 'trabajo/copia-1.db'"
sqlite3 -readonly -list trabajo/copia-1.db < mirar.sql
```

O con Python, si no la tenés:

```sh
python3 orquideas.py correr trabajo/orquideario.db "VACUUM INTO 'trabajo/copia-1.db'"
python3 orquideas.py correr trabajo/copia-1.db mirar.sql
```

`mirar.sql` corre `integrity_check`, cuenta las filas de cada tabla y dice cuántas plantas hay en cada ronda.

1. Copiá esta tabla y completá la segunda columna **antes** de tocar nada:

| Copia | Qué rondas espero | Qué rondas dio | ¿Ese estado existió para la base? |
| --- | --- | --- | --- |
| Momento 1, con `cp` | | | |
| Momento 1, con `VACUUM INTO` | | | |
| Momento 2, con `cp` | | | |
| Momento 2, con `VACUUM INTO` | | | |
| Momento 3, con `cp` | | | |

2. **Momento 1.** Hacé las dos copias: `cp trabajo/orquideario.db trabajo/cp-1.db` y `VACUUM INTO 'trabajo/copia-1.db'`. Recién entonces, Enter en la primera terminal.
3. **Momento 2.** Corré `ls -l trabajo` y buscá el archivo que no hiciste vos ni `preparar.sh`. Copiá con `cp` a `trabajo/cp-2.db` y probá `VACUUM INTO 'trabajo/copia-2.db'`. Anotá qué contestó y si quedó un archivo. Enter.
4. **Momento 3.** Copiá con `cp` a `trabajo/cp-3.db`. Enter, y dejá que el programa termine: después de la ronda hace otros cambios.
5. Corré `mirar.sql` sobre cada copia y completá la tabla.
6. Contestá:
   - ¿Qué líneas de la salida de `cp-2.db` se ven normales? ¿Cuál la delata, y qué hay que saber del orquideario para darse cuenta?
   - `cp-1.db` salió bien. ¿Prueba que se puede copiar con `cp` mientras el programa trabaja?
   - ¿Qué habría pasado con un script que, si `VACUUM INTO` falla, usa `cp`?

**Si algo falla, no sigas con el paso siguiente:**

- `command not found` con `sqlite3`: usá la vía de Python.
- `near "INTO": syntax error`: tu SQLite es anterior a la 3.27. Probá con la otra vía.
- `output file already exists`: esa copia ya está hecha. Elegí otro nombre; no borres la anterior sin mirarla.
- `cp-2.db` da una sola ronda: fijate si copiaste mientras la pantalla decía «Momento 2». Si fue así, tu versión de SQLite escribió de otra manera: anotalo y usá para el punto 6 la salida que está en la solución.
- Se te pasó un momento: cortá el programa con Ctrl+C, mové `trabajo/` a otro lugar y empezá con `bash preparar.sh`.

**Para retomar:** guardá la tabla y no borres `trabajo/`.

## 3. Restaurar y contar lo que falta (25 min)

Hacé de cuenta que hay que volver a `copia-1.db`.

1. **Quién la puede leer.** Corré `ls -l trabajo` y compará los permisos de `orquideario.db` y `copia-1.db`. ¿Quién puede abrir la copia y no la original? Dejala igual con `chmod 600 trabajo/copia-1.db`. Para que los archivos nuevos de una terminal nazcan cerrados, corré antes `umask 077`. En Windows sin WSL, salteá este punto.
2. **Restaurar en una base nueva.** `cp trabajo/copia-1.db trabajo/restaurada.db`. ¿Por qué acá `cp` sí es seguro?
3. **Las reglas.** Leé `crear.sql`. Predecí qué pasa con cada fila mala y probalas en `restaurada.db`, nunca en la original:

   ```sql
   INSERT INTO plantas VALUES (700, 'Miltonia', 'oeste', 7);
   PRAGMA foreign_keys = ON; INSERT INTO floraciones VALUES (70, 9999, '2026-10-01');
   ```

   `PRAGMA foreign_keys = ON` hace falta en cada conexión: SQLite no controla las claves foráneas (que la planta exista) si no se le pide.
4. **Lo que se perdería.** Corré `mirar.sql` en `restaurada.db` y en `orquideario.db`. ¿Qué cantidades cambiaron y cuál quedó igual? Escribí si podés afirmar que esa tabla no cambió.
5. Ahora compará el contenido. Con la consola, guardá cada tabla de cada base en un archivo y comparalos con `diff`:

   ```sh
   sqlite3 -readonly -list trabajo/restaurada.db "SELECT * FROM floraciones ORDER BY id" > trabajo/antes.txt
   sqlite3 -readonly -list trabajo/orquideario.db "SELECT * FROM floraciones ORDER BY id" > trabajo/ahora.txt
   diff trabajo/antes.txt trabajo/ahora.txt
   ```

   Las líneas con `<` están solo en la copia y las que llevan `>`, solo en la base de hoy. Hacé lo mismo con `plantas`. Escribí la lista completa de lo que pasaría si `restaurada.db` reemplazara a la original. Incluí lo que **volvería**, no solo lo que se perdería.
6. Escribí qué esperás de `bash check.sh` y correlo. Revisa `copia-1.db`, `restaurada.db` y que la original siga como la dejó el programa. Si dice `MAL`, al lado está el motivo.

**Para retomar:** guardá la lista del punto 5 y la salida de `check.sh`.

## 4. La sidrería (25 min)

**Sin ayuda.** Caso ficticio. Una sidrería guarda en una base de SQLite tres tablas: `tanques` (`id`, `litros`), `barricas` (`id`, `manzana`, `litros`) y `mediciones` (`id`, `barrica`, `densidad`). Esto es lo que se sabe:

- Desde el lunes no entró ni salió sidra: entre tanques y barricas hay **6000 litros**.
- El martes a la noche se pasaron 800 litros del tanque 1 a las barricas 1 a 8. El programa lo anotó en una sola transacción.
- El miércoles a las 10, alguien corrió un `UPDATE` para corregir la variedad de manzana de la barrica 14 y se olvidó del `WHERE`. La base no dio ningún error: quedaron todas las barricas con la misma. Lo notaron hoy, jueves.
- Todos los días se agregan mediciones, con `id` creciente. Nunca se borran ni se corrigen.

En `trabajo/sidreria/` están la base de hoy y tres copias:

| Archivo | Cuándo y cómo |
| --- | --- |
| `lunes.db` | Lunes a las 22, con `VACUUM INTO` |
| `martes.db` | Martes a las 22, con `cp` y el programa abierto |
| `miercoles.db` | Miércoles a las 22, con `VACUUM INTO` |
| `hoy.db` | La que está en uso |

Hay que recuperar la variedad de cada barrica. Con consultas tuyas, sin cambiar ninguno de los cuatro archivos, entregá:

- un dictamen de cada copia: para qué sirve, para qué no y qué salida lo muestra;
- cuál restaurarías y dónde;
- qué se perdería, con cantidades, si esa copia reemplazara entera a `hoy.db`;
- una reparación que pierda menos, explicada con palabras;
- qué queda sin probar.

Para sumar una columna se usa `SELECT SUM(litros) FROM tanques;`, y para ver los valores distintos, `SELECT DISTINCT manzana FROM barricas;`. `check.sh` no revisa esta parte: compará con la solución cuando tengas tu dictamen escrito.

**Para retomar:** acá termina el tramo 1. Guardá el dictamen, la lista de la parte 3 y la tabla de la parte 2. El tramo 2 no usa estos archivos: podés empezarlo otro día.

## 5. Dos servidores de práctica (54 min)

Abrí el [§25.1, SQL Dump](https://www.postgresql.org/docs/17/backup-dump.html), en inglés. Leé la introducción, el §25.1.1 y el §25.1.2. *Dump* es la copia que escribe `pg_dump`.

1. ¿Qué tiene que existir antes de restaurar, y qué pasa si no está?
2. ¿Qué hace `psql` después de un error? Anotá las dos formas de cambiarlo y en qué estado deja la base cada una.
3. ¿Qué guarda `pg_dumpall` que `pg_dump` no?

Ahora, en tu máquina virtual y con tu cuenta común. El segundo comando entra a la carpeta de la clase. Si esa carpeta no está, corré `git pull` dentro de `ciberseguridad`, o cloná el repositorio como en la parte 2.

```sh
sudo apt install postgresql
cd ciberseguridad/tramos/datos/labs/14-copias-que-se-restauran
bash postgres/servidor.sh iniciar
. trabajo/pg/entorno
umask 077
```

El script arma dos servidores tuyos: `origen`, con el orquideario ya cargado en PostgreSQL, y `nuevo`, vacío, que hace de máquina recién instalada. No abren puertos: se llega a ellos por una carpeta que solo abre tu cuenta. Por eso dejan entrar con cualquier rol sin contraseña, algo que nunca harías en un servidor real. No usan el que instala Debian.

`. trabajo/pg/entorno` define dónde está cada uno, `$ORIGEN` y `$NUEVO`, y hace que entres como `postgres`, el rol administrador. Repetilo junto con `umask 077` en cada terminal que abras.

4. Mirá las tablas, sus dueños y sus permisos:

   ```sh
   psql -X -h "$ORIGEN" -d orquideario -c "\dt" -c "\dp"
   ```

   En la columna de permisos, `orq_app=arw/orq_duenio` se lee «a `orq_app`, `orq_duenio` le dio estos». Cada letra es un permiso: `r` leer, `a` agregar, `w` modificar, `d` borrar. Armá una tabla con qué puede hacer cada rol sobre cada tabla de datos.

**Si algo falla:**

- `No encuentro PostgreSQL`: revisá si `apt` terminó bien.
- Tu cuenta no puede usar `sudo`: instalá el paquete desde una terminal de root abierta con `su -`. Lo demás va con tu cuenta.
- `No arrancó`: leé el archivo de registro que nombra el mensaje.
- `connection to server on socket … failed`: falta cargar el entorno en esa terminal, o el servidor está parado. Corré `iniciar` otra vez, y después el entorno.

**Quitar un permiso y saber qué cambia.** Esto va en papel. En PostgreSQL, un rol no puede nada sobre una tabla ajena hasta que alguien se lo da. `GRANT` da y `REVOKE` quita. Cada intento devuelve un código: `00000` si anduvo, `42501` si faltó permiso.

Caso ficticio resuelto. Un herbario tiene la tabla `fichas` (`id`, `especie`, `lugar`, `revision`) y la vista `fichas_publicas`, que muestra solo `id` y `especie`. Una **vista** es una consulta guardada que se lee como una tabla. Las dos son de la jefa. `\dp` muestra esto de `fichas`:

```text
jefa=arwdDxtm/jefa
carga=arw/jefa
consulta=r/jefa
=r/jefa
```

La última línea no tiene nombre: es `PUBLIC`, o sea **todos los roles**. En la línea de la dueña, las letras que siguen a la `d` son otros permisos, que acá no usás. El plan dice:

- `carga` lee, agrega fichas con número, especie y lugar, y corrige solo el lugar. La revisión la marca la jefa.
- `consulta` lee la vista y nada más. Ya tiene permiso sobre ella.

Alguien propone cuatro cambios sueltos. Para cada uno: qué deja de andar y qué sigue.

| Cambio | Deja de andar | Sigue andando |
| --- | --- | --- |
| `REVOKE UPDATE ON fichas FROM carga` | Corregir cualquier columna, también el lugar | Leer y agregar. Puede agregar una ficha que ya diga `hecha`: `INSERT` no mira qué valor va |
| `REVOKE UPDATE (revision) ON fichas FROM carga` | Nada | Todo. El permiso es sobre la tabla entera, y quitar una columna no lo achica |
| `REVOKE SELECT ON fichas FROM consulta` | Nada | Sigue leyendo la tabla por la línea de `PUBLIC` |
| `REVOKE SELECT ON fichas FROM carga, PUBLIC` | Leer, y también corregir con `WHERE id = 12`: para encontrar la fila hay que leer `id` | Agregar. `consulta` conserva su permiso propio |

Para achicar un permiso de tabla a unas columnas, se quita entero y se da de nuevo:

```sql
REVOKE SELECT ON fichas FROM consulta, PUBLIC;
REVOKE INSERT, UPDATE ON fichas FROM carga;
GRANT INSERT (id, especie, lugar), UPDATE (lugar) ON fichas TO carga;
```

`carga` conserva su `SELECT`, que necesita para corregir. `consulta` ya no lee la tabla y sigue leyendo la vista: la vista lee `fichas` con los permisos de su dueña, no con los de quien pregunta.

**Se prueba de a pares:** un intento que tiene que fallar y uno que tiene que andar, con el rol que va a usarlo. Con el rol administrador no sirve, porque a ese no se le revisan los permisos.

| Rol | Intento | Código |
| --- | --- | --- |
| `carga` | `UPDATE fichas SET revision = 'hecha' WHERE id = 12` | `42501` |
| `carga` | `UPDATE fichas SET lugar = 'delta' WHERE id = 12` | `00000` |
| `consulta` | `SELECT id FROM fichas` | `42501` |
| `consulta` | `SELECT id FROM fichas_publicas` | `00000` |

Otro código no prueba que falte permiso. `23514` es una regla `CHECK` que rechazó el valor: el permiso estaba. Y `UPDATE 0`, con `00000`, dice que pudo y no encontró la fila.

**Probalo.** Caso ficticio. Un taller de costura tiene `arreglos` (`id`, `prenda`, `precio`, `listo`) y la vista `arreglos_listos`, que `reparto` ya puede leer. `listo` empieza en falso si no se lo nombra, y `precio` tiene `CHECK (precio > 0)`. La dueña de todo es `modista`:

```text
modista=arwdDxtm/modista
taller=arw/modista
reparto=r/modista
=r/modista
```

El plan: `taller` lee, agrega arreglos con número, prenda y precio, y marca cuáles están listos. No cambia un precio ya cargado ni agrega un arreglo ya listo. `reparto` solo lee la vista.

5. Proponen `REVOKE UPDATE (precio) ON arreglos FROM taller`. ¿Qué deja de andar?
6. Proponen `REVOKE SELECT ON arreglos FROM reparto`. ¿Qué sigue pudiendo leer `reparto`, y por qué?
7. Proponen sacarle `SELECT` a `taller` y a `PUBLIC`, «total, solo carga». ¿Qué parte del plan se rompe y cuál no?
8. Escribí las órdenes que dejan los permisos del plan, sin nada de más.
9. Escribí, para cada rol, un intento que tiene que fallar y uno que tiene que andar, con su código.
10. `taller` intenta agregar un arreglo con precio 0 y recibe `23514`. ¿Le falta un permiso?

**Para retomar:** guardá la tabla de permisos y tus órdenes con sus intentos. `bash postgres/servidor.sh parar` los apaga sin perder nada, y `iniciar` los vuelve a encender.

## 6. Restaurar en una máquina sin historia (25 min)

1. Copiá la base y abrí el archivo con `less`. Buscá una línea `CREATE TABLE`, una `COPY`, una `OWNER TO` y una `GRANT`. ¿Qué vería alguien que consiguiera este archivo?

   ```sh
   pg_dump -h "$ORIGEN" -d orquideario > trabajo/copia.sql
   ```

2. Escribí qué esperás que falle y restaurá en una base nueva del servidor nuevo, midiendo el tiempo:

   ```sh
   createdb -h "$NUEVO" -T template0 ensayo
   time psql -X -q -h "$NUEVO" -d ensayo < trabajo/copia.sql
   echo $?
   ```

   `echo $?` muestra el código de salida. ¿Qué diría un script que solo mire ese número?
3. **Filas.** Guardá cada tabla de cada base y comparalas con `diff`, como en la parte 3:

   ```sh
   psql -X -At -h "$ORIGEN" -d orquideario -c "SELECT * FROM plantas ORDER BY id" > trabajo/plantas-origen.txt
   psql -X -At -h "$NUEVO" -d ensayo -c "SELECT * FROM plantas ORDER BY id" > trabajo/plantas-ensayo.txt
   diff trabajo/plantas-origen.txt trabajo/plantas-ensayo.txt
   ```

4. **Restricciones.** Compará `\d floraciones` en las dos bases (`psql … -c "\d floraciones"`). Después probá una fila mala en `ensayo`: `INSERT INTO floraciones VALUES (9, 99, '2026-10-01')`.
5. **Permisos.** Corré `\dt` y `\dp` en `ensayo` y compará con tu tabla. Después entrá con el rol de lectura en cada base, agregando `-U orq_lectura`, y contá las plantas.
6. Escribí tres renglones: qué viajó, qué no y qué orden del archivo falló en cada caso.

**Para retomar:** guardá los tres renglones, el tiempo y `trabajo/copia.sql`.

## 7. Restaurar bien y decir qué se perdió (25 min)

1. Copiá los roles y quedate con los tuyos. El archivo completo incluye a `postgres`, que en el servidor nuevo ya existe:

   ```sh
   pg_dumpall -h "$ORIGEN" --roles-only > trabajo/roles.sql
   grep "ROLE orq_" trabajo/roles.sql > trabajo/roles-orq.sql
   ```

   Abrí `roles-orq.sql`. ¿Qué tiene la línea de `orq_app` que obliga a cuidar este archivo?
2. Crealos en el servidor nuevo:

   ```sh
   psql -X -q -v ON_ERROR_STOP=1 -h "$NUEVO" -d postgres < trabajo/roles-orq.sql
   ```

   Antes de seguir, predecí: ¿ya puede `orq_lectura` contar las plantas de `ensayo`? Probalo y explicá el mensaje.
3. Restaurá en **otra** base, `ensayo2`, con las dos protecciones, y repetí las tres comparaciones de la parte 6:

   ```sh
   createdb -h "$NUEVO" -T template0 ensayo2
   time psql -X -q -v ON_ERROR_STOP=1 -1 -h "$NUEVO" -d ensayo2 < trabajo/copia.sql
   echo $?
   ```

4. Escribí qué esperás de `bash check.sh postgres` y correlo. Compara `ensayo2` con lo que tenía la original al copiarla.
5. **Lo que se perdería.** Pasa la tarde en el orquideario:

   ```sh
   psql -X -q -h "$ORIGEN" -d orquideario < postgres/despues.sql
   ```

   Sin abrir ese archivo, compará las dos tablas de `orquideario` con las de `ensayo2` y escribí qué se perdería y qué volvería.
6. Anotá cuánto tardó cada restauración y dos razones por las que ese número no sirve para prometer cuánto tardaría una base real.
7. Apagá los servidores: `bash postgres/servidor.sh parar`.

**Para retomar:** guardá la salida de `check.sh postgres`, la lista del punto 5 y los tiempos.

**Si no tenés la máquina virtual:** el final de la parte 5 va en papel: hacelo igual. Para lo demás, abrí `postgres/salidas.txt`. Son las salidas de estas mismas órdenes, en las secciones A a E, corridas con PostgreSQL 16. Tapá cada salida, predecila y contestá con ella las preguntas de las partes 6 y 7. Los tiempos quedan sin medir: anotalo así.

> **Fuente:** la parte 1 sigue [How To Corrupt An SQLite Database File](https://www.sqlite.org/howtocorrupt.html), documentación de SQLite, dominio público. Las partes 5 a 7 siguen el [§25.1](https://www.postgresql.org/docs/17/backup-dump.html) de la documentación de PostgreSQL 17, y las letras de los permisos, los permisos por columna y `PUBLIC`, el [§5.8](https://www.postgresql.org/docs/17/ddl-priv.html), © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Cambios: preguntas, casos y programas propios.
