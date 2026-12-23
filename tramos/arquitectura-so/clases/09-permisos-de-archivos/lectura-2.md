# Los permisos de una carpeta

Un directorio tiene los mismos diez caracteres, pero lo que se lee, se escribe o se «ejecuta» es otra cosa. Este bloque lo arma con lo que ya sabés de la clase 8, muestra el caso que más sorprende y te deja uno para completar.

## Qué protege cada letra

En la clase 8 viste que un directorio es una lista de pares (nombre, número de inode). Las tres letras hablan de esa lista:

| Letra | En un directorio permite | Comando que la necesita |
| --- | --- | --- |
| `r` | Leer la lista: saber qué nombres hay | `ls` |
| `w` | Cambiar la lista: crear, borrar o renombrar entradas (junto con `x`) | `touch`, `rm`, `mv` |
| `x` | Buscar un nombre en la lista y pasar a lo que nombra: también se llama permiso de **búsqueda** (*search*) | `cd` y cualquier ruta que pase por ahí |

Al resolver una ruta, el kernel busca cada componente en el directorio donde está parado. Para buscar ahí, necesita la `x` de ese directorio, con la clase que le toque a la cuenta. Si falta, el recorrido se corta con `EACCES`, aunque el archivo del final tenga todos los permisos. Es el tercer motivo para que una ruta se corte, después de `ENOENT` y `ENOTDIR`.

## Un caso resuelto: pasar sin mirar

`/srv/ferreteria` es `drwxr-x--x`: a las demás cuentas les da solo `x`. Lucía no puede leer la lista:

```text
$ sudo -u lucia ls /srv/ferreteria
ls: cannot open directory '/srv/ferreteria': Permission denied
```

Pero sí puede abrir la lista de precios, porque sabe cómo se llama. `namei -l` muestra cada componente de la ruta con sus permisos, su dueña y su grupo:

```text
$ namei -l /srv/ferreteria/precios/lista.txt
f: /srv/ferreteria/precios/lista.txt
drwxr-xr-x root  root       /
drwxr-xr-x root  root       srv
drwxr-x--x marta ferreteria ferreteria
drwxr-xr-x marta ferreteria precios
-rw-r--r-- marta ferreteria lista.txt
$ sudo -u lucia cat /srv/ferreteria/precios/lista.txt
martillo 9800
pinza 4500
destornillador 3200
```

1. **`/` y `srv`.** Lucía es de las demás: `r-x`. Tiene `x`, pasa.
2. **`ferreteria`.** Es de las demás: `--x`. No puede listar, pero tiene `x`: busca `precios` en la lista y pasa.
3. **`precios`.** `r-x` para las demás: pasa.
4. **`lista.txt`.** `r--` para las demás: puede abrirlo para leer.

En cambio, con `pedidos`, que es `drwxrwx---`, Lucía no tiene nada: no puede listarla ni pasar por ella. `ls pedidos` le da «Permission denied», y cualquier ruta que pase por `pedidos` también.

## Borrar es cambiar la carpeta

En la clase 8 viste que `rm` usa `unlinkat`, que quita una entrada de un directorio. Entonces, ¿qué permiso pide borrar? El del directorio, no el del archivo. Mirá dos casos de Tomás, que es del grupo `ferreteria`:

```text
$ sudo -u tomas strace -e trace=unlinkat rm -f /srv/ferreteria/stock.txt
unlinkat(AT_FDCWD, "/srv/ferreteria/stock.txt", 0) = -1 EACCES (Permission denied)
rm: cannot remove '/srv/ferreteria/stock.txt': Permission denied
```

Tomás puede escribir en `stock.txt`, que es `-rw-rw-r--`, pero no puede borrarlo: le tocan los permisos del grupo en `/srv/ferreteria`, `r-x`, sin `w`. Ahora, en `pedidos`, Marta dejó un archivo que Tomás no puede ni modificar:

```text
$ ls -l /srv/ferreteria/pedidos
total 4
-r--r----- 1 marta marta 13 Dec 19 06:05 proveedor.txt
$ sudo -u tomas bash -c "echo extra >> /srv/ferreteria/pedidos/proveedor.txt"
bash: line 1: /srv/ferreteria/pedidos/proveedor.txt: Permission denied
$ sudo -u tomas strace -e trace=unlinkat rm -f /srv/ferreteria/pedidos/proveedor.txt
unlinkat(AT_FDCWD, "/srv/ferreteria/pedidos/proveedor.txt", 0) = 0
```

El archivo es del grupo `marta`, así que para Tomás cuentan los permisos de las demás: `---`. No puede leerlo ni escribirlo. Pero `pedidos` le da `rwx` con el grupo, y borrar cambia `pedidos`, no `proveedor.txt`. (Sin `-f`, y si se lo corre desde una terminal, `rm` pregunta antes de borrar un archivo sin permiso de escritura; es una pregunta de `rm`, no un control del kernel.)

Por eso existe la `t` de `/tmp`, que es `drwxrwxrwt`: todas las cuentas pueden crear archivos ahí, pero esa última letra, el **sticky bit** (bit pegajoso), hace que un archivo de esa carpeta solo lo puedan borrar o renombrar su dueño, el dueño de la carpeta o root.

## Ahora completalo vos

En papel, sin seguir leyendo. Marta cambia `precios` a `drwxr-x---` (750). Lucía intenta `cat /srv/ferreteria/precios/lista.txt`; Tomás intenta `cat` de la misma lista y después `rm -f /srv/ferreteria/precios/lista.txt`. Recorré la ruta de cada uno, componente por componente, y anotá qué funciona y qué no, y por qué letra. Va al chequeo.

> **Fuente:** qué permiten `r`, `w` y `x` en un directorio y la `t` de `/tmp` se adaptaron de §9.3.1, «Propietarios y permisos», de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.rights-management.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es); cambios: resumen con palabras propias, tabla y ejemplos propios. Que la `x` de un directorio permite entrar con `cd` y, junto con la `w`, crear archivos adentro, de §39.16 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), que solo se enlaza (sin licencia abierta). La búsqueda en cada directorio de la ruta y el `EACCES`, de [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html), «Step 2» y «Permissions»; que borrar pide escribir en el directorio que contiene el archivo y lo que hace el sticky bit, de [unlink(2)](https://man7.org/linux/man-pages/man2/unlink.2.html), sección «Errors», y de [inode(7)](https://man7.org/linux/man-pages/man7/inode.7.html), sección «The file type and mode»; la salida de `namei -l`, de [namei(1)](https://man7.org/linux/man-pages/man1/namei.1.html), y cuándo pregunta `rm`, de [rm(1)](https://man7.org/linux/man-pages/man1/rm.1.html), sección «Description». Las páginas de manual solo se enlazan y se resumen con palabras propias. El caso y las salidas (de pruebas propias en Debian 13) son propios.
