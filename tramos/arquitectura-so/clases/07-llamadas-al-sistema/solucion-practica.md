# Una resolución de referencia

Los números de tu máquina virtual van a ser otros: los PID, cuántos bytes pide `cat` y lo que tenga tu archivo. Lo que tiene que coincidir es el orden de las llamadas, el descriptor que recibe tu archivo, lo que devuelve cada `read` y por qué.

## 1. El libro

- **§6.2.** Si un proceso en modo usuario intenta una entrada y salida, la CPU genera una excepción y el sistema operativo probablemente lo termina (página 3). La tabla de traps la arma el kernel **al arrancar**, todavía en modo kernel, con una instrucción que también es privilegiada (páginas 4 y 6). El programa pide un número y no una dirección porque, si pudiera saltar a cualquier lugar del kernel, podría saltear un control de permisos; el número es un nivel de indirección que protege (página 6). En el recuadro «Tip: Be wary of user inputs in secure systems», el kernel tiene que rechazar un argumento que apunte a su propia memoria: si no, un proceso podría leer la memoria del kernel y, con ella, la de los demás.
- **§39.3 y §39.4.** Un descriptor es un entero, propio de cada proceso, que sirve para leer o escribir un archivo abierto; el sistema lo guarda en una tabla del proceso (página 4). El primer `open` devuelve 3 porque cada proceso ya tiene abiertos el 0 (entrada estándar), el 1 (salida estándar) y el 2 (salida de errores) (página 6).
- **§39.5.** La primera tabla abre un archivo de 300 bytes y lo lee de a 100: `open` devuelve 3 con offset 0; tres `read` devuelven 100 y dejan el offset en 100, 200 y 300; el cuarto `read` devuelve 0 y el offset queda en 300; `close` devuelve 0. Es la misma cuenta de la fórmula: $\lceil 300/100 \rceil + 1 = 4$.
- **§39.7.** `write` le dice al sistema de archivos «guardá esto en algún momento»: por rendimiento, el sistema lo deja un tiempo en memoria (el libro da como ejemplo 5 o 30 segundos) antes de mandarlo al dispositivo. `fsync` fuerza a escribir en el disco los datos pendientes de ese archivo y vuelve recién cuando terminó.

## 2. Tu archivo, tu programa

Con `propio.txt` de la consigna, que tiene 23 bytes porque cada `í` ocupa 2, `cat` muestra para tu archivo:

```text
openat(AT_FDCWD, "propio.txt", O_RDONLY) = 3
read(3, "una l\303\255nea\notra l\303\255nea\n", 262144) = 23
write(1, "una l\303\255nea\notra l\303\255nea\n", 23una línea
otra línea
) = 23
read(3, "", 262144)                     = 0
close(3)                                = 0
```

- Antes aparecen las líneas del cargador (`ld.so.cache`, `libc.so.6`) y de los datos de idioma. Si las esperabas para tu archivo, no: son de cualquier programa.
- `strace` muestra la `í` como `\303\255`, sus dos bytes en octal.
- El 262144 es de nuestra prueba; en tu máquina virtual puede ser otro número. Lo que no cambia es que el primer `read` trae todo el archivo y el segundo devuelve 0.
- Con `cat propio.txt > copia.txt`, en nuestra prueba con GNU coreutils 9.7 no hubo `read` ni `write`: hubo dos `copy_file_range(3, NULL, 1, NULL, ...)`, la primera devolvió 23 y la segunda, 0. Según su página de manual, `copy_file_range` copia datos entre dos descriptores dentro del kernel, sin pasarlos por la memoria del programa. La regla del 0 al final sigue valiendo.

**La cuenta con `leer`.** Con $n = 23$ y $b = 4$, la fórmula da $\lceil 23/4 \rceil + 1 = 6 + 1 = 7$, y la prueba propia dio:

