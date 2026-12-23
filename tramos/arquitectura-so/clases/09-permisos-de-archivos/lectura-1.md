# Diez caracteres y una sola regla

## Tres cuentas en la máquina de la ferretería

Caso ficticio. La ferretería de la clase 8 ahora tiene tres cuentas en su máquina virtual: `marta`, la dueña; `tomas`, el empleado, y `lucia`, la contadora, que entra una vez por mes. Marta y Tomás comparten un grupo, `ferreteria`. `id` muestra con qué número y con qué grupos queda cada cuenta. Las salidas de esta clase son de pruebas propias en Debian 13, con GNU coreutils 9.7:

```text
$ id marta
uid=1000(marta) gid=1000(marta) groups=1000(marta),100(users),1003(ferreteria)
$ id tomas
uid=1001(tomas) gid=1001(tomas) groups=1001(tomas),100(users),1003(ferreteria)
$ id lucia
uid=1002(lucia) gid=1002(lucia) groups=1002(lucia),100(users)
```

Los archivos de la ferretería están ahora en `/srv/ferreteria`, una carpeta para lo que comparte la máquina:

```text
$ ls -l /srv/ferreteria
total 16
drwxrwx--- 2 marta ferreteria 4096 Dec 19 06:04 pedidos
drwxr-xr-x 2 marta ferreteria 4096 Dec 19 06:04 precios
-rw-rw-r-- 1 marta ferreteria   24 Dec 19 06:04 stock.txt
-rw------- 1 marta ferreteria   26 Dec 19 06:04 sueldos.txt
```

¿Quién puede leer `sueldos.txt`? ¿Y agregar una línea a `stock.txt`? La respuesta está en los diez caracteres del principio y en dos columnas: la tercera, `marta`, es la cuenta **dueña** (*owner*) del archivo; la cuarta, `ferreteria`, es su **grupo** (*group*). Los dos datos se guardan en el inode (inodo), junto con los permisos.

## Los diez caracteres

El primer carácter es el tipo: `-` para un archivo común, `d` para un directorio, `l` para un enlace simbólico. Los nueve que siguen son tres grupos de tres, siempre en este orden:

| Caracteres | Para quién | En `stock.txt` |
| --- | --- | --- |
| 2 a 4 | La cuenta dueña | `rw-` |
| 5 a 7 | Las cuentas del grupo del archivo | `rw-` |
| 8 a 10 | Todas las demás (*others*) | `r--` |

En un archivo común, `r` permite leer el contenido, `w` modificarlo y `x` ejecutarlo como programa. Un guion dice que ese permiso falta.

Cada grupo de tres también se escribe como un número de 0 a 7: la lectura vale 4, la escritura 2 y la ejecución 1, y se suman las que están. Para `stock.txt`:

$$
\texttt{rw-} \to 4 + 2 + 0 = 6 \qquad \texttt{rw-} \to 6 \qquad \texttt{r--} \to 4 + 0 + 0 = 4
$$

Los permisos de `stock.txt` son 664, y los de `sueldos.txt`, `rw-------`, son 600. Es la **notación octal** (*octal*) que usa `chmod`: `chmod 600 sueldos.txt` los deja así. `chmod` también acepta letras: `u` es la dueña, `g` el grupo, `o` las demás, y `+`, `-` o `=` agregan, sacan o fijan permisos. `chmod g+w,o-r informe.txt` le agrega la escritura al grupo y le saca la lectura a las demás, sin tocar lo otro.

## La regla del kernel

Cuando un proceso pide abrir un archivo, el kernel mira con qué cuenta corre el proceso, la que heredó de la shell que lo lanzó, y elige **una sola** de las tres clases:

```mermaid
flowchart TD
  accTitle: Qué clase de permisos usa el kernel
  accDescr: Primero pregunta si la cuenta del proceso es la dueña del archivo; si es así, usa los permisos del dueño. Si no, pregunta si alguno de los grupos del proceso es el grupo del archivo; si es así, usa los permisos del grupo. Si no, usa los de las demás cuentas. En los tres casos, después mira si la letra pedida está.
  A{"¿La cuenta del proceso es la dueña?"} -->|sí| D["Usa los permisos del dueño"]
  A -->|no| B{"¿Alguno de sus grupos es el grupo del archivo?"}
  B -->|sí| G["Usa los permisos del grupo"]
  B -->|no| O["Usa los de las demás cuentas"]
  D --> L{"¿Está la letra que pide la operación?"}
  G --> L
  O --> L
```

## Un caso resuelto

Seguí la regla con las tres cuentas y los dos archivos:

