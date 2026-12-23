# El taller de sombreros

**Ayuda permitida: documentación.** Tus apuntes, las páginas de las clases y los manuales de SQLite y PostgreSQL. Sirve para buscar cómo se escribe algo, no para que te den el diagnóstico hecho. Todo es gratis y sin cuenta.

**Antes de cada prueba escribí qué esperás ver.** Después compará y explicá la diferencia.

Son 150 minutos en cinco partes. Podés cortar al terminar cualquiera. Las partes 1 a 3 se hacen en cualquier computadora. La 4 y la 5 van en tu máquina virtual con Debian; si no la tenés, cada una dice qué hacer.

La clase completa son unas cinco horas y media. Un reparto posible: hasta la parte 1, un día; las partes 2 y 3, otro; la 4, la 5 y el error plantado, otro. Las preguntas finales y la segunda base van después, en días distintos.

## 1. Una lista para no olvidarse (20 min)

Abrí la [Database Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html), de OWASP, en inglés, y leé entera la sección «Creating Secure Permissions». Son dos listas cortas. *Least privilege* es dar solo lo que hace falta. *UAT* es un ambiente de prueba para quienes van a usar el programa. *Linked server* es una conexión de una base a otra.

1. Armá una tabla con un renglón por cada punto de la primera lista: qué pide, dicho con tus palabras, y con qué lo comprobarías en una base de PostgreSQL que no conocés. Si no se puede ver desde adentro de la base, escribí a quién se lo preguntarías.
2. Agregá un renglón por cada uno de los cuatro niveles más finos de la segunda lista. ¿Cuáles usaste en este tramo?
3. La lista nombra tres permisos que les alcanzan a la mayoría de las aplicaciones. ¿Cuál falta para un programa que anota pedidos nuevos?

Si la página no abre, seguí con la parte 2 y anotá que esta quedó pendiente.

**Para retomar:** guardá la tabla. La vas a completar en la parte 4.

## 2. Encontrar qué está mal (35 min)

Caso ficticio. Un taller hace sombreros a medida. Guarda piezas de fieltro en un estante y anota todo en una base:

| Tabla | Una fila dice |
| --- | --- |
| `fieltros` (`codigo`, `color`, `compradas`, `quedan`) | de este fieltro se compraron tantas piezas y quedan tantas en el estante |
| `clientes` (`id`, `nombre`, `telefono`) | esta persona encarga sombreros |
| `encargos` (`id`, `talon`, `dia`, `cliente`, `fieltro`, `piezas`, `estado`) | tal día, esta persona pidió un sombrero que lleva tantas piezas; está `pendiente` o `armado` |
| `salidas` (`encargo`, `piezas`) | para armar este encargo se sacaron tantas piezas del estante |

Renata, la dueña, dice que tiene que ser cierto siempre:

- **A.** El mostrador anota cada encargo en un talonario de papel numerado. Cada talón es de un solo encargo y se carga una sola vez. Los encargos que toma el agente, un programa que contesta mensajes, no llevan talón.
- **B.** Una persona puede hacer dos encargos iguales el mismo día. Llevan talones distintos.
- **C.** Armar un encargo son tres cambios que van juntos: anotar la salida, descontar esas piezas de `quedan` y pasar el encargo a `armado`. Si una pieza se rompe en la horma se saca otra, así que pueden salir más piezas que las pedidas.
- **D.** Las piezas entran al estante solo por una compra, que suma lo mismo en `compradas` y en `quedan`. Salen solo para armar un encargo.

La base trae **más de una falla**. No te decimos cuántas.

**Qué necesitás.** Una terminal y Python 3.8 o más nuevo, con SQLite 3.35 o más nuevo (`python3 -c "import sqlite3; print(sqlite3.sqlite_version)"`). Si todavía no tenés el camino, corré antes `git clone https://github.com/pathsto/ciberseguridad.git`.

```sh
cd ciberseguridad/tramos/datos/labs/16-repaso-integrador
bash preparar.sh
```

