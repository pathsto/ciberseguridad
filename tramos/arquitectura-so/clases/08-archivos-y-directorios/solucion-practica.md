# Una resolución de referencia

Los números de tu máquina virtual van a ser otros: cada inode, y cuántos enlaces tiene `/`. Lo que tiene que coincidir son las relaciones: qué número se repite en qué entrada, cuántos enlaces tiene cada nombre y por qué. Las salidas de abajo son de una prueba propia en ext4, con GNU coreutils 9.7, el mismo paquete de Debian 13.

## 1. El libro

- **§39.1 (páginas 1 y 2).** El nombre de bajo nivel de un archivo es su número de inode. Un directorio también tiene número de inode, y su contenido es una lista de pares (nombre legible, nombre de bajo nivel). El árbol empieza en la raíz, `/`, y una ruta absoluta nombra cada directorio desde la raíz, separados por `/`. En la figura 39.1, los dos archivos que se llaman `bar.txt` son `/foo/bar.txt` y `/bar/foo/bar.txt`: el mismo nombre en dos directorios distintos.
- **§39.10 y §39.14 (páginas 15 a 20).** Crear un archivo es hacer dos cosas: armar el inode y enlazar un nombre a ese inode en un directorio. `rm` usa `unlink` porque lo que hace es quitar ese enlace y restarle 1 al contador de referencias del inode; recién cuando el contador llega a 0 el sistema de archivos libera el inode y sus bloques. El libro no habla en esta sección de los archivos abiertos: eso lo agrega unlink(2).
- **§39.11 (página 16).** Un directorio vacío tiene dos entradas: `.`, que se refiere a sí mismo, y `..`, que se refiere a su padre.
- **§39.15 (páginas 20 a 22).** `file2` ocupa 4 bytes porque un enlace simbólico guarda como datos la ruta del archivo al que apunta, y `file` tiene 4 letras. Si se borra `file`, el enlace apunta a una ruta que ya no existe: una referencia colgada.
- **§40.6, «Reading A File From Disk» (página 11).** Todo recorrido empieza en la raíz, y para leer un inode hay que saber su número, que se encuentra en el directorio padre. La raíz no tiene padre, así que su número tiene que ser conocido al montar el sistema de archivos: en la mayoría de los sistemas de archivos de Unix es el 2.

## 2. Nombres e inodes en tu máquina

```text
$ ls -ai
4254836 .
4254835 ..
4254838 pedidos
4254837 precios
4254839 stock.txt
$ ls -ai pedidos
4254838 .
4254836 ..
$ ls -ai precios
4254837 .
4254836 ..
4254840 lista.txt
```

- El `.` de `pedidos` (4254838) es el número que tiene `pedidos` en la lista de `ferreteria`; el `.` de `precios` (4254837), el de `precios`. Los dos `..` (4254836) son el `.` de `ferreteria`. Cada número que se repite es un inode nombrado por dos entradas de directorios distintos.
- El `..` de `ferreteria` (4254835) es tu carpeta personal: lo comprobás con `ls -id ~`.

```text
$ stat -c '%i %h %F %n' / . precios pedidos stock.txt
2 21 directory /
4254836 4 directory .
4254837 2 directory precios
4254838 2 directory pedidos
4254839 1 regular file stock.txt
```

- `/` es el inode 2, como dice §40.6. Sus enlaces dependen de cuántos directorios tenga la raíz de tu máquina: con la fórmula, 21 son $2 + 19$; contalos con `find / -maxdepth 1 -mindepth 1 -type d | wc -l`, que no cuenta los enlaces simbólicos a directorios que pueda haber en `/`. En la prueba propia dio 19.
- `ferreteria` tiene $2 + 2 = 4$; `precios` y `pedidos`, $2 + 0 = 2$, porque los archivos no suman; `stock.txt`, 1.

**La ruta a mano**, con `precios/../pedidos/../stock.txt`: arranca en el directorio actual, 4254836; `precios` lleva a 4254837; `..` vuelve a 4254836; `pedidos` lleva a 4254838; `..` vuelve a 4254836; `stock.txt` es 4254839, un archivo común. La traza muestra una sola llamada, `openat(AT_FDCWD, "precios/../pedidos/../stock.txt", O_RDONLY) = 3`: los pasos los hace el kernel adentro.

**Los errores.**

