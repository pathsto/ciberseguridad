# El disco que no se vacía

En la apertura, borrar el archivo grande alcanzó para que `df` bajara del 100 % al 10 %. Este bloque te da cuatro herramientas para mirar un disco lleno y un caso en el que borrar no alcanzó, para que decidas vos.

## Cuatro herramientas

| Comando | Qué muestra |
| --- | --- |
| `df -h /` | Cuánto espacio está usado y libre en el sistema de archivos donde está `/`, según el propio sistema de archivos |
| `du -sh /var/log` | Cuánto suman los archivos que encuentra al recorrer `/var/log` y sus subdirectorios |
| `ls -l /proc/<PID>/fd` | Cada descriptor abierto del proceso, como un enlace simbólico a la ruta que tenía el archivo al abrirlo (clase 6) |
| `stat -L /proc/<PID>/fd/<N>` | Con `-L`, `stat` sigue ese enlace y muestra el inode del archivo abierto: su número, su tamaño y sus enlaces |

En una prueba propia, un proceso tenía abierto un archivo cuyo único nombre se borró después con `rm`. Así se veía su descriptor en `/proc`:

```text
lr-x------ 1 ana ana 64 Dec 19 02:28 3 -> /home/ana/prueba/ventas-viejas.log (deleted)
```

Linux muestra la ruta que tenía el archivo y le agrega ` (deleted)`.

## Un caso para decidir

Caso ficticio. La máquina de la ferretería corre `caja`, el programa del punto de venta, que escribe cada venta en su log (archivo de registro), `/var/log/caja.log`. Un día aparece «No space left on device». El sobrino de la dueña hace lo mismo que en el video y borra el archivo grande, pero el disco sigue lleno. Quien mantiene la máquina junta esto (salidas armadas para el caso, con el formato de las de una prueba propia):

```text
$ df -h /
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        20G   20G     0 100% /
$ sudo rm /var/log/caja.log
$ df -h /
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1        20G   20G     0 100% /
$ sudo du -sh /var/log
41M     /var/log
$ pgrep caja
812
$ sudo ls -l /proc/812/fd
lr-x------ 1 root root 64 Dec 19 09:10 0 -> /dev/null
l-wx------ 1 root root 64 Dec 19 09:10 1 -> /dev/null
l-wx------ 1 root root 64 Dec 19 09:10 2 -> /dev/null
l-wx------ 1 root root 64 Dec 19 09:10 3 -> /var/log/caja.log (deleted)
$ sudo stat -L -c '%i %h %s' /proc/812/fd/3
131090 0 18253611008
```

En papel, sin seguir leyendo, anotá:

- por qué `df` no bajó después del `rm`, y qué dicen los tres números de la última línea;
- por qué `du` no ve los gigas que faltan;
- qué harías para recuperar el espacio, qué mirarías antes de hacerlo y qué pasa con las ventas que `caja` siga escribiendo;
- qué no prueban estas salidas, aunque las leas enteras.

Decidilo solo, sin ayuda: el chequeo pregunta por estos puntos.

## Para llevarte

- Para Linux, un nombre es una entrada de un directorio que apunta a un número de inode. El inode guarda todo lo demás: tamaño, dueño, fechas, dónde están los bytes y cuántos nombres tiene.
- Una ruta se resuelve de a un componente, desde la raíz o desde el directorio actual; si un componente falta, el kernel da `ENOENT`, y si no es un directorio y la ruta sigue, `ENOTDIR`.
- `ln` agrega un nombre al mismo inode y `rm` quita uno. El archivo desaparece recién cuando no le quedan nombres ni descriptores abiertos. Un enlace simbólico guarda una ruta y puede quedar colgado.
- Las llamadas que usan `ln`, `rm` y `mv` (`linkat`, `unlinkat` y `renameat2`) cambian entradas de directorios y números de enlaces: ninguna copia los bytes de un archivo.

> **Fuente:** qué muestra `df`, de [df(1)](https://man7.org/linux/man-pages/man1/df.1.html), sección «Description»; qué suma `du`, de [du(1)](https://man7.org/linux/man-pages/man1/du.1.html), sección «Description»; los enlaces de `/proc/<PID>/fd`, de [proc_pid_fd(5)](https://man7.org/linux/man-pages/man5/proc_pid_fd.5.html); la opción `-L` de `stat`, de [stat(1)](https://man7.org/linux/man-pages/man1/stat.1.html). Las páginas de manual solo se enlazan y se resumen con palabras propias. Que Linux agrega ` (deleted)` sale de una prueba propia, con el nombre de la cuenta y la carpeta cambiados. El caso de la ferretería y sus salidas son propios.