1. **Marta** es la dueña de los dos: le tocan los permisos del dueño. Puede leer y escribir `stock.txt` (`rw-`) y `sueldos.txt` (`rw-`).
2. **Tomás** no es el dueño, pero `ferreteria` está entre sus grupos: le tocan los permisos del grupo. En `stock.txt`, `rw-`: puede leer y escribir. En `sueldos.txt`, `---`: nada.
3. **Lucía** no es la dueña ni está en el grupo: le tocan los de las demás. En `stock.txt`, `r--`: puede leer, no escribir. En `sueldos.txt`, `---`.

La prueba propia lo confirma. `sudo -u` corre un comando con otra cuenta:

```text
$ sudo -u tomas strace -e trace=openat cat /srv/ferreteria/sueldos.txt
openat(AT_FDCWD, "/srv/ferreteria/sueldos.txt", O_RDONLY) = -1 EACCES (Permission denied)
cat: /srv/ferreteria/sueldos.txt: Permission denied
$ sudo -u lucia bash -c "echo x >> /srv/ferreteria/stock.txt"
bash: line 1: /srv/ferreteria/stock.txt: Permission denied
$ sudo -u lucia cat /srv/ferreteria/stock.txt
tornillos 40
tuercas 25
```

(De las trazas se sacaron las líneas que abren bibliotecas.) El `EACCES` de la clase 7 aparece acá con su causa: la clase que le tocó a Tomás no tiene la `r`.

## Una sola clase, aunque haya otra mejor

Marta quiere protegerse de un error propio y se saca la escritura de `stock.txt`. Después prueban agregar una línea ella y Tomás:

```text
$ sudo -u marta chmod u-w /srv/ferreteria/stock.txt
$ ls -l /srv/ferreteria/stock.txt
-r--rw-r-- 1 marta ferreteria 24 Dec 19 06:22 /srv/ferreteria/stock.txt
$ sudo -u marta bash -c "echo 'arandelas 90' >> /srv/ferreteria/stock.txt"
bash: line 1: /srv/ferreteria/stock.txt: Permission denied
$ sudo -u tomas bash -c "echo 'arandelas 90' >> /srv/ferreteria/stock.txt"
$ cat /srv/ferreteria/stock.txt
tornillos 40
tuercas 25
arandelas 90
```

Marta también está en el grupo `ferreteria`, que tiene `rw-`. No importa: es la dueña, así que el kernel mira solo los permisos del dueño, `r--`, y no sigue buscando. Tomás, en cambio, agregó la línea con los permisos del grupo. Las clases no se suman ni se elige la mejor: se elige la primera que corresponde.

Lo que sí conserva la dueña es el derecho a cambiar los permisos: Marta lo deja como estaba con `sudo -u marta chmod u+w /srv/ferreteria/stock.txt`, y funciona aunque no pueda escribir el archivo, porque `chmod` solo pide ser la dueña (o root). Cambiar de dueño, en cambio, solo lo puede hacer root: la prueba propia dio `chown: changing ownership of '/srv/ferreteria/stock.txt': Operation not permitted` cuando Marta intentó pasárselo a Tomás.

> **Fuente:** los diez caracteres, las tres clases, `chmod 600` como suma de los bits de lectura (4) y escritura (2) y que la dueña puede cambiar los permisos se resumieron de §39.16, «Permission Bits And Access Control Lists», del capítulo 39 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), de Remzi y Andrea Arpaci-Dusseau, que solo se enlaza (sin licencia abierta). Las letras `u`, `g`, `o` y los signos `+`, `-` y `=` de `chmod`, adaptado de §9.3.1, «Propietarios y permisos», de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.rights-management.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es); cambios: resumen con palabras propias y ejemplo propio. Que se usa un solo grupo de tres bits según la cuenta y los grupos del proceso, de [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html), sección «Permissions»; que un proceso hereda la cuenta y los grupos de su padre, de [credentials(7)](https://man7.org/linux/man-pages/man7/credentials.7.html), sección «User and group identifiers»; que el inode guarda la dueña, el grupo y los permisos, de [inode(7)](https://man7.org/linux/man-pages/man7/inode.7.html), entradas «User ID», «Group ID» y «File type and mode» de la sección «Description»; quién puede cambiar permisos y dueño, de [chmod(2)](https://man7.org/linux/man-pages/man2/chmod.2.html), sección «Errors», y de [chown(2)](https://man7.org/linux/man-pages/man2/chown.2.html), sección «Description». Las páginas de manual solo se enlazan y se resumen con palabras propias. El caso, el diagrama y las salidas (de pruebas propias) son propios.
