# Un informe del servidor de prueba

**Ayuda permitida: documentación** en los tramos 1 a 4: los textos de la clase, `man bash`, `man stat`, `man find` o las mismas páginas en la web. Sirve para buscar cómo se escribe algo, no para que te den el script hecho. En el tramo 5, **sin ayuda**: lo que hiciste en los tramos anteriores y lo que viste en la clase. Todo es gratis y sin cuenta: Bash, `stat` y `find` ya vienen en Debian, y los textos están abiertos en la web.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada tramo con algo que tu evidencia demuestra y algo que no. Los scripts y las salidas de los tramos 2 a 5 suman al registro del servidor del tramo: guardalos.

Los scripts de esta práctica **solo leen**. Ninguno cambia permisos, dueños ni contenidos de `/srv/ferreteria`. Lo único que cambia algo es lo que vos preparás a mano, con `sudo`, en el tramo 5.

## 1. Lo que dicen los textos (20 min)

1. **Antes de abrir nada**, escribí de memoria qué valen `$0`, `$1`, `$#` y `$?` dentro de un script, y qué deja de código de salida un script que no termina con `exit`.
2. Abrí [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), de The Missing Semester, y leé la sección «Shell Scripting». Anotá con tus palabras qué es cada variable especial de la lista y qué hace el script de ejemplo con cada archivo que recibe. ¿Qué modifica ese script?
3. En [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html) (o `man bash` en la máquina virtual), buscá en «EXIT STATUS» qué códigos da Bash cuando no encuentra un programa y cuando lo encuentra pero no lo puede ejecutar, y en la descripción de `exit`, qué código deja sin número. En «Pathname Expansion», buscá qué pasa con un patrón que no coincide con ningún nombre.
4. Compará con tu respuesta del punto 1: marcá qué se sostuvo, qué cambió y con qué frase de qué texto.

**Para retomar:** dejá juntas tu respuesta de antes y las notas, cada una con la sección de la que sale.

## 2. El script a mano (35 min)

Arrancá la máquina virtual con Debian de la clase 3. Vas a usar el árbol `/srv/ferreteria` y las cuentas de la clase 9. Si ya no están, volvé a crearlos con los puntos 1 y 2 del tramo 2 de la práctica de la clase 9. Hace falta `sudo`. Si tu cuenta no puede usarlo, no hagas la práctica entera como root: `su -` cambia la cuenta y también la carpeta personal (`~` pasa a ser `/root`), y lo que la práctica llama «tu cuenta» dejaría de serlo. Trabajá con tu cuenta y abrí aparte una terminal de root con `su -` solo para lo que lleva `sudo`: ahí sacá el `sudo` de adelante, cambiá `sudo -u tomas <comando>` por `runuser -u tomas -- <comando>` y escribí las rutas completas (`/home/<tu-cuenta>/scripts/...`) en lugar de `~`.

Antes de empezar, comprobá cuentas y grupos con `id`, `id marta`, `id tomas` e `id lucia`. Marta y Tomás tienen que estar en `ferreteria`; Lucía y tu cuenta, no. Si en la clase 9 o en la 10 alguna cuenta quedó con un grupo de más, anotalo: cambia las predicciones de los tramos 2 a 4.

