# Dos nombres, un archivo

Si el nombre está en el directorio y no en el inode, nada impide que dos entradas apunten al mismo inode. Este bloque muestra qué pasa entonces, qué hace de verdad `rm` y un caso para completar.

## Un enlace duro

La lista de precios de la ferretería, `precios/lista.txt`, tiene 45 bytes. La dueña quiere verla también desde `pedidos`. Con `ln`, sin opciones, se crea un **enlace duro** (*hard link*): una entrada nueva, en otro directorio o en el mismo, que apunta al inode que ya existía. `stat -c '%i %h %s %n'` muestra el número de inode, la cantidad de enlaces, el tamaño y el nombre. En la prueba propia:

```text
$ strace -e trace=linkat ln precios/lista.txt pedidos/lista.txt
linkat(AT_FDCWD, "precios/lista.txt", AT_FDCWD, "pedidos/lista.txt", 0) = 0
$ stat -c '%i %h %s %n' precios/lista.txt pedidos/lista.txt
10812067 2 45 precios/lista.txt
10812067 2 45 pedidos/lista.txt
```

1. **Un solo inode.** Los dos nombres muestran el 10812067. No se copió ningún byte: `ln` le pidió al kernel, con la llamada `linkat`, una entrada nueva en `pedidos` que apunta a ese inode.
2. **Dos enlaces.** El inode cuenta cuántos nombres apuntan a él: el **número de enlaces** (*link count*). Ahora es 2, y es el mismo número visto desde cualquiera de los dos nombres, porque está en el inode.
3. **No hay original.** Para el sistema de archivos, los dos nombres valen lo mismo. Si se agrega una línea por uno de ellos, se ve por el otro:

```text
$ echo 'serrucho 7100' >> pedidos/lista.txt
$ cat precios/lista.txt
martillo 9800
pinza 4500
destornillador 3200
serrucho 7100
```

## Lo que hace `rm`

¿Y si se borra un nombre? `rm` no usa una llamada «borrar archivo»: usa `unlinkat`, que **quita una entrada** de un directorio y le resta 1 al número de enlaces del inode.

```text
$ strace -e trace=unlinkat rm precios/lista.txt
unlinkat(AT_FDCWD, "precios/lista.txt", 0) = 0
$ stat -c '%i %h %s %n' pedidos/lista.txt
10812067 1 59 pedidos/lista.txt
```

El archivo sigue ahí, con sus 59 bytes (los 45 de antes más los 14 de `serrucho 7100` y su fin de línea), y ahora con un solo enlace. El kernel libera el inode y sus bytes recién cuando se cumplen **dos** condiciones: que el número de enlaces llegue a 0 **y** que ningún proceso tenga el archivo abierto. Mientras un proceso lo tenga abierto, el archivo sigue existiendo aunque ya no tenga nombre, y el espacio sigue ocupado hasta que se cierre el último descriptor que lo usa.

## Los enlaces de un directorio

Un directorio también tiene número de enlaces, y la cuenta sale de lo que viste en el bloque anterior. Lo nombran su entrada en el directorio de arriba y su propio `.`, y cada subdirectorio suma uno, con su `..`. En ext4, con $s$ subdirectorios:

$$
\text{enlaces} = 2 + s
$$

En la prueba propia, después de crear `pedidos/enero`:

```text
$ stat -c '%i %h %n' . precios pedidos pedidos/enero
10812063 4 .
10812065 2 precios
10812066 3 pedidos
10812069 2 pedidos/enero
```

`ferreteria` tiene 4, porque tiene dos subdirectorios, `precios` y `pedidos`: $2 + 2$. `pedidos` tiene 3, por `enero`. Los archivos no suman: un archivo no tiene `..`. Por eso `ln` no deja crear un enlace duro a un directorio (lo rechaza con `EPERM`): se podría armar un ciclo en el árbol.

## Un enlace simbólico

Hay otro tipo de enlace, el **enlace simbólico** (*symbolic link*), que se crea con `ln -s`. No es otra entrada al mismo inode: es un archivo nuevo, de otro tipo, cuyo contenido es **una ruta**. Al abrirlo, el kernel lee esa ruta y la resuelve. Si la ruta es relativa, la resuelve desde el directorio donde está el enlace:

```text
$ ln -s ../pedidos/lista.txt precios/atajo
$ stat -c '%i %h %F %s %N' precios/atajo
10812068 1 symbolic link 20 'precios/atajo' -> '../pedidos/lista.txt'
```

Otro inode, el 10812068, de tipo *symbolic link*, con 20 bytes: los 20 caracteres de `../pedidos/lista.txt`. El número de enlaces de `lista.txt` no cambió, porque el enlace simbólico apunta a un nombre, no a un inode. Si ese nombre desaparece o se mueve, el enlace queda **colgado** (*dangling*): sigue existiendo, pero abrirlo da `ENOENT`. A cambio, un enlace simbólico puede apuntar a un directorio y a otro sistema de archivos, algo que un enlace duro no puede, porque los números de inode solo son únicos dentro de un mismo sistema de archivos.

## Ahora completalo vos

En papel, sin seguir leyendo. Partí de los números de la última salida: `ferreteria` con 4 enlaces, `pedidos` con 3 y `precios` con 2. La dueña crea `pedidos/febrero` y `pedidos/marzo`, y después borra la carpeta `precios` entera, con el enlace `atajo` adentro. ¿Cuántos enlaces tienen ahora `ferreteria` y `pedidos`? ¿Cambia algo para `pedidos/lista.txt`? Va al chequeo.

> **Fuente:** el enlace duro, `ln`, la llamada `link`, `rm` que usa `unlink`, el número de enlaces que baja con cada `unlink` y el enlace simbólico con su contenido, su tipo, su tamaño y la referencia colgada se resumieron de §39.10, «Removing Files», §39.14, «Hard Links», y §39.15, «Symbolic Links», del capítulo 39 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), que solo se enlaza (sin licencia abierta). Que el archivo sigue existiendo mientras algún proceso lo tenga abierto, de [unlink(2)](https://man7.org/linux/man-pages/man2/unlink.2.html), sección «Description»; que un enlace duro no puede apuntar a un directorio ni a otro sistema de archivos, de [symlink(7)](https://man7.org/linux/man-pages/man7/symlink.7.html), sección «Description», y el `EPERM`, de [link(2)](https://man7.org/linux/man-pages/man2/link.2.html), sección «Errors»; qué cuenta el número de enlaces, de [inode(7)](https://man7.org/linux/man-pages/man7/inode.7.html); que una ruta relativa dentro de un enlace se resuelve desde el directorio donde está el enlace, de [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html), «Step 2». Las páginas de manual solo se enlazan y se resumen con palabras propias. El caso, las salidas (de una prueba propia en ext4) y la fórmula son propios.
