# Una resolución de referencia

Las salidas son de una prueba propia en Debian 13 (13.8), con GNU coreutils 9.7, hecha desde una cuenta común con `sudo`. Tus números de cuenta, horas y tamaños pueden ser otros; lo que tiene que coincidir es qué funciona, qué falla y por qué.

## 1. El libro

- **Los diez caracteres** (§39.16, p. 22): el primero es el tipo (`-` archivo común, `d` directorio, `l` enlace simbólico); los nueve siguientes son tres grupos, para el dueño, para el grupo y para cualquier otro. En `-rw-r--r--`, el dueño lee y escribe, el grupo y los demás solo leen.
- **`chmod 600`** (p. 22 y 23): el libro dice que enciende el bit de lectura (4) y el de escritura (2) del dueño, y que combinarlos con un «o» da 6; el grupo y los demás quedan en 0. Resultado: `rw-------`.
- **`./hello.csh` después de `chmod 600`** (p. 23): «Permission denied», porque sin el bit de ejecución un archivo común no se puede correr.
- **La `x` en un directorio** (p. 23): permite entrar con `cd` y, junto con la `w`, crear archivos adentro. El libro recomienda probarlo por cuenta propia.
- **El superusuario** (recuadro de la p. 23): root puede acceder a todos los archivos sin importar los permisos; los autores dicen que es un riesgo porque quien logre hacerse pasar por root puede leer toda la información del sistema.
- **Las listas de control de acceso** (p. 23 y 24): permiten decir exactamente quién puede y quién no, cuenta por cuenta, en lugar de las tres clases.
- **El manual de Debian** agrega lo que el libro deja para probar: poder cruzar un directorio sin poder leerlo permite llegar a lo que hay adentro si se conoce el nombre exacto, pero no descubrir qué nombres hay.

## 2. Tres cuentas en tu máquina

En la prueba propia, la cuenta propia ya tenía el número 1000, así que las nuevas quedaron con los siguientes:

```text
uid=1001(marta) gid=1001(marta) groups=1001(marta),100(users),1004(ferreteria)
uid=1002(tomas) gid=1002(tomas) groups=1002(tomas),100(users),1004(ferreteria)
uid=1003(lucia) gid=1003(lucia) groups=1003(lucia),100(users)
```

**Tu propia cuenta no puede listar la carpeta.** No es la dueña ni está en `ferreteria`: le toca la clase de las demás, `--x`.

```text
$ ls -l /srv/ferreteria
ls: cannot open directory '/srv/ferreteria': Permission denied
$ ls -ld /srv/ferreteria
drwxr-x--x 4 marta ferreteria 4096 Dec 19 06:17 /srv/ferreteria
```

**La tabla.** Lo que dio la prueba propia, en el orden de la consigna:

| Operación | marta | tomas | lucia |
| --- | --- | --- | --- |
| Leer `stock.txt` | sí | sí | sí |
| Agregarle una línea | sí | sí | `Permission denied` |
| Borrarlo | (no se probó) | `Permission denied` | `Permission denied` |
| Leer `sueldos.txt` | sí | `Permission denied` | `Permission denied` |
| Listar `/srv/ferreteria` | sí | sí | `Permission denied` |
| Leer `precios/lista.txt` | sí | sí | sí |
| Crear un archivo en `pedidos` | sí | sí | `Permission denied` |

Cada casilla sale de una sola clase. Marta usa siempre la del dueño. Tomás, la del grupo: `rw-` en `stock.txt`, `---` en `sueldos.txt`, `r-x` en `/srv/ferreteria` (lista, pero no borra) y `rwx` en `pedidos`. Lucía, la de las demás: `r--` en `stock.txt`, `--x` en `/srv/ferreteria` (pasa, pero no lista) y `---` en `pedidos`.

**Dos trazas y dónde se decidió:**

```text
$ sudo -u lucia strace -e trace=openat cat /srv/ferreteria/sueldos.txt
openat(AT_FDCWD, "/srv/ferreteria/sueldos.txt", O_RDONLY) = -1 EACCES (Permission denied)
$ sudo -u tomas strace -e trace=unlinkat rm -f /srv/ferreteria/stock.txt
unlinkat(AT_FDCWD, "/srv/ferreteria/stock.txt", 0) = -1 EACCES (Permission denied)
$ namei -l /srv/ferreteria/sueldos.txt
f: /srv/ferreteria/sueldos.txt
drwxr-xr-x root  root       /
drwxr-xr-x root  root       srv
drwxr-x--x marta ferreteria ferreteria
-rw------- marta ferreteria sueldos.txt
```

En la primera, Lucía pasa por las tres carpetas con su `x` y se corta en el último componente: `sueldos.txt` le da `---`. En la segunda, el archivo no importa: Tomás tiene `r-x` en `ferreteria`, sin la `w` que pide quitar una entrada.

**Lo que no demuestra:** que las cuentas reales de una ferretería deban quedar así, ni nada sobre lo que puede hacer root, que no aparece en la tabla.

## 3. Cambiar permisos

1. **Una sola clase.** Con `-r--rw-r--`, Marta recibe `bash: line 1: /srv/ferreteria/stock.txt: Permission denied` y Tomás agrega la línea. Marta es la dueña: el kernel usa `r--` y no mira el grupo, aunque ella también esté en `ferreteria`. `chmod u+w` funciona porque cambiar los permisos no pide `w` sobre el archivo, pide ser la dueña.
2. **Leer sin pasar y pasar sin leer.**

   | `precios` | `ls` | `ls -l` | `cat lista.txt` |
   | --- | --- | --- | --- |
   | 754 (`r--` para Lucía) | `lista.txt` | `-????????? ? ? ? ?            ? lista.txt` y «cannot access» | `Permission denied` |
   | 751 (`--x` para Lucía) | `Permission denied` | con el nombre exacto, `ls -l precios/lista.txt` muestra la línea entera | el contenido |

   La `r` sola deja ver los nombres; la `x` sola deja usar un nombre conocido.