```text
openat(AT_FDCWD, "facturas/enero.txt", O_RDONLY) = -1 ENOENT (No such file or directory)
openat(AT_FDCWD, "stock.txt/enero", O_RDONLY) = -1 ENOTDIR (Not a directory)
openat(AT_FDCWD, "precios", O_RDONLY)   = 3
read(3, 0x72be45292000, 262144)         = -1 EISDIR (Is a directory)
```

`facturas` no está en `ferreteria`: `ENOENT` en el primer componente. `stock.txt` está, pero es un archivo y la ruta sigue: `ENOTDIR`. Con `precios`, `openat` funciona, porque un directorio se puede abrir, pero `read` falla con `EISDIR`: un directorio no se lee como un archivo, porque su formato es del sistema de archivos (§39.11). `ls` lo lee con otra llamada:

```text
openat(AT_FDCWD, "precios", O_RDONLY|O_NONBLOCK|O_CLOEXEC|O_DIRECTORY) = 3
getdents64(3, 0x5e3589d73d90 /* 3 entries */, 32768) = 80
getdents64(3, 0x5e3589d73d90 /* 0 entries */, 32768) = 0
```

Según getdents(2), la llamada lee varias entradas del directorio abierto en el descriptor: acá trajo tres (`.`, `..` y `lista.txt`) y la segunda devolvió 0, el final, como `read` en la clase 7.

## 3. Enlaces y borrado

```text
$ ln stock.txt respaldo.txt
$ stat -c '%i %h %s %n' stock.txt respaldo.txt
4254839 2 24 stock.txt
4254839 2 24 respaldo.txt
$ echo 'clavos 70' >> stock.txt
$ cat respaldo.txt
tornillos 40
tuercas 25
clavos 70
$ strace -e trace=unlinkat rm stock.txt
unlinkat(AT_FDCWD, "stock.txt", 0)      = 0
$ stat -c '%i %h %s %n' respaldo.txt
4254839 1 34 respaldo.txt
```

`respaldo.txt` no es una copia: es otro nombre del mismo inode. Por eso muestra la línea nueva, y por eso sobrevive al `rm` con los 34 bytes (24 más los 10 de `clavos 70` y su fin de línea): `rm` quitó un nombre y el contador bajó de 2 a 1. Si la dueña quería poder volver atrás, necesitaba `cp`, que crea otro inode con otros bytes. Después de `mv respaldo.txt stock.txt`, el inode sigue siendo 4254839: dentro de un mismo sistema de archivos, `mv` usa `renameat2`, que cambia la entrada y no toca el inode:

```text
renameat2(AT_FDCWD, "stock.txt", AT_FDCWD, "stock2.txt", RENAME_NOREPLACE) = 0
```

**El enlace colgado.**

```text
$ stat -c '%i %h %F %s %N' pedidos/atajo
4254841 1 symbolic link 12 'pedidos/atajo' -> '../stock.txt'
$ mv stock.txt stock-dic.txt
$ cat pedidos/atajo
cat: pedidos/atajo: No such file or directory
$ ln pedidos pedidos2
ln: pedidos: hard link not allowed for directory
```

12 bytes, los 12 caracteres de `../stock.txt`. La ruta se resuelve desde `pedidos`, donde está el enlace: `..` lleva a `ferreteria`. Al renombrar `stock.txt`, esa ruta ya no lleva a nada y abrir el enlace da `ENOENT`. `ln` rechaza el enlace duro a un directorio: la llamada `linkat` devuelve `EPERM`.

**Los enlaces de un directorio.** Con `enero`, `febrero` y `marzo`, `pedidos` tiene $2 + 3 = 5$; `ferreteria` sigue en $2 + 2 = 4$, porque sus subdirectorios siguen siendo `precios` y `pedidos`. `atajo` es un enlace simbólico, no un directorio: no suma.

**El archivo borrado y abierto.** En la prueba propia, con un archivo de 200 MB:

```text
$ df -m --output=used ~
  Used
394540
$ rm ventas-viejas.log
$ df -m --output=used ~
  Used
394540
lr-x------ 1 ana ana 64 Dec 19 02:28 3 -> /home/ana/prueba/ventas-viejas.log (deleted)
$ stat -L -c '%i %h %s' /proc/3900298/fd/3
10812049 0 209715200
$ kill 3900298
$ df -m --output=used ~
  Used
394340
```

