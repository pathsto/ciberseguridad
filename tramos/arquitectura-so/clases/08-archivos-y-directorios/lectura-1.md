# Nombres y números

## Una carpeta de la ferretería

Caso ficticio. En la máquina virtual, la dueña de la ferretería guarda todo en una carpeta, `ferreteria`: el archivo `stock.txt` de la clase 7, de 24 bytes, y dos carpetas, `precios` y `pedidos`. Con `ls -i`, cada nombre aparece con un número adelante; con `-a`, aparecen también los nombres que empiezan con punto. Esta es la salida de una prueba propia, con GNU coreutils 9.7, el mismo paquete que trae Debian 13:

```text
$ cd ferreteria
$ ls -ai
10812063 .
10812058 ..
10812066 pedidos
10812065 precios
10812064 stock.txt
```

¿Qué son esos números, y qué son `.` y `..`, si nadie los creó?

## El archivo y su número

Para el sistema de archivos, un **archivo** (*file*) es una fila de bytes que se pueden leer y escribir. Además de los bytes, cada archivo tiene un nombre interno, un número: el **número de inode** (*inode number*). El **inode** (inodo) es la estructura donde el sistema de archivos guarda todo lo que sabe del archivo: su tamaño, quién es el dueño, cuándo se modificó, dónde están sus bytes en el disco y cuántos nombres tiene. Con `stat` se ve lo que guarda el inode.

Lo que no guarda el inode es el nombre. El nombre está en otro lado.

## El directorio: una lista de pares

Un **directorio** (*directory*), lo que en la interfaz gráfica se llama carpeta, también tiene su número de inode, pero su contenido es especial: es una lista de pares **(nombre, número de inode)**. En la salida de arriba, el directorio `ferreteria` tiene la entrada `(stock.txt, 10812064)`. El nombre `stock.txt` vive ahí, en el directorio, y apunta al inode 10812064, donde está todo lo demás.

Todo directorio tiene, además, dos entradas que se crean solas con él:

- `.` apunta al mismo directorio: en `ferreteria`, `.` es el 10812063;
- `..` apunta al directorio de arriba, el que lo contiene: el 10812058.

Fijate en `pedidos`, recién creado:

```text
$ ls -ai pedidos
10812066 .
10812063 ..
```

Su `.` es el 10812066, el mismo número que tiene `pedidos` en la lista de `ferreteria`; su `..` es el 10812063, el de `ferreteria`. No hay dos copias de nada: son dos entradas que apuntan a inodes que ya existían.

Como un directorio puede tener otros directorios adentro, todo forma un **árbol**, que empieza en el **directorio raíz** (*root directory*), escrito `/`. Un programa no escribe un directorio como escribe un archivo: lo cambia el sistema de archivos cuando se crea, se borra o se renombra algo adentro.

```mermaid
flowchart LR
  accTitle: Las entradas del directorio ferreteria
  accDescr: El directorio ferreteria, inode 10812063, tiene cinco entradas. El punto apunta a su propio inode, 10812063. Los dos puntos apuntan al directorio de arriba, 10812058. pedidos apunta al inode 10812066, precios al 10812065 y stock.txt al 10812064, que es un archivo común de 24 bytes. Dentro de pedidos, los dos puntos apuntan otra vez a 10812063.
  F["ferreteria (10812063), al que apunta su propio punto"] -->|".."| A["directorio de arriba (10812058)"]
  F -->|pedidos| P["pedidos (10812066)"]
  F -->|precios| R["precios (10812065)"]
  F -->|stock.txt| S["inode 10812064: archivo de 24 bytes"]
  P -->|".."| F
```

## Un caso resuelto: cómo se resuelve una ruta

Una **ruta** (*path*) es una lista de nombres separados por `/`. Si empieza con `/` es **absoluta**: la búsqueda arranca en la raíz. Si no, es **relativa**: arranca en el **directorio actual** (*current working directory*) del proceso, que cada proceso hereda de su padre y cambia con `cd`. Es lo que decía el `AT_FDCWD` de las trazas de la clase 7: «buscá desde el directorio actual».

Para abrir un archivo, el kernel recorre la ruta de a un componente. En cada paso busca el nombre en el directorio donde está parado y, si es un directorio, sigue desde ahí. Seguilo con una ruta rebuscada, desde `ferreteria`:

```text
$ strace -e trace=openat cat pedidos/../stock.txt
openat(AT_FDCWD, "pedidos/../stock.txt", O_RDONLY) = 3
tornillos 40
tuercas 25
```

1. **Arranque.** La ruta no empieza con `/`: el kernel parte del directorio actual, `ferreteria`, el inode 10812063.
2. **`pedidos`.** Busca `pedidos` en la lista de 10812063: encuentra 10812066, que es un directorio. Pasa a buscar ahí.
3. **`..`.** Busca `..` en la lista de 10812066: encuentra 10812063. Volvió a `ferreteria`.
4. **`stock.txt`.** Es el último componente. Lo busca en la lista de 10812063: es el inode 10812064, un archivo común. El kernel controla que se pueda abrir para leer y le da a `cat` el descriptor 3, el libre más bajo.

`cat` hizo una sola llamada al sistema: los cuatro pasos los hace el kernel, adentro de `openat`. Con una ruta absoluta pasa lo mismo, pero el primer directorio es la raíz. ¿Cómo sabe el kernel dónde está la raíz, si no tiene un directorio de arriba que la nombre? Su número es fijo y conocido: en la mayoría de los sistemas de archivos de Unix, es el 2. En la prueba propia, `stat -c '%i %n' /` muestra `2 /`.

## Cuando la ruta falla

Si en algún paso el nombre no está en la lista, el kernel devuelve `ENOENT`, como en la clase 7. Si el nombre está pero no es un directorio, y todavía quedan componentes, devuelve otro error, `ENOTDIR` («Not a directory»):

```text
$ strace -e trace=openat cat facturas/enero.txt
openat(AT_FDCWD, "facturas/enero.txt", O_RDONLY) = -1 ENOENT (No such file or directory)
$ strace -e trace=openat cat stock.txt/x
openat(AT_FDCWD, "stock.txt/x", O_RDONLY) = -1 ENOTDIR (Not a directory)
```

En `ferreteria` no hay ninguna entrada `facturas`. En cambio, `stock.txt` existe, pero es un archivo: no tiene una lista donde buscar `x`. El error dice en qué se cortó el recorrido.

> **Fuente:** el archivo como fila de bytes con un número de inode, el directorio como lista de pares (nombre, número de inode), el árbol, la raíz y la ruta absoluta se resumieron de §39.1, «Files And Directories», del capítulo 39 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), de Remzi y Andrea Arpaci-Dusseau; las entradas `.` y `..` y que un directorio no se escribe directamente, de §39.11, «Making Directories»; el inode como estructura con los metadatos, de §39.9, «Getting Information About Files»; que la búsqueda arranca en la raíz y que su número de inode suele ser 2, de §40.6, «Access Paths: Reading and Writing», subsección «Reading A File From Disk», del [capítulo 40](https://pages.cs.wisc.edu/~remzi/OSTEP/file-implementation.pdf). El libro solo se enlaza (sin licencia abierta). El recorrido componente por componente, la ruta absoluta y la relativa, el directorio actual heredado y los errores `ENOENT` y `ENOTDIR` se resumieron de [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html), secciones «Step 1», «Step 2», «Step 3» y «. and ..»; la página solo se enlaza y se resume con palabras propias. El caso, las salidas (de una prueba propia) y el diagrama son propios.
