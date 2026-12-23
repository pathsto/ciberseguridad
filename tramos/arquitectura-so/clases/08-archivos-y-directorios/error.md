# La explicación del árbol de la ferretería

Caso ficticio. Para el registro del servidor, alguien guardó cómo quedó la carpeta `ferreteria` al final de la segunda lectura: `precios/lista.txt` ya se borró, la lista quedó en `pedidos`, en `precios` está el enlace simbólico `atajo` y en `pedidos` está la carpeta `enero`. Para que no tengas que volver, las salidas, de una prueba propia:

```text
$ ls -ai . pedidos precios
.:
10812063 .
10812058 ..
10812066 pedidos
10812065 precios
10812064 stock.txt

pedidos:
10812066 .
10812063 ..
10812069 enero
10812067 lista.txt

precios:
10812065 .
10812063 ..
10812068 atajo
$ stat -c '%i %h %F %s %n' . pedidos pedidos/enero pedidos/lista.txt precios/atajo
10812063 4 directory 4096 .
10812066 3 directory 4096 pedidos
10812069 2 directory 4096 pedidos/enero
10812067 1 regular file 59 pedidos/lista.txt
10812068 1 symbolic link 20 precios/atajo
```

Pidió una explicación y recibió esta, ordenada y segura. **Tiene tres afirmaciones equivocadas.**

1. El `..` de `pedidos` y el `..` de `precios` muestran 10812063 porque los dos apuntan a `ferreteria`: es el mismo inode que el `.` de `ferreteria`, no una copia.
2. `ferreteria` tiene 4 enlaces: su nombre en el directorio de arriba, su propio `.` y el `..` de cada uno de sus dos subdirectorios.
3. `pedidos` tiene 3 enlaces porque guarda tres entradas además de `..`: `.`, `enero` y `lista.txt`.
4. `lista.txt` tiene un solo enlace aunque `precios/atajo` la nombre: un enlace simbólico apunta a un nombre, no a un inode, así que no entra en la cuenta.
5. `precios/atajo` ocupa 20 bytes porque guarda una copia de los primeros 20 bytes de `lista.txt`, así puede mostrarlos aunque el original se mueva.
6. Si se corre `mv pedidos/lista.txt pedidos/lista-dic.txt`, `lista-dic.txt` conserva el inode 10812067, y `cat precios/atajo` da `ENOENT`.
7. Si se corre `rm pedidos/lista.txt` y ningún proceso tiene abierta la lista, el kernel libera el inode 10812067 y sus bytes, porque era su último nombre.
8. Desde `pedidos`, abrir `../precios/../stock.txt` funciona y llega al inode 10812064, el de `stock.txt`.
9. Desde `pedidos`, abrir `lista.txt/../enero` llega a `enero`: el `..` anula a `lista.txt` y el kernel sigue buscando desde `pedidos`.

Antes de buscar nada, anotá tu veredicto para cada afirmación. Después buscá en las salidas, en la lectura y en las páginas de manual lo que la decide. Para cada afirmación equivocada, escribí qué número o qué documento la refuta y la afirmación que sí firmarías; si tenés tu máquina virtual a mano, decí también la prueba mínima que lo muestra. Para cada afirmación correcta, señalá qué la respalda. Guardá tu dictamen antes de abrir la solución.
