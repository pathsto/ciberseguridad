# Descriptores, bytes y errores

En la traza de `cat`, cada llamada devolvió un número, y `cat` siguió según ese número. Este bloque te da las reglas para leer esos números y un caso para completar.

## El número que devuelve `openat`

El 3 que devolvió `openat` es un **descriptor de archivo** (*file descriptor*): un número entero, propio de cada proceso, que es la posición de una entrada en su tabla de archivos abiertos. Es lo que en la clase 6 viste en `/proc/<PID>/fd`, y se parece a un handle de Windows: el proceso no maneja el archivo, maneja un número que el kernel le dio.

Todo proceso arranca con tres descriptores abiertos: el 0, la **entrada estándar**; el 1, la **salida estándar**; y el 2, la **salida de errores**. Cuando un proceso abre un archivo, el kernel le da **el descriptor libre de número más bajo**. Por eso el primer archivo que abre un programa recibe casi siempre el 3.

## Lo que devuelve `read`

`read(fd, buf, b)` pide hasta `b` bytes del descriptor `fd` y los deja en la memoria del proceso, en `buf`. Devuelve:

- cuántos bytes leyó, que pueden ser **menos** que `b` sin que sea un error: por ejemplo, si quedaban menos antes del final del archivo, o si lee de una terminal o de un pipe (tubería) que todavía no tiene más;
- **0**, si ya estaba en el final del archivo;
- **-1**, si hubo un error.

El kernel recuerda, para cada archivo abierto, por dónde va la lectura: el **offset** (desplazamiento). Arranca en 0 al abrir el archivo y cada `read` lo corre tantos bytes como leyó. Por eso un programa puede llamar a `read` una y otra vez con los mismos argumentos y recibir cada vez el pedazo que sigue.

## Cuando algo sale mal

Si una llamada falla, el kernel devuelve un número de error, y la función de la biblioteca lo guarda en la variable `errno` y le devuelve -1 al programa. `strace` muestra el -1 con el nombre del error y su descripción:

```text
openat(AT_FDCWD, "stok.txt", O_RDONLY)  = -1 ENOENT (No such file or directory)
```

Dos errores que vas a ver seguido:

| Nombre | Número | Qué dice |
| --- | --- | --- |
| `ENOENT` | 2 | No existe ese archivo o esa carpeta |
| `EACCES` | 13 | No hay permiso para el acceso que se pidió |

## Cuando `read` tiene que esperar

Leer de una terminal o de un pipe puede tardar: los datos todavía no llegaron. Mientras tanto, el proceso queda **bloqueado**, como en la clase 4: no usa la CPU y otro proceso puede usarla. Con la opción `-T`, `strace` muestra entre `< >` cuántos segundos estuvo el proceso dentro de cada llamada. En esta prueba propia, `leer`, el programa del caso de abajo, leía de un pipe por el que llegó `hola` recién a los dos segundos:

```text
read(3, "hola\n", 64)                   = 5 <2.002351>
read(3, "", 64)                         = 0 <0.000798>
```

## Un caso resuelto, con un programa propio

`leer` es un programa propio de esta clase, de menos de treinta líneas en C. Recibe un archivo y cuántos bytes pedir en cada `read`, y copia el archivo a la salida estándar:

```c
#include <fcntl.h>
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>

int main(int argc, char *argv[]) {
    char buf[4096];
    if (argc != 3) {
        fprintf(stderr, "uso: %s archivo bytes\n", argv[0]);
        return 1;
    }
    int b = atoi(argv[2]);
    if (b < 1 || b > 4096) {
        fprintf(stderr, "bytes: de 1 a 4096\n");
        return 1;
    }
    int fd = open(argv[1], O_RDONLY);
    if (fd < 0) {
        perror("open");
        return 1;
    }
    ssize_t n;
    while ((n = read(fd, buf, b)) > 0)
        write(1, buf, n);
    close(fd);
    return 0;
}
```

Con `stock.txt`, de 24 bytes, y 10 bytes por lectura, la prueba propia dio esta traza (sin las líneas del cargador, que son las mismas que en `cat`):

```text
$ strace -e trace=openat,read,write,close ./leer stock.txt 10
openat(AT_FDCWD, "stock.txt", O_RDONLY) = 3
read(3, "tornillos ", 10)               = 10
write(1, "tornillos ", 10tornillos )              = 10
read(3, "40\ntuercas", 10)              = 10
write(1, "40\ntuercas", 1040
tuercas)             = 10
read(3, " 25\n", 10)                    = 4
write(1, " 25\n", 4 25
)                    = 4
read(3, "", 10)                         = 0
close(3)                                = 0
```

Leelo así:

1. `open(argv[1], O_RDONLY)` del programa es la línea `openat`: el descriptor es 3, el libre más bajo.
2. Cada vuelta del `while` es un `read` seguido de un `write` con lo que se leyó. El offset va 0, 10, 20 y 24.
3. El tercer `read` devuelve 4: quedaban 4 bytes. No es un error.
4. El cuarto devuelve 0: el `while` termina y el programa cierra el archivo.

Si cada `read` devuelve todo lo que pide salvo cerca del final, como en un archivo común del disco, un archivo de $n$ bytes leído de a $b$ bytes necesita

$$
\text{lecturas} = \left\lceil \frac{n}{b} \right\rceil + 1
$$

llamadas a `read`: las que traen datos, redondeando hacia arriba, más la que devuelve 0. Para `stock.txt`: $\lceil 24/10 \rceil + 1 = 3 + 1 = 4$.

Ahora completalo vos, en papel, sin seguir leyendo. `precios.txt` tiene 45 bytes y lo leés con `./leer precios.txt 16`. ¿Cuántas veces aparece `read` en la traza? ¿Qué devuelve cada una y cuánto vale el offset después de cada una? ¿Qué descriptor recibe `precios.txt`? Va al chequeo.

> **Fuente:** el descriptor como posición en la tabla del proceso y el descriptor libre más bajo, de [open(2)](https://man7.org/linux/man-pages/man2/open.2.html), sección «Description»; lo que devuelve `read`, el 0 al final y las lecturas más cortas, de [read(2)](https://man7.org/linux/man-pages/man2/read.2.html), secciones «Description» y «Return value»; el número de error que la función convierte en -1 y `errno`, de [intro(2)](https://man7.org/linux/man-pages/man2/intro.2.html), sección «Return value»; los números y los textos de `ENOENT` y `EACCES`, de [errno(3)](https://man7.org/linux/man-pages/man3/errno.3.html); la opción `-T`, de [strace(1)](https://man7.org/linux/man-pages/man1/strace.1.html). Las páginas de manual solo se enlazan y se resumen con palabras propias. Los descriptores 0, 1 y 2 y el offset que avanza con cada lectura se resumieron de §39.4, «Reading And Writing Files», y §39.5, «Reading And Writing, But Not Sequentially», y el estado bloqueado, de §4.4, «Process States», de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/), que solo se enlaza (sin licencia abierta). El programa `leer`, las trazas (de pruebas propias) y la fórmula son propios.
