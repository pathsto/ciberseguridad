# Lo que el programa no puede hacer solo

## Un archivo en la pantalla

Caso ficticio. En la máquina virtual con Debian, la dueña de la ferretería tiene un archivo de 24 bytes con el stock:

```text
$ cat stock.txt
tornillos 40
tuercas 25
```

`cat` es un proceso como los de la clase 4: sus instrucciones corren en la CPU, una detrás de otra. Pero el archivo está en el disco, y para leer un disco hay que darle órdenes a un dispositivo. ¿Lo hacen las instrucciones de `cat`?

## Dos modos de la CPU

Si cualquier programa pudiera darle órdenes al disco, podría leerlo entero, también los archivos de otras personas, y ningún permiso serviría de nada. Por eso la CPU tiene, por lo menos, dos modos de trabajo:

- En **modo usuario** (*user mode*) corren los programas. Lo que pueden hacer está limitado: si una instrucción intenta, por ejemplo, darle una orden de entrada y salida a un dispositivo, la CPU genera una excepción y el sistema operativo probablemente termina el proceso.
- En **modo kernel** (*kernel mode*) corre el **kernel** (el núcleo del sistema operativo). Ahí se puede todo: dar órdenes a los dispositivos y ejecutar las instrucciones restringidas.

Windows funciona igual. Su documentación dice que las aplicaciones corren en modo usuario y los componentes centrales del sistema, en modo kernel; que cada aplicación recibe su propio espacio de direcciones virtual y su propia tabla de handles, los números con los que nombra lo que tiene abierto; y que un proceso en modo usuario no puede usar las direcciones virtuales reservadas para el sistema operativo.

## La llamada al sistema

Entonces, ¿cómo lee `cat` el archivo? Le pide al kernel que lo haga. Ese pedido es una **llamada al sistema** (*system call*): la forma en que un programa usa lo que el kernel ofrece, como abrir y leer archivos, crear procesos o pedir memoria.

Una llamada al sistema se hace con una instrucción especial, la **instrucción trap** (trampa). En la CPU de tu máquina virtual, una x86-64, se llama `syscall`. Esa instrucción hace dos cosas a la vez: salta al kernel y sube la CPU a modo kernel. El kernel hace el trabajo, si está permitido, y vuelve con otra instrucción, la de **return-from-trap** (retorno del trap), que baja otra vez a modo usuario y sigue el programa justo después del trap.

¿A qué dirección salta? No la elige el programa. Al arrancar la máquina, todavía en modo kernel, el sistema operativo le dice a la CPU qué código correr ante cada evento: una tecla, un disco que terminó, una llamada al sistema. Esa lista es la **tabla de traps** (*trap table*), y la instrucción que la configura solo se puede ejecutar en modo kernel. El programa solo elige **qué** pide: pone un número de llamada en un registro, sus argumentos en otros y ejecuta el trap. El kernel mira el número, comprueba que sea válido y ejecuta el código que le corresponde. Si un programa pudiera saltar a cualquier lugar del kernel, podría caer justo después de un control de permisos.

El kernel también desconfía de los argumentos. Si un programa le pide escribir lo que hay en una dirección que pertenece al kernel, tiene que rechazarlo: si no, cualquier proceso podría leer la memoria del kernel, y con ella la de los demás procesos.

## La biblioteca en el medio

Casi nunca un programa escribe la instrucción trap. Llama a una función de la biblioteca de C, que **envuelve** la llamada al sistema: copia los argumentos en los registros que corresponden, ejecuta el trap y, a la vuelta, acomoda el resultado. Muchas veces la función se llama igual que la llamada al sistema, pero no siempre: la función `open` de la biblioteca de C de Linux usa la llamada al sistema `openat`. Y una función como `printf` hace mucho trabajo propio, como armar el texto con sus formatos, antes de terminar en una llamada `write`.

```mermaid
sequenceDiagram
  accTitle: Una llamada al sistema, de ida y vuelta
  accDescr: El programa cat llama a la función read de la biblioteca de C. La biblioteca pone el número de la llamada y sus argumentos en registros y ejecuta la instrucción syscall. La CPU pasa a modo kernel y salta a la dirección de la tabla de traps. El kernel comprueba el pedido, lee el archivo y devuelve la cantidad de bytes. La CPU vuelve a modo usuario y la biblioteca le entrega el resultado a cat.
  participant P as cat (modo usuario)
  participant B as Biblioteca de C
  participant N as Kernel (modo kernel)
  P->>B: read(3, buf, 262144)
  B->>N: número de read en un registro, syscall
  Note over N: Comprueba el pedido y lee el archivo
  N-->>B: 24, con return-from-trap
  B-->>P: devuelve 24
```

## Un caso resuelto: la traza de `cat`

