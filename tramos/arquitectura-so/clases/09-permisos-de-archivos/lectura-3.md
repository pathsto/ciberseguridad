# El log que no se crea

En la clase 7, la traza de `agenda`, el programa de turnos del consultorio de Sofía, terminaba con un `EACCES`, al abrir su log (archivo de registro), que quedó pendiente. Este bloque te da cuatro herramientas y tres datos para decidir vos qué pasó y cómo arreglarlo.

## Cuatro herramientas

| Comando | Qué muestra |
| --- | --- |
| `id` | Sin argumentos, la cuenta y los grupos con los que corre la shell; con una cuenta, los que tiene esa cuenta según el sistema |
| `ls -ld <carpeta>` | Los permisos de la carpeta misma, no de lo que tiene adentro |
| `namei -l <ruta>` | Cada componente de la ruta, desde `/`, con sus permisos, su dueño y su grupo; si un componente no existe, lo dice |
| `stat -c '%A %a %U %G %n' <ruta>` | Los permisos en letras y en octal, el dueño y el grupo |

## Tres datos que cambian la cuenta

- **Un grupo nuevo cuenta desde la sesión siguiente.** Un proceso hereda sus grupos de quien lo lanzó. Si root agrega una cuenta a un grupo, la shell que esa cuenta ya tenía abierta no se entera. En una prueba propia, después de `adduser lucia ferreteria`, `id lucia` ya mostraba `1003(ferreteria)`, pero en una sesión que Lucía había abierto antes, `id` seguía mostrando `groups=1002(lucia),100(users)` y `ls /srv/ferreteria/pedidos` seguía dando «Permission denied». En una sesión nueva, entró.
- **Root no pasa por los permisos de lectura y escritura.** Un proceso de root lee y escribe cualquier archivo. Para ejecutar, en cambio, alguna de las tres clases tiene que tener `x`: en la prueba propia, root corrió `./cierre.sh`, un script en `-rw-r-----`, y recibió «Permission denied».
- **Solo root cambia la dueña de un archivo.** La dueña puede cambiar los permisos y pasarle el archivo a otro de sus grupos, pero no a otra cuenta.

## Un caso para decidir

Caso ficticio, el de la clase 7. Sofía corre `agenda` con su cuenta. La última línea de la traza era esta:

```text
openat(AT_FDCWD, "/var/log/agenda.log", O_WRONLY|O_CREAT|O_APPEND, 0644) = -1 EACCES (Permission denied)
```

Quien mantiene la computadora junta esto (salidas de una prueba propia en Debian 13, con el número de la cuenta cambiado):

```text
$ id
uid=1000(sofia) gid=1000(sofia) groups=1000(sofia),100(users)
$ namei -l /var/log/agenda.log
f: /var/log/agenda.log
drwxr-xr-x root root /
drwxr-xr-x root root var
drwxr-xr-x root root log
                      agenda.log - No such file or directory
```

Y piensa en tres arreglos:

1. `sudo chmod 777 /var/log`
2. Correr `agenda` siempre con `sudo`.
3. Crear el archivo antes, vacío, con Sofía como dueña: `sudo install -o sofia -g sofia -m 640 /dev/null /var/log/agenda.log`.

En papel, sin seguir leyendo, anotá:

- por qué el kernel contestó `EACCES` y no `ENOENT`, si el archivo no existe, y qué letra de qué componente lo decide;
- cuál de los tres arreglos elegís y qué hace cada uno con las demás cuentas y los demás programas de la máquina;
- cómo comprobarías que tu arreglo funcionó;
- qué no prueban estas salidas.

Decidilo solo, sin ayuda: el chequeo pregunta por estos puntos.

## Para llevarte

- `ls -l` muestra el tipo y tres grupos de tres permisos: dueño, grupo y demás. Cada grupo es un número de 0 a 7: lectura 4, escritura 2, ejecución 1.
- El kernel le aplica a cada cuenta **una sola** clase: la del dueño si es la dueña, la del grupo si está en el grupo del archivo, y si no, la de las demás. Las clases no se suman.
- En un directorio, `r` lee la lista de nombres, `w` la cambia y `x` deja buscar un nombre y pasar. Cada carpeta de una ruta necesita su `x`; si falta, `EACCES`.
- Lo que cambia los bytes de un archivo lo decide el archivo; lo que cambia la lista de nombres lo decide la carpeta, y la `t` agrega que hay que ser el dueño.

> **Fuente:** que `id` sin argumentos muestra la identidad del proceso y con una cuenta la de esa cuenta, de [id(1)](https://man7.org/linux/man-pages/man1/id.1.html), sección «Description»; la salida de `namei -l`, de [namei(1)](https://man7.org/linux/man-pages/man1/namei.1.html); los formatos `%A`, `%a`, `%U` y `%G`, de [stat(1)](https://man7.org/linux/man-pages/man1/stat.1.html); que los grupos se heredan con `fork` y se conservan con `execve`, de [credentials(7)](https://man7.org/linux/man-pages/man7/credentials.7.html), sección «User and group identifiers»; que root saltea los controles de lectura y escritura pero necesita al menos una `x` para ejecutar, de [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html), sección «Bypassing permission checks: superuser and capabilities»; quién puede cambiar dueño y grupo, de [chown(2)](https://man7.org/linux/man-pages/man2/chown.2.html), sección «Description»; la opción `-o`, `-g` y `-m` de `install`, de [install(1)](https://man7.org/linux/man-pages/man1/install.1.html). Las páginas de manual solo se enlazan y se resumen con palabras propias. El caso de Sofía viene de la clase 7 y es propio; las salidas son de pruebas propias.