En Windows sin Bash, `py sombreros.py preparar` reemplaza a `bash preparar.sh`, `py sombreros.py revisar` reemplaza a `bash check.sh`, y donde dice `python3` va `py`. Para otra base, `py sombreros.py preparar 2`. No leas `sombreros.py` ni `mantenimiento/`: ahí están las respuestas.

`preparar.sh` muestra cuántas piezas contó Renata a mano y deja en `trabajo/` la base, `sombrereria.db`, y una copia sin tocar, `original.db`.

1. **Línea de base.** Este programa hace siete cosas de todos los días en una copia en memoria: la base no cambia. Escribí qué esperás de cada una y corrélo:

   ```sh
   python3 sombreros.py usar
   ```

   Las cinco primeras y la séptima intentan anotar o armar algo; la sexta intenta dejar piezas en negativo. Marcá cuál contradice una regla de Renata. Guardá la salida: la vas a comparar.

2. **Una consulta por regla.** Mirá cada tabla y después convertí A, C y D en consultas que devuelvan solo lo que **rompe** la regla. Para C hacen falta por lo menos dos. Para D, compará por fieltro lo que se compró, lo que queda y lo que salió. Se corren así, y las claves foráneas ya vienen activadas:

   ```sh
   python3 sombreros.py correr trabajo/sombrereria.db "SELECT * FROM fieltros"
   ```

3. Por cada consulta que devuelva algo, decidí si **eso** rompe la regla. Puede haber filas que se parecen a una falla y están bien.
4. Por cada consulta que no devuelva nada, mostrá que podría: hacé una copia, `cp trabajo/sombrereria.db trabajo/prueba.db`, rompé la regla ahí y corréla de nuevo.
5. Escribí un diagnóstico por falla: qué regla se rompe, en qué filas, qué cambio faltó o sobró, qué lo muestra y qué no se puede saber. Usá el recuento de Renata.
6. Completá los cuatro primeros campos de `trabajo/dictamen.txt` y corré `bash check.sh`. Mirá solo esos cuatro. Lo demás todavía no está: es normal que diga `MAL` o `falta`.

**Si algo falla:**

- `Ya existe trabajo/`: ya lo habías preparado. Seguí con lo que hay, o mové esa carpeta a otro lugar.
- `no such table` o `no such column`: mirá los nombres en `tablas.sql`.
- Un campo dice `MAL` y no ves por qué: volvé a la regla. Si te trabás más de diez minutos, abrí la solución y leé solo esa falla.

**Para retomar:** guardá las consultas, los diagnósticos y la salida de `usar`.

## 3. Reparar los datos (30 min)

1. Para cada falla escribí **dos** reparaciones que dejarían tu consulta vacía. ¿Cuál cuenta lo que pasó? ¿Con qué lo sabés?
2. Escribí qué esperás ver: cuántas filas va a tocar cada cambio y cuáles, y cuántas va a tener cada tabla al final.
3. Completá `trabajo/reparar.sql`. Tiene tres lugares: el encargo que sobra, el cambio que faltó y la regla que habría frenado la repetición. Está dada la forma de agregar una regla `UNIQUE` a una tabla que ya existe; vos elegís la columna. Usá `RETURNING` para ver qué tocaste.
4. Probalo primero en una copia:

   ```sh
   cp trabajo/original.db trabajo/prueba.db
   python3 sombreros.py correr trabajo/prueba.db trabajo/reparar.sql
   ```

   Si todo salió como esperabas, corrélo en `trabajo/sombrereria.db`, **una sola vez**. Un cambio que resta, si se repite, resta dos veces. Si te equivocaste, `cp trabajo/original.db trabajo/sombrereria.db` y empezá de nuevo.
5. Corré otra vez `python3 sombreros.py usar` y comparalo con la línea de base. ¿Qué renglón tenía que cambiar? ¿Cambió alguno más?
6. Escribí qué esperás de `bash check.sh` y corrélo. Tienen que quedar solo los cuatro últimos campos del dictamen.
7. Dos pruebas más, en copias nuevas de `original.db`. ¿Qué contesta la base si ponés la regla **antes** de borrar el encargo que sobra? ¿Y si borrás el otro de los dos?
8. Las piezas que quedan se podrían calcular restando las salidas a las compradas. ¿Alguna de las fallas de hoy no podría existir si la columna `quedan` no estuviera? ¿Qué otra falla dejaría de ser posible y qué se perdería?