```text
openat(AT_FDCWD, "propio.txt", O_RDONLY) = 3
read(3, "una ", 4)                      = 4
read(3, "l\303\255n", 4)                = 4
read(3, "ea\no", 4)                     = 4
read(3, "tra ", 4)                      = 4
read(3, "l\303\255n", 4)                = 4
read(3, "ea\n", 4)                      = 3
read(3, "", 4)                          = 0
close(3)                                = 0
```

Un `read` puede cortar una letra por la mitad, como `l\303\255n`: `read` cuenta bytes, no letras. Con 23 bytes, el único $b$ mayor que 1 que divide a $n$ es 23: con `./leer propio.txt 23`, la fórmula da $1 + 1 = 2$, un `read` de 23 y uno de 0. Si elegiste otro archivo, la comprobación es la misma: cuando $b$ divide a $n$, ningún `read` trae menos de $b$ antes del 0. Cada `read` es la condición del `while`; cada `write`, su cuerpo; `openat` es `open(argv[1], O_RDONLY)` y `close` es `close(fd)`.

**Dos errores.**

```text
openat(AT_FDCWD, "no-existe.txt", O_RDONLY) = -1 ENOENT (No such file or directory)
open: No such file or directory
```

```text
openat(AT_FDCWD, "cerrado.txt", O_RDONLY) = -1 EACCES (Permission denied)
open: Permission denied
```

`ENOENT` dice que el archivo no está; `EACCES`, que está pero tu cuenta no tiene permiso para leerlo. El texto de `leer` sale de `perror`, que traduce el número guardado en `errno`. Los dos los decide el kernel, al atender `openat`: `leer` solo se entera por el -1.

Como root, el segundo caso no da error: `leer` muestra el archivo. Según capabilities(7), un proceso con la capability (capacidad) `CAP_DAC_OVERRIDE`, que root tiene, saltea los controles de permiso de lectura, escritura y ejecución. Lo que cambia es lo que el kernel decide permitirle a esa cuenta, no el modo de la CPU: `leer` sigue en modo usuario y sigue pidiendo con `openat`. Si no usás `sudo`, este punto queda sin probar.

## 3. Esperas e hijos

En nuestra prueba, con 3 segundos en lugar de 20, `ps` mostró `S` y el primer `read` del archivo terminó con `= 6 <2.990280>`: estuvo casi tres segundos adentro de la llamada, esperando que el `echo` escribiera en el pipe. Con 20, vas a ver un número cercano a 20 (menos lo que tardaste en arrancar). `S` es el estado dormido de la clase 4: bloqueado, esperando un evento, sin usar la CPU. Antes aparecen los `read` del cargador, con tiempos muy chicos.

La traza del hijo, de una prueba propia:

```text
execve("/usr/bin/bash", ["bash", "-c", "./leer propio.txt 100 > /dev/nul"...], 0x7ffebcce7b38 /* 71 vars */) = 0
clone(child_stack=NULL, flags=CLONE_CHILD_CLEARTID|CLONE_CHILD_SETTID|SIGCHLDstrace: Process 3714761 attached
, child_tidptr=0x7b9c1f823a10) = 3714761
[pid 3714760] wait4(-1 <unfinished ...>
[pid 3714761] execve("./leer", ["./leer", "propio.txt", "100"], 0x64243841cd00 /* 71 vars */) = 0
[pid 3714761] +++ exited with 0 +++
<... wait4 resumed>, [{WIFEXITED(s) && WEXITSTATUS(s) == 0}], 0, NULL) = 3714761
fin
+++ exited with 0 +++
```

(Recortamos dos líneas antes de `fin`: la señal `SIGCHLD` que avisa al padre y un `wait4` que devuelve `ECHILD`, porque ya no quedan hijos.)

- La primera línea es el propio `strace` lanzando `bash` con `execve`.
- `clone(... SIGCHLD ...) = 3714761` es el `fork` de la clase 6: crea el hijo y le devuelve al padre su PID. Aparece `clone` porque, según fork(2), la función `fork` de la biblioteca de C no usa la llamada al sistema `fork` sino `clone`, con opciones que dan el mismo efecto. En otra versión podría aparecer `clone3`.
- `[pid 3714761] execve("./leer", ...) = 0` es el `exec`: el hijo cambia de programa y conserva su PID, el 3714761, que es el de `leer`.
- `wait4` es el padre, el 3714760, esperando: queda `<unfinished ...>` mientras el hijo corre y vuelve (`resumed`) con el PID del hijo que terminó. Después `bash` escribe `fin`.

