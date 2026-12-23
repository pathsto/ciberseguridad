# La tabla primero, los permisos después

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el §5.8 y la ayuda de `psql`. Sirve para buscar cómo se escribe algo, no para que te den la tabla hecha. En la parte 5, **sin ayuda**. Todo es gratis y sin cuenta.

Son 140 minutos en cinco partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar».

**¿No tenés la máquina virtual?** Hacé enteras las partes 1, 2 y 5. En las partes 3 y 4, seguí el recuadro «Sin máquina virtual»: vas a predecir y auditar salidas guardadas.

## 1. Leer «Privileges» (20 min)

Abrí el [§5.8, «Privileges»](https://www.postgresql.org/docs/17/ddl-priv.html), de la documentación de PostgreSQL, en inglés. Leé desde el comienzo hasta la definición de `DELETE`. Después buscá el párrafo que empieza con «PostgreSQL grants privileges on some types of objects to PUBLIC by default». Contestá con tus palabras y copiá la frase que lo sostiene:

1. ¿Quién puede usar una tabla recién creada?
2. ¿Qué derecho del dueño no se puede dar ni sacar suelto?
3. ¿Por qué casi cualquier `UPDATE` necesita también `SELECT`?
4. De las cuatro acciones de la primera lectura, ¿cuáles se pueden dar por columna y cuál no?
5. `PUBLIC` quiere decir «todos los roles». ¿Recibe algo sobre una tabla nueva? ¿Y sobre una base de datos nueva?

Si la página no abre, usá la primera lectura para las preguntas 1 a 3 y anotá que las otras quedaron pendientes.

**Para retomar:** guardá las cinco respuestas.

## 2. Quién necesita qué (25 min)

En papel, sin computadora. Estas son las reglas de la mapoteca ficticia:

- **El dueño** (`propietario`) arma las tablas y puede todo sobre ellas. Nadie entra con ese rol en el trabajo de todos los días.
- **El programa del mostrador** (`aplicacion`) muestra el catálogo de mapas. Da de alta socios, los muestra con su teléfono y corrige el nombre y el teléfono. Anota pedidos, los muestra y corrige cualquiera de sus datos, incluido el estado. No borra nada. Para los socios usa la tabla y no la vista.
- **El informe mensual** (`lectura`) lee el catálogo, los pedidos y los nombres de los socios. No ve teléfonos ni cambia nada.
- **El agente** (`agente`) lee lo mismo que el informe. Además anota pedidos, diciendo solo el mapa y el socio. No los aprueba, ni al anotarlos ni después.
- `lectura` y `agente` llegan a los socios solo por la vista `socios_sin_telefono`, que tiene `numero` y `nombre`.
- Nadie más recibe permisos. Solo el dueño crea tablas.

1. Completá la tabla con las acciones que cada rol tiene que poder hacer. Si no puede ninguna, escribí «nada»: un casillero vacío no dice si lo pensaste.

| | `mapas` | `socios` | `socios_sin_telefono` | `pedidos` |
| --- | --- | --- | --- | --- |
| `propietario` | | | | |
| `aplicacion` | | | | |
| `lectura` | | | | |
| `agente` | | | | |

2. Elegí **ocho intentos** para probar tu tabla: tres que tengan que andar y cinco que tengan que fallar. Que haya al menos uno de cada rol y que uno de los que fallan sea del agente al anotar un pedido. Para cada uno escribí el rol, la instrucción y el código que esperás.

**Para retomar:** guardá la tabla y los ocho intentos.

## 3. Armar la base y entrar con cada rol (35 min)

En tu máquina virtual con Debian 13. Todo queda adentro de ella: PostgreSQL atiende solo conexiones de la propia máquina. Si ya la usás para algo que te importa, sacá antes una instantánea (*snapshot*).

1. Instalá PostgreSQL y prepará el laboratorio desde la raíz de tu copia del camino:

   ```sh
   sudo apt install postgresql
   cd tramos/datos/labs/13-roles-y-permisos
   bash preparar.sh
   ```

   `preparar.sh` inventa una contraseña para cada rol y las deja en `trabajo/claves`, un archivo que solo lee tu cuenta.

   Si en la máquina virtual no tenés el camino, corré antes `sudo apt install git` y `git clone https://github.com/pathsto/ciberseguridad.git`, y entrá en `ciberseguridad`.

2. Abrí `trabajo/roles.sql` y leelo. ¿Qué rol va a ser dueño de la base? Correlo como superusuario:

   ```sh
   sudo -u postgres psql -X -v ON_ERROR_STOP=1 < trabajo/roles.sql
   ```

   El archivo se lo pasa tu shell con `<`: así, el usuario `postgres` no necesita poder leer tu carpeta.

3. **Antes de correrlo**, escribí qué esperás de `psql -U agente -d mapoteca`. Compará con el error de la segunda lectura. ¿Muestra que al agente le falta un permiso?

4. Decile a `psql` a dónde ir y armá las tablas como `propietario`. `source` carga esos datos solo en la terminal donde lo corrés: si abrís otra, repetilo.

   ```sh
   source trabajo/entorno.sh
   psql -X -v ON_ERROR_STOP=1 -U propietario -f tablas.sql
   ```

5. Entrá a mano una vez, con `psql -X -U lectura`. Escribí `SELECT session_user;`, después `SELECT * FROM mapas;` y después `\echo :SQLSTATE`. Salí con `\q`.

6. Predecí el código de estos intentos y correlos. `intentar.sh` hace lo mismo que recién, abre una transacción y la deshace al final:

   ```sh
   bash intentar.sh propietario "SELECT * FROM socios"
   bash intentar.sh aplicacion "SELECT * FROM socios"
   bash intentar.sh agente "SELECT * FROM pedidos"
   bash intentar.sh agente "SELECT * FROM pedido"
   ```

**Si algo no sale:**

- `role "agente" already exists`: ya había un rol con ese nombre en tu PostgreSQL, y el script paró sin crear nada. Si es de una vuelta anterior de esta clase, seguí «Para empezar de nuevo» en el `README.md` del laboratorio. Si es de otra cosa, no lo borres: usá otra máquina virtual o hacé la vía sin máquina.
- `Connection refused`: el servidor no está andando. Mirá `pg_lsclusters` y arrancalo con `sudo systemctl start postgresql`.
- `Peer authentication failed`: faltó `source trabajo/entorno.sh` en esta terminal.
- `no password supplied` o `password authentication failed`: las contraseñas de `trabajo/claves` no son las que cargó `roles.sql`. Suele pasar si armaste `trabajo/` de nuevo sin borrar antes los roles. Seguí «Para empezar de nuevo».

> **Sin máquina virtual.** Leé `tablas.sql` y predecí el código de los cuatro intentos del punto 6. Después abrí `salidas/1-sin-permisos.txt`, que tiene tres intentos parecidos, y explicá en qué se diferencian los dos errores.

**Para retomar:** guardá las salidas. La base queda armada.

## 4. Dar solo eso y probar cada fila (35 min)

1. Abrí `trabajo/permisos.sql`. Lo que ya trae borra los permisos anteriores: así, lo que quede dado es solo lo que diga el archivo. Agregá la vista y los `GRANT` de tu tabla de la parte 2. Correlo como `propietario`:

   ```sh
   psql -X -v ON_ERROR_STOP=1 -1 -U propietario -f trabajo/permisos.sql
   ```

   Con `-1` y `ON_ERROR_STOP=1`, si una línea falla no se aplica ninguna: leé el error, corregí y correlo de nuevo.

2. Corré tus ocho intentos con `bash intentar.sh`. Al lado de cada uno anotá el código que esperabas y el que dio. Si no coinciden, decidí qué está mal: el permiso, la instrucción o tu predicción.

3. Mirá los permisos con `psql -X -U propietario -c '\dp'` y señalá de qué línea sale cada celda de tu tabla.

4. Escribí qué esperás de `bash check.sh` y correlo. Entra con los cuatro roles y prueba todas las celdas. Si dice `MAL`, buscá la celda en tu tabla antes de tocar el archivo: puede estar mal la tabla.

5. Elegí un intento del agente que dio `42501` y repetilo como superusuario:

   ```sh
   sudo -u postgres psql -X -d mapoteca -c "BEGIN; <tu instrucción>; ROLLBACK;"
   ```

   Escribí en una frase qué muestra ese resultado sobre el agente.

6. Dale de más al agente, a propósito: agregá al final de `trabajo/permisos.sql` la línea `GRANT INSERT ON pedidos TO agente;`. Predecí qué intento cambia, corré el archivo y `check.sh`. Después sacá la línea y dejalo bien.

> **Sin máquina virtual.** Escribí en papel la vista y los `GRANT`. Compará con `salidas/2-permisos.txt`: es el `\dp` de una base con los permisos bien dados. Después abrí `salidas/4-con-permisos.txt`, tapá las respuestas y predecí el código de los doce intentos. En `salidas/5-superusuario.txt` está el punto 5. Para el punto 6, decí cuál de los doce cambiaría y compará con `salidas/8-permiso-de-mas.txt`.

**Para retomar:** guardá `permisos.sql`, los ocho intentos y la salida de `check.sh`.

## 5. Los permisos del club de radio (25 min)

**Sin ayuda** y sin máquina virtual: es una auditoría de salidas guardadas. Caso ficticio.

Un club de radioaficionados tiene las tablas `equipos`, `operadores` (`licencia`, `nombre`, `domicilio`) y `reservas` (`id`, `equipo`, `operador`, `confirmada`), y la vista `operadores_publicos`, con `licencia` y `nombre`. Estas son sus reglas:

- `tablero` es la pantalla de la entrada. Lee los equipos, las reservas y los nombres de los operadores. No ve domicilios ni cambia nada.
- `bot` es un agente. Lee equipos y reservas, y anota reservas sin confirmar. No confirma ninguna y no llega a los operadores.
- `secretaria` lee todo, y carga y corrige operadores y reservas. No borra nada.

Quien armó los permisos probó cinco cosas y escribió esto:

> 1. El tablero no puede ver domicilios: consulté lo que ve y no están.
> 2. El bot no puede dejar una reserva confirmada: lo intenté y dio 42501.
> 3. La secretaría no puede borrar operadores: lo intenté y no borró nada.
> 4. El bot no llega a los operadores: lo intenté y dio error.
> 5. El tablero no puede borrar reservas: lo intenté y dio 42501.

En `labs/13-roles-y-permisos/salidas/`, abrí `7-radio-intentos.txt`, con esos cinco intentos en orden, y `6-radio-permisos.txt`, con el `\dp`. Entregá:

- un dictamen de cada conclusión: si la prueba la sostiene, y si es cierta según los permisos dados;
- para cada una que no quede probada, el intento que faltó y el código que esperás;
- las instrucciones que corrigen los permisos que no cumplen las reglas;
- algo que estas dos salidas no dejan saber.

**Para retomar:** guardá tu dictamen antes de abrir la solución.

## Al terminar

Si hiciste las partes 3 y 4, podés dejar la base o borrarla. `limpiar.sql` borra la base `mapoteca` y los cuatro roles, así que leelo antes de correrlo:

```sh
sudo -u postgres psql -X < limpiar.sql
```

> **Fuente:** la parte 1 sigue el [§5.8, «Privileges»](https://www.postgresql.org/docs/17/ddl-priv.html); las opciones de `psql`, de [su página](https://www.postgresql.org/docs/17/app-psql.html). Las dos son de la documentación de PostgreSQL 17, [PostgreSQL License](https://www.postgresql.org/about/licence/), © The PostgreSQL Global Development Group. Cambios: preguntas propias. Los casos, las tablas y los programas son propios.