1. Creá una carpeta de trabajo, `mkdir ~/scripts`, y escribí ahí `estado.sh` **a mano**, con un editor (`nano ~/scripts/estado.sh`), en la primera versión de la lectura 1: el `#!/bin/bash`, el comentario, `carpeta="$1"`, el `echo` y el `stat`. No lo copies y pegues: escribirlo es parte de la práctica.
2. **Antes de correrlo**, anotá qué esperás de `ls -l ~/scripts/estado.sh`, de `~/scripts/estado.sh /srv/ferreteria` y de `bash ~/scripts/estado.sh /srv/ferreteria`, con su código de salida (`echo $?` después de cada uno). Corrélos y compará.
3. Dale la `x` al dueño con `chmod u+x ~/scripts/estado.sh` y volvé a correrlo con la ruta sola. Explicá la diferencia con el punto 2 con lo que viste en la clase 9.
4. Corrélo sin `sudo` y con `sudo`. **Antes**, anotá qué líneas esperás en cada caso: con tu cuenta, ¿podés ver lo que hay dentro de `/srv/ferreteria`, que está en 751? Explicá cada línea de error que aparezca con los permisos de `/srv/ferreteria` y la clase que le toca a tu cuenta.
5. Creá una carpeta con espacio en el nombre para probar las comillas, en tu carpeta personal y no en `/srv`: `mkdir -p ~/prueba-estado/"precios viejos"` y `touch ~/prueba-estado/"precios viejos"/lista.txt`. Hacé una copia del script sin comillas (`cp ~/scripts/estado.sh ~/scripts/sin-comillas.sh` y sacale las comillas a `"$1"` y a `"$carpeta"`). Anotá qué esperás de cada uno con `~/prueba-estado/"precios viejos"` como argumento. En la versión sin comillas, contá antes cuántos operandos va a recibir `stat`: la línea usa `$carpeta` dos veces, y cada una se parte en el espacio. Corrélos, comprobá la cuenta con `bash -x ~/scripts/sin-comillas.sh ~/prueba-estado/"precios viejos"`, que muestra la línea de `stat` ya expandida, y explicá qué carpeta mostró cada uno.

**Para retomar:** guardá el script, las predicciones y las salidas con sus códigos.

## 3. Argumentos y códigos de salida (35 min)

1. Pasá `estado.sh` a la segunda versión de la lectura 2: las dos comprobaciones, los mensajes con `>&2`, `resultado=$?` y `exit "$resultado"`. Escribilo vos, sin mirar la lectura más que para comprobar al final.
2. **La tabla, antes de probar.** Armá una tabla con estos casos y, para cada uno, qué esperás en la pantalla, qué esperás en `informe.txt` y qué código de salida:
   - sin argumento;
   - con dos argumentos, `/srv/ferreteria /srv`;
   - con un archivo, `/srv/ferreteria/stock.txt`;
   - con una ruta que no existe, `/srv/ferretería`, con tilde;
   - con `~/prueba-estado/"precios viejos"`;
   - con una carpeta vacía: `mkdir ~/prueba-estado/vacia`;
   - con `/srv/ferreteria/pedidos`, con tu cuenta y sin `sudo`.

   Cada caso se corre así: `~/scripts/estado.sh <argumentos> > informe.txt; echo "salida: $?"; cat informe.txt`.
3. Comprobá cada fila. En la de la carpeta vacía y en la de `pedidos`, explicá de dónde sale el `*` del mensaje de error y por qué el código no es 0. Buscá en «Pathname Expansion» de `man bash` qué hace la opción `nullglob` y decidí si la usarías en este script, con una razón.
4. Para `pedidos`, compará el mensaje del script con el de `stat /srv/ferreteria/pedidos/prueba.txt` (si en la clase 9 creaste otro nombre, usá ese). ¿El script te dice si `pedidos` está vacía? ¿Qué prueba lo diría?
5. Escribí una línea que corra el informe y, solo si sale mal, escriba «revisar el informe», sin `if`. Probala con un caso que salga bien y con uno que salga mal.

**Para retomar:** guardá la tabla con predicciones y resultados, y la versión del script con la que la hiciste.

## 4. Quién lo corre (35 min)