**Para retomar:** guardá `reparar.sql` y la salida de `check.sh`.

## 4. Revisar los permisos (35 min)

La base que usa el taller está en PostgreSQL y tiene las mismas filas, con las mismas fallas. En tu máquina virtual, con tu cuenta común:

```sh
sudo apt install postgresql python3 git
cd ciberseguridad/tramos/datos/labs/16-repaso-integrador
bash servidor.sh iniciar
. trabajo/entorno
```

Si hiciste las partes anteriores en otra computadora, cloná el camino en la máquina virtual si todavía no está y, en la carpeta del laboratorio, corré `bash preparar.sh` con el mismo número de base antes de `servidor.sh`. Después traé a `trabajo/` tus archivos `reparar.sql`, `dictamen.txt` y `sombrereria.db`, ya reparada: `check.sh` los necesita.

El script arma un servidor tuyo dentro de `trabajo/`. No abre puertos ni toca el que instala Debian. Deja entrar con cualquier rol sin contraseña, porque solo llega tu cuenta: no lo copies en un servidor real. `. trabajo/entorno` se repite en cada terminal nueva y hace que `psql` entre a `sombrereria` como `postgres`, el superusuario.

Esto es lo que necesita cada uno. Nadie más recibe permisos:

- **`duenio`** es el dueño de las tablas. Nadie lo usa en el trabajo de todos los días.
- **`mostrador`** es el programa de las personas que atienden. Ve todas las tablas. Agrega y corrige clientes y encargos, corrige las piezas de los fieltros y anota salidas. No borra nada.
- **`informe`** ve los fieltros, los encargos, las salidas y los nombres de los clientes. No ve teléfonos ni cambia nada.
- **`agente`** ve los fieltros, los encargos y los nombres de los clientes. Anota encargos con cliente, fieltro y piezas, y nada más. No decide el estado.
- Los nombres sin teléfono están en la vista `clientes_sin_telefono`.

1. **Antes de mirar la base**, armá la tabla de qué puede hacer cada rol sobre cada tabla y sobre la vista.
2. Mirá qué hay: los roles, el dueño de la base, las tablas y los permisos.

   ```sh
   psql -X -c "\du"
   psql -X -c "SELECT datname, pg_get_userbyid(datdba) AS duenio FROM pg_database WHERE datname = 'sombrereria'"
   psql -X -c "\dtv"
   psql -X -c "\dp"
   ```

   Compará `\dp` con tu tabla, renglón por renglón, también la columna *Column privileges*. Hay **un** permiso de más.
3. Escribí qué intento lo prueba y qué código esperás. Corrélo con `bash intentar.sh <rol> "<instrucción>"`, que entra con ese rol y deshace el cambio. Hacé la misma prueba con otro rol que no lo tenga.
4. **Línea de base.** `python3 sombreros.py usar postgres` hace dieciséis tareas, cada una con el rol que la necesita, y las deshace. ¿Qué código esperás en todas? Guardá la salida.
5. Escribí la reparación en `trabajo/permisos.sql` y corré las dos como `duenio`:

   ```sh
   psql -X -v ON_ERROR_STOP=1 -U duenio -f trabajo/reparar.sql
   psql -X -v ON_ERROR_STOP=1 -U duenio -f trabajo/permisos.sql
   ```

   `reparar.sql` es el mismo archivo de la parte 3. Si falla una línea, `psql` corta y no queda nada: corregila y corrélo de nuevo.
6. Repetí el intento del punto 3 y las dieciséis tareas. ¿Qué cambió y qué no?
7. Completá los tres campos del permiso en `dictamen.txt` (el permiso va con su nombre, como `SELECT`, no con la letra de `\dp`). Volvé a tu tabla de la parte 1 y poné en cada renglón **cumple**, **no cumple** o **desde acá no se ve**, con la salida que lo muestra.
8. Alguien dice: «El permiso de más explica la operación que quedó a medias». Contestale con lo que sabés.