3. **Borrar sin poder escribir.** `proveedor.txt` nace del grupo `marta`, el grupo principal de su creadora, no de `ferreteria`: para Tomás cuenta la clase de las demás, `---`. Agregarle una línea da `Permission denied`, pero `unlinkat(AT_FDCWD, "/srv/ferreteria/pedidos/proveedor.txt", 0) = 0`: borrar se decide con el `rwx` del grupo en `pedidos`.
4. **La `t`.** `/tmp` es `drwxrwxrwt`. Lucía recibe `unlinkat(AT_FDCWD, "/tmp/notas-tomas.txt", 0) = -1 EPERM (Operation not permitted)`, aunque la carpeta le da `w`. unlink(2) lo explica en «Errors»: la carpeta tiene el sticky bit y Lucía no es dueña del archivo ni de la carpeta, ni tiene privilegios. Tomás, el dueño, lo borra sin problema.
5. **Dueña y máscara.** `chown: changing ownership of '/srv/ferreteria/stock.txt': Operation not permitted`: solo root cambia la dueña. El archivo de Tomás nació `-rw-rw-r--` y la carpeta `drwxrwxr-x`: `umask` dio `0002`. Según umask(2), los permisos que pide quien crea el archivo (666 para un archivo común, 777 para una carpeta, según el manual de Debian) pierden los bits que la máscara tiene encendidos: $666 - 002 = 664$ y $777 - 002 = 775$ (la resta funciona en este caso porque los bits que se sacan estaban encendidos; la regla es apagarlos). Si tu máscara es `0022`, vas a ver 644 y 755.

**Lo que no demuestra:** que estos resultados valgan en un sistema de archivos sin permisos de Unix, como un pendrive con FAT, ni con listas de control de acceso agregadas (`ls -l` mostraría un `+` al final de los permisos).

## 4. El plan del sobrino

- **1. No la firmaría.** Las carpetas del camino cuentan: el kernel busca cada componente con la `x` de su carpeta. Hoy Lucía ya lee la lista, porque `ferreteria` le da `--x` y `precios` `r-x`, y el archivo ya tiene `r` para las demás: no hay que cambiar nada. La prueba mínima: con `precios` en 750, `sudo -u lucia cat /srv/ferreteria/precios/lista.txt` dio «Permission denied» con el archivo intacto. Lo que firmaría: «Lucía ya puede leer la lista porque tiene `x` en cada carpeta del camino y `r` en el archivo; no hay que tocar nada».
- **2. No la firmaría.** `chown lucia contable`, como Marta, dio `chown: changing ownership of '/srv/ferreteria/contable': Operation not permitted`: según chown(2), solo un proceso con privilegios cambia la dueña. Ser dueña de la carpeta de arriba no cambia eso. Lo que firmaría: `sudo mkdir /srv/ferreteria/contable`, `sudo chown lucia: /srv/ferreteria/contable` y `sudo chmod 700 /srv/ferreteria/contable`.
- **3. La firmaría.** Con `drwx------ lucia`, Tomás es de las demás (la carpeta es del grupo `marta` o del de Lucía, no de `ferreteria`): `ls` y `rm -f contable/balance.txt` dieron «Permission denied», y `rm -rf contable` también, porque no puede vaciarla y `rmdir` solo borra una carpeta vacía. Tener `w` en `pedidos` no le da nada en otra carpeta. Ni siquiera Marta puede borrarla mientras tenga algo adentro.
- **4. No la firmaría, por dos razones.** Una: la sesión que Lucía ya tenía abierta no se entera del grupo nuevo. En la prueba propia, después de `adduser lucia ferreteria`, `id` en la sesión vieja seguía sin `ferreteria` en la lista de grupos y `ls /srv/ferreteria/pedidos` seguía en «Permission denied»; en una sesión nueva, entró. Dos: el grupo no le da solo `pedidos`. Con `ferreteria`, Lucía pasa a tener `rw-` en `stock.txt` y puede listar `/srv/ferreteria`. Si tiene que ver `pedidos` y nada más, hace falta otra forma: por ejemplo, un grupo propio para `pedidos`, o una lista de control de acceso, como las de §39.16.

**Lo que no puedo comprobar desde la máquina virtual:** quién va a lanzar cada programa en una máquina real, si hay otros programas que crean o rotan esos archivos, y qué cuentas existen además de las tres de prueba.

> **Fuente:** las páginas son las del PDF del [capítulo 39](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf) de *Operating Systems: Three Easy Pieces*, versión 1.10, que solo se enlaza (sin licencia abierta) y se resume. Lo del manual de Debian se resumió de §9.3.1 de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.rights-management.html), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). El sticky bit, de [unlink(2)](https://man7.org/linux/man-pages/man2/unlink.2.html), «Errors»; quién cambia la dueña, de [chown(2)](https://man7.org/linux/man-pages/man2/chown.2.html), «Description»; la máscara, de [umask(2)](https://man7.org/linux/man-pages/man2/umask.2.html), «Description»; que `rmdir` solo borra un directorio vacío, de [rmdir(2)](https://man7.org/linux/man-pages/man2/rmdir.2.html); los permisos con que piden nacer un archivo (666) y una carpeta (777), de §9.3.1 del manual de Debian, y el `+` de las listas de control de acceso, de §9.3.2. Las páginas de manual solo se enlazan y se resumen con palabras propias. Las salidas son de pruebas propias y la resolución es propia.