La herramienta `strace` muestra las llamadas al sistema de un programa mientras corre: cada línea trae el nombre de la llamada, sus argumentos entre paréntesis y, después del `=`, lo que devolvió. Con `-e trace=` se eligen qué llamadas mostrar. Esta es la salida de una prueba propia, con el mismo `cat` que trae Debian 13 (GNU coreutils 9.7):

```text
$ strace -e trace=openat,read,write,close cat stock.txt
openat(AT_FDCWD, "/etc/ld.so.cache", O_RDONLY|O_CLOEXEC) = 3
close(3)                                = 0
openat(AT_FDCWD, "/usr/lib/x86_64-linux-gnu/libc.so.6", O_RDONLY|O_CLOEXEC) = 3
read(3, "\177ELF\2\1\1\3\0\0\0\0\0\0\0\0\3\0>\0\1\0\0\0 \250\2\0\0\0\0\0"..., 832) = 832
close(3)                                = 0
openat(AT_FDCWD, "/usr/lib/locale/locale-archive", O_RDONLY|O_CLOEXEC) = 3
close(3)                                = 0
openat(AT_FDCWD, "stock.txt", O_RDONLY) = 3
read(3, "tornillos 40\ntuercas 25\n", 262144) = 24
write(1, "tornillos 40\ntuercas 25\n", 24tornillos 40
tuercas 25
) = 24
read(3, "", 262144)                     = 0
close(3)                                = 0
close(1)                                = 0
close(2)                                = 0
+++ exited with 0 +++
```

1. **Las primeras siete líneas no son de `cat`.** Antes de que empiece `main`, el cargador de programas de Linux (`ld.so`) busca en `/etc/ld.so.cache` dónde está la biblioteca de C, la abre (`libc.so.6`) y lee su encabezado; después, `cat` abre los datos de idioma (`locale-archive`). Son llamadas al sistema como cualquier otra.
2. **`openat(AT_FDCWD, "stock.txt", O_RDONLY) = 3`.** `cat` le pide al kernel abrir `stock.txt` solo para leer. `AT_FDCWD` dice que la ruta se busca desde la carpeta actual. El kernel devuelve un número, el 3: con ese número `cat` se va a referir al archivo de ahora en más.
3. **`read(3, "tornillos 40\ntuercas 25\n", 262144) = 24`.** «Del archivo 3, leé hasta 262144 bytes.» El kernel devuelve 24, los bytes que leyó, y `strace` muestra entre comillas lo que quedó en la memoria de `cat`, con `\n` en cada fin de línea. Cuántos bytes pide `cat` depende del sistema: en tu máquina virtual puede ser otro número.
4. **`write(1, ..., 24) = 24`.** `cat` le pide al kernel escribir esos 24 bytes en el 1, que es la salida estándar: la pantalla. El texto de `stock.txt` aparece mezclado con la traza porque `strace` escribe sus líneas en la misma terminal.
5. **`read(3, "", 262144) = 0`.** `cat` vuelve a leer, y el kernel devuelve 0: no quedaba nada. Así sabe un programa que llegó al final del archivo.
6. **`close(3) = 0`.** `cat` le avisa al kernel que terminó con el archivo. El 0 dice que salió bien.

En esas cinco llamadas, `cat` no tocó el disco: le pidió al kernel, esperó su respuesta y siguió según el número que recibió.

> **Fuente:** los dos modos, la instrucción trap y la de retorno, la tabla de traps, el número de llamada y el control de los argumentos se resumieron de §6.2, «Problem #1: Restricted Operations», del capítulo 6 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-mechanisms.pdf), de Remzi y Andrea Arpaci-Dusseau, que solo se enlaza (sin licencia abierta). Lo de Windows se adaptó de [User mode and kernel mode](https://learn.microsoft.com/en-us/windows-hardware/drivers/gettingstarted/user-mode-and-kernel-mode), de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y recorte. Que la llamada al sistema es la interfaz entre un programa y el kernel y qué hace la función que la envuelve sale de [syscalls(2)](https://man7.org/linux/man-pages/man2/syscalls.2.html), sección «Description»; que en x86-64 la instrucción es `syscall`, de [syscall(2)](https://man7.org/linux/man-pages/man2/syscall.2.html), sección «Architecture calling conventions»; que la función `open` usa la llamada `openat`, de [open(2)](https://man7.org/linux/man-pages/man2/open.2.html), subsección «C library/kernel differences»; que el cargador de programas busca las bibliotecas en `/etc/ld.so.cache` y las carga antes de correr el programa, de [ld.so(8)](https://man7.org/linux/man-pages/man8/ld.so.8.html), sección «Description»; cómo se lee una línea de la traza, de [strace(1)](https://man7.org/linux/man-pages/man1/strace.1.html), sección «Description». Las páginas de manual solo se enlazan y se resumen con palabras propias. El caso, la traza (de una prueba propia) y el diagrama son propios.