**Si algo falla:** `No encuentro PostgreSQL` quiere decir que falta el paquete. `connection to server on socket … failed`, que el servidor está apagado o que falta cargar `trabajo/entorno` en esa terminal. Si `. trabajo/entorno` no existe, corré `iniciar` primero.

> **Sin máquina virtual.** Hacé el punto 1. Abrí `guardado/1/1-permisos.txt`, que tiene las salidas del 2, y buscá el permiso de más. Después leé solo los comandos de `guardado/1/2-intentos.txt`, predecí el código de los once y comparalos. Escribí el `REVOKE` en papel. En `guardado/1/4-despues.txt` están las tareas y los intentos después de reparar. Hacé los puntos 7 y 8.

**Para retomar:** guardá la tabla, las dos salidas de `usar postgres` y `permisos.sql`. `bash servidor.sh parar` apaga el servidor sin perder nada.

## 5. Probar la copia (30 min)

Todas las noches un programa deja `copia.sql`. La de `trabajo/copia.sql` se hizo antes de tus reparaciones. Renata dice que nunca dio un error.

1. Escribí qué vas a comparar para decir que la copia está completa, y por dónde vas a empezar.
2. Restaurala en una base nueva, con las dos protecciones que ya conocés. `> /dev/null` esconde los avisos normales, no los errores:

   ```sh
   createdb -T template0 ensayo
   psql -X -q -v ON_ERROR_STOP=1 -1 -d ensayo < trabajo/copia.sql > /dev/null; echo "código: $?"
   ```

3. ¿Qué queda probado con ese código? Compará qué hay en cada base, con `-d sombrereria` y con `-d ensayo`:

   ```sh
   psql -X -d ensayo -c "\dtv"
   ```

4. Anotá todo lo que falta, no solo lo primero que veas, y qué se perdería si mañana hubiera que volver con esta copia. ¿La copia tiene también las fallas de los datos?
5. Hacé una copia nueva de la base entera, ya reparada, y restaurala en otra base:

   ```sh
   pg_dump -d sombrereria > trabajo/copia-nueva.sql
   createdb -T template0 ensayo2
   psql -X -q -v ON_ERROR_STOP=1 -1 -d ensayo2 < trabajo/copia-nueva.sql > /dev/null; echo "código: $?"
   ```

6. Compará las filas de cada tabla. Con esto alcanza para una; repetilo con las otras tres:

   ```sh
   diff <(psql -X -At -d sombrereria -c "SELECT * FROM salidas ORDER BY 1") \
        <(psql -X -At -d ensayo2 -c "SELECT * FROM salidas ORDER BY 1") && echo iguales
   ```

7. Completá el último campo del dictamen. Escribí qué esperás de los dos y corrélos:

   ```sh
   bash check.sh
   bash check.sh postgres
   ```

   El segundo revisa los datos, los permisos de cada rol y que `ensayo2` sea igual a `sombrereria`.
8. Recién ahora abrí `trabajo/pg/como-se-copia.txt`. ¿Por qué ese comando nunca dio error? ¿Qué pasaría la próxima vez que el taller agregue una tabla?
9. Escribile a Renata un informe de diez líneas: qué estaba mal, cómo lo sabés, qué cambiaste, qué comprobaste que sigue andando y qué no se puede saber.

> **Sin máquina virtual.** Hacé el punto 1. Leé `guardado/1/3-copia.txt` de a un comando, tapando la salida, y contestá los puntos 3 y 4. El resto de `guardado/1/4-despues.txt` tiene la copia nueva y la revisión. `bash check.sh` sí lo corrés vos: revisa el dictamen entero y tu base de SQLite.

**Para retomar:** guardá `dictamen.txt` y el informe. Apagá el servidor con `bash servidor.sh parar`.

> **Fuente:** la parte 1 sigue «Creating Secure Permissions», de la [Database Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: preguntas propias. Las opciones de `psql` y `pg_dump` son las de las clases 13 y 14. El caso, los datos y los programas son propios.