Después del `rm`, `df` no cambió: el inode no tiene nombres (0 enlaces) pero `tail` lo tiene abierto en el descriptor 3, y unlink(2) dice que el archivo sigue existiendo hasta que se cierra el último descriptor. Al terminar `tail`, el kernel cerró sus descriptores y `df` bajó 200 MB. Con tu archivo de 100 MB, el salto es de unos 100. Lo que no prueba: que el espacio se haya liberado en el momento exacto del `kill` y no un poco después, ni que no haya otros archivos en la misma situación.

## 4. El informe de Tomás

Con el programa de prueba de la consigna, en la prueba propia:

```text
$ ( i=0; while [ $i -lt 6 ]; do i=$((i+1)); echo "venta $i"; sleep 1; done ) >> ventas.log &
$ stat -c '%i %n' ventas.log
10812049 ventas.log
$ mv ventas.log ventas.log.1
$ ls -l /proc/<PID>/fd/1
... 1 -> /home/ana/prueba/ventas.log.1
$ ls
ventas.log.1
$ cat ventas.log.1
venta 1
...
venta 6
$ stat -c '%i %n' ventas.log.1
10812049 ventas.log.1
```

1. **Equivocada.** `caja` nunca intentó crear un `caja.log` nuevo: lo abrió al arrancar y escribe por su descriptor, que apunta al inode, no al nombre. Según rename(2), los descriptores abiertos sobre el nombre viejo no se ven afectados. La prueba lo muestra: el programa siguió escribiendo y todo quedó en `ventas.log.1`, sin ningún error de permisos. Darle permiso de escritura a `/var/log` no cambia nada y abre la carpeta a quien no corresponde. En `caja` de verdad, `strace -p <PID>` mostraría `write` sobre el mismo descriptor y ningún `openat`.
2. **Equivocada.** `mv` dentro del mismo sistema de archivos no copia nada: usa `renameat2`, que cambia una entrada del directorio. Las ventas de hoy están en `caja.log.1` porque `caja` las sigue escribiendo en ese inode, que ahora se llama así.
3. **Correcta.** Es el mismo inode con otro nombre: la prueba muestra 10812049 antes y después del `mv`.
4. **Equivocada, y peor.** Con `cp` y `rm`, `caja.log.1` es otro inode con una copia de lo que había, y el `rm` le quita el único nombre al inode que `caja` tiene abierto. `caja` sigue escribiendo ahí, en un archivo sin nombre: las ventas nuevas no aparecen en ningún archivo que se pueda abrir por su ruta y el espacio no se libera, como en el caso del bloque 3. Tampoco aparece un `caja.log` nuevo, por la misma razón que en la afirmación 1.

**Lo que haría en lugar del script:** después del `mv`, hacer que `caja` cierre y vuelva a abrir su log, reiniciándolo en un momento sin ventas o con la señal o la opción que tenga para eso, si su manual la documenta. Si `caja` no puede reabrir el log, usar logrotate con `copytruncate`, que copia el archivo y deja el original en 0 bytes sin cambiarle el nombre: su página de manual dice que existe justamente para los programas que no pueden cerrar su log y seguirían escribiendo en el viejo, y advierte que entre la copia y el vaciado se pueden perder algunas líneas. Después, comprobar que `caja.log` vuelve a crecer y `caja.log.1` no.

**Lo que no se puede comprobar desde la máquina virtual:** cómo abre su log el `caja` real (si lo abre con `O_APPEND`, si lo reabre al recibir alguna señal) y si se puede reiniciar sin cortar una venta: eso sale de su manual o de una traza en la máquina de la ferretería.

> **Fuente:** el libro *Operating Systems: Three Easy Pieces* solo se enlaza (sin licencia abierta); las páginas y secciones están citadas en cada punto. Que el archivo abierto sigue existiendo, de [unlink(2)](https://man7.org/linux/man-pages/man2/unlink.2.html), sección «Description»; que los descriptores abiertos no se ven afectados por un renombre, de [rename(2)](https://man7.org/linux/man-pages/man2/rename.2.html), sección «Description»; qué hace `getdents64`, de [getdents(2)](https://man7.org/linux/man-pages/man2/getdents.2.html); `EISDIR`, de [read(2)](https://man7.org/linux/man-pages/man2/read.2.html), sección «Errors»; `copytruncate`, de [logrotate(8)](https://man7.org/linux/man-pages/man8/logrotate.8.html). Las páginas de manual solo se enlazan y se resumen con palabras propias. Las salidas son de pruebas propias, con el nombre de la cuenta y las carpetas cambiados.