1. Escribí `legibles.sh` como en la lectura 3, pero con las dos comprobaciones de argumentos de `estado.sh`, y con la cuenta en el encabezado. Dale `chmod u+x`.
2. **La tabla, antes de probar.** Armá una tabla con una fila por cada nombre de `/srv/ferreteria` y una columna por cada manera de correr el script: con tu cuenta, con `sudo`, con `sudo -u marta`, con `sudo -u tomas` y con `sudo -u lucia`. Escribí en cada casilla qué esperás que diga el script, o el error si esperás que no llegue a correr.
3. Probá primero `sudo -u tomas ~/scripts/legibles.sh /srv/ferreteria`. Si da «Permission denied», mirá con `namei -l ~/scripts/legibles.sh` los permisos de cada componente, el script incluido, y anotá cuál frena a Tomás y qué letra falta: él necesita la `x` en cada carpeta y la `r` y la `x` en el script. Fijate qué le dio `chmod u+x` y a quién. **No le cambies los permisos a tu carpeta personal ni al script.** Instalá una copia donde todas las cuentas puedan llegar, con la herramienta de la clase 9: `sudo install -o root -g root -m 755 ~/scripts/legibles.sh /usr/local/bin/legibles.sh`, y lo mismo con `estado.sh`. Explicá por qué con dueño root y 755 ninguna de las tres cuentas puede modificar la copia.
4. Comprobá cada columna de la tabla con la copia de `/usr/local/bin`. Marcá cada casilla en la que tu predicción falló y explicá por qué, con la clase que le toca a esa cuenta en cada componente.
5. Compará la columna de `sudo` con la de `sudo -u tomas`. Buscá en «Bypassing permission checks» de [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html) qué explica la columna de `sudo`.
6. **Lo que está abierto para todos.** Anotá qué esperás que devuelva este comando con `sudo` y con `sudo -u lucia`, y su código de salida en cada caso:

   ```sh
   find /srv/ferreteria -perm -o=w -exec stat -c '%A %a %U %G %n' {} +
   ```

   `-perm -o=w` elige lo que tiene la `w` para las demás cuentas. Corrélo de las dos maneras. ¿La salida vacía de Lucía demuestra que no hay nada abierto? Mirá el mensaje de error y el código.

**Para retomar:** guardá la tabla, las dos salidas de `find` con sus códigos y la salida de `namei`.

## 5. El informe de hoy (35 min)

Caso ficticio. Mientras armabas los scripts, el sobrino hizo dos cosas en el servidor de prueba «para que fuera más cómodo». Hacelas vos ahora, a mano, en tu máquina virtual. Antes, mirá que no exista ninguno de los dos destinos, ni siquiera como enlace, aunque esté roto: si alguno ya existe, pará y no corras estos comandos, porque cambiarían algo que no creaste vos.

```sh
sudo install -o marta -g ferreteria -m 644 /srv/ferreteria/sueldos.txt /srv/ferreteria/.sueldos.bak
sudo install -d -o marta -g ferreteria -m 777 "/srv/ferreteria/fotos de productos"
```

Marta te pide el informe de hoy de `/srv/ferreteria` con tus scripts y una recomendación. **Antes de correr nada**, escribí qué esperás que muestre cada uno de tus scripts y si el informe le avisaría a Marta de lo que hizo el sobrino. Después corré lo que haga falta, con la cuenta que elijas, y entregá:

- el informe que le darías a Marta, con la salida que respalda cada punto y la cuenta con la que se obtuvo;
- qué cambiarías en tus scripts para que el informe de mañana no dependa de que vos sepas lo que pasó hoy, y la prueba que muestra que el cambio funciona;
- qué le recomendarías hacer a Marta con cada cosa que encontraste (los scripts no cambian nada: decidilo vos y decí quién tendría que hacerlo);
- qué no podés saber con tu evidencia.

Cuando termines, deshacé a mano solo lo que creaste vos en este tramo, mirando antes que sean esos dos nombres: `sudo rm /srv/ferreteria/.sueldos.bak` y `sudo rmdir "/srv/ferreteria/fotos de productos"`.

**Para retomar:** guardá tu predicción, las salidas y el informe antes de abrir la solución.

> **Fuente:** [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), de The Missing Semester (MIT), tiene licencia CC BY-NC-SA 4.0: solo se enlaza. Las páginas de manual de Bash, `find` y `path_resolution` solo se enlazan. El caso y las consignas son propios.
