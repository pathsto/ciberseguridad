# La explicación de la traza de `leer`

Caso ficticio. Para el registro del servidor, alguien guardó dos trazas de `leer`, el programa de la segunda lectura, sin las líneas del cargador. Para que no tengas que volver, una con `stock.txt`, de 24 bytes, y 10 bytes por lectura:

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

Y otra con un nombre mal escrito:

```text
$ strace -e trace=openat,read,write ./leer stok.txt 10
openat(AT_FDCWD, "stok.txt", O_RDONLY)  = -1 ENOENT (No such file or directory)
write(2, "open: No such file or directory\n", 32open: No such file or directory
) = 32
+++ exited with 1 +++
```

Pidió una explicación y recibió esta, ordenada y segura. **Tiene tres afirmaciones equivocadas.**

1. `openat` devuelve 3 porque el proceso ya tenía abiertos el 0, el 1 y el 2, y el kernel da el descriptor libre de número más bajo.
2. El tercer `read` devuelve 4 porque solo quedaban 4 bytes: no es un error, y después de esa lectura el offset queda en 24.
3. El cuarto `read` devuelve 0 porque el kernel no pudo leer más: si hubiera llegado al final del archivo, habría devuelto -1 con `ENOENT`.
4. Cada `write(1, ...)` escribe en la salida estándar, que el proceso ya tenía abierta al arrancar, los bytes que trajo el `read` anterior.
5. Cada línea de la traza que tiene un `=` es una llamada al sistema: la CPU pasa a modo kernel, el kernel atiende el pedido y la CPU vuelve a modo usuario con el resultado.
6. Quien escribió `leer` no puso ninguna instrucción trap: `open`, `read`, `write` y `close` son funciones de la biblioteca de C, y son ellas las que la ejecutan.
7. Con `stok.txt`, el kernel informa el error `ENOENT`, `open` devuelve -1, y el texto `open: No such file or directory` lo escribe `leer` con `perror`, a partir del error guardado en `errno`.
8. Con `stok.txt`, `leer` sigue adelante con el descriptor -1, y el `read` siguiente falla por un descriptor inválido; por eso el programa termina con error.
9. Con 5 bytes por lectura, `stock.txt` necesitaría 5 llamadas a `read`: 24 entre 5, redondeado hacia arriba, da 5, y la última trae los 4 bytes que quedan.

Antes de buscar nada, anotá tu veredicto para cada afirmación. Después buscá en las trazas, en el código de `leer` y en las páginas de manual lo que la decide. Para cada afirmación equivocada, escribí qué línea o qué documento la refuta y la afirmación que sí firmarías; si tenés tu máquina virtual a mano, decí también la prueba mínima que lo muestra. Para cada afirmación correcta, señalá qué la respalda. Guardá tu dictamen antes de abrir la solución.