## 4. El informe de Rocío

- **«La segunda lectura devolvió 0: falló.» No la firmaría.** Según read(2), 0 indica el final del archivo; un error sería -1, con su nombre en la traza. Es lo mismo que viste con tus `read` del tramo 2. Lo que firmaría: «La primera lectura trajo 1200 bytes y la segunda devolvió 0: se leyó el archivo entero.» No puedo comprobar desde mi máquina virtual que `ventas.txt` tenga 1200 bytes: haría falta `wc -c` en la computadora de Rocío.
- **«No aparece ninguna llamada para pedir la hora: la fecha está escrita en el programa.» No la firmaría.** Según vdso(7), las llamadas que el vDSO resuelve no aparecen en la traza, y las que consultan la hora están entre ellas. La prueba mínima: `strace -e trace=clock_gettime,gettimeofday,time date` muestra la fecha y ninguna de esas llamadas; en nuestra prueba solo apareció `+++ exited with 0 +++`. Tampoco filtró Rocío esas llamadas: con `-e trace=openat,read,write,close` no aparecerían aunque se hicieran. Lo que firmaría: «La traza no dice de dónde sale la fecha.» Para saberlo hay que mirar el código de `respaldo` o cambiar la hora de una máquina de prueba y ver si cambia el nombre.
- **«`write` devolvió 1200 y `close` dio 0: la copia quedó guardada en el pendrive.» No la firmaría.** `write` = 1200 dice que el kernel aceptó los 1200 bytes; según §39.7 del libro, el sistema puede tenerlos en memoria un tiempo antes de mandarlos al dispositivo, y close(2) advierte en «Caveats» que un `close` exitoso no garantiza que los datos estén en el disco. En la traza no hay ningún `fsync`. Lo que firmaría: «El kernel aceptó la copia entera. Para asegurar que esté en el pendrive antes de sacarlo, `respaldo` tendría que llamar a `fsync` sobre el descriptor 4, o hay que forzar la escritura con `sync` antes de sacarlo.» Desde mi máquina virtual no puedo comprobar si los datos llegaron al pendrive de Rocío.

Las tres tienen el mismo error de fondo: leer en la traza más de lo que dice. Una traza muestra qué pidió el programa y qué le contestó el kernel; no muestra lo que no pidió, lo que resolvió sin entrar al kernel ni lo que el kernel hace después.

> **Fuente:** las páginas del libro son las de los PDF de [§6.2](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-mechanisms.pdf) y del [capítulo 39](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf) de *Operating Systems: Three Easy Pieces*, versión 1.10, que solo se enlaza (sin licencia abierta) y se resume. Lo que devuelve `read`, de [read(2)](https://man7.org/linux/man-pages/man2/read.2.html), sección «Return value»; la copia dentro del kernel, de [copy_file_range(2)](https://man7.org/linux/man-pages/man2/copy_file_range.2.html), sección «Description»; `CAP_DAC_OVERRIDE`, de [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html), sección «Capabilities list»; que `fork` usa `clone`, de [fork(2)](https://man7.org/linux/man-pages/man2/fork.2.html), subsección «C library/kernel differences»; el vDSO, de [vdso(7)](https://man7.org/linux/man-pages/man7/vdso.7.html); que `close` no garantiza la escritura en el disco, de [close(2)](https://man7.org/linux/man-pages/man2/close.2.html), sección «Caveats»; qué hace `sync`, de [sync(2)](https://man7.org/linux/man-pages/man2/sync.2.html), sección «Description». Las páginas de manual solo se enlazan y se resumen con palabras propias. Las trazas son de pruebas propias, en Linux con GNU coreutils 9.7, la versión de Debian 13; el caso de Rocío es propio.
