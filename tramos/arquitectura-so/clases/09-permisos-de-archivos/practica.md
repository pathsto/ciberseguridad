# Tres cuentas y un árbol de permisos

**Ayuda permitida: documentación** en los tramos 1 a 3: el libro, el manual de Debian y las páginas de manual (`man chmod`, `man 7 path_resolution`, `man 2 unlink` o man7.org). En el tramo 4, **sin ayuda** para las predicciones y el dictamen: lo que juntaste en los tramos anteriores y lo que viste en la clase. Todo es gratis y sin cuenta: los textos están abiertos en la web y todo lo demás corre en tu máquina virtual.

**Antes de comprobar** escribí qué esperás: si funciona, y si no, qué error y en qué componente de la ruta. **Después** compará y explicá la diferencia. Cerrá cada tramo con algo que tu evidencia demuestra y algo que no. Lo de los tramos 2 y 3 suma al registro del servidor del tramo: guardalo.

## 1. El libro (25 min)

1. **Antes de abrir nada**, escribí con tus palabras qué creés que hace falta para borrar un archivo de otra cuenta, y qué significa la `x` en una carpeta.
2. Abrí el capítulo 39 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf) en §39.16, «Permission Bits And Access Control Lists» (páginas 22 a 24 del PDF). Anotá con la página: qué muestran los diez caracteres de `-rw-r--r--`, por qué `chmod 600` da `rw-------` (el libro habla de combinar los bits 4 y 2), qué pasa con `./hello.csh` después de `chmod 600` y qué dice el libro de la `x` en un directorio.
3. En el mismo apartado, leé el recuadro «Superuser For File Systems» y anotá por qué los autores dicen que root es un riesgo. Leé también qué agrega una lista de control de acceso (*access control list*) frente a las tres clases.
4. Abrí §9.3.1 de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.rights-management.html), en castellano. Compará lo que dice de la `x` de un directorio con lo que dice el libro: ¿qué agrega sobre cruzar un directorio que no se puede leer?
5. Compará con tu respuesta del punto 1: marcá qué se sostuvo, qué cambió y con qué frase.

**Para retomar:** dejá juntas tu respuesta de antes y las notas con su sección y página.

## 2. Tres cuentas en tu máquina (45 min)

Arrancá la máquina virtual con Debian de la clase 3. Vas a crear cuentas: hace falta `sudo`. Si tu cuenta no puede usarlo, entrá como root con `su -` y, en todo lo que sigue, cambiá `sudo -u tomas <comando>` por `runuser -u tomas -- <comando>` y sacá el `sudo` de adelante.

1. Creá las tres cuentas y el grupo, y el árbol de la clase:

   ```sh
   sudo adduser --disabled-password --comment "" marta
   sudo adduser --disabled-password --comment "" tomas
   sudo adduser --disabled-password --comment "" lucia
   sudo addgroup ferreteria
   sudo adduser marta ferreteria
   sudo adduser tomas ferreteria
   sudo mkdir -p /srv/ferreteria/precios /srv/ferreteria/pedidos
   printf 'tornillos 40\ntuercas 25\n' | sudo tee /srv/ferreteria/stock.txt
   printf 'martillo 9800\npinza 4500\ndestornillador 3200\n' | sudo tee /srv/ferreteria/precios/lista.txt
   printf 'marta 900000\ntomas 750000\n' | sudo tee /srv/ferreteria/sueldos.txt
   sudo chown -R marta:ferreteria /srv/ferreteria
   ```

   Las cuentas quedan sin contraseña: no se puede entrar con ellas, solo usarlas con `sudo -u`. Mirá con `id marta`, `id tomas` e `id lucia` qué grupos tiene cada una.
   `adduser` puede mostrar `usermod: no changes`: no es un error.
2. Poné los permisos de la clase con `sudo chmod` en octal: `/srv/ferreteria` en 751, `stock.txt` en 664, `sueldos.txt` en 600, `precios` en 755, `lista.txt` en 644 y `pedidos` en 770. **Antes de correrlo**, escribí qué esperás que muestre `ls -l /srv/ferreteria` con tu propia cuenta, sin `sudo`. Corrélo y explicá el resultado con `ls -ld /srv/ferreteria` e `id`: ¿qué clase de permisos le toca a tu cuenta? Después comprobá los permisos con `sudo ls -l /srv/ferreteria` y `sudo stat -c '%A %a %U %G %n' /srv/ferreteria /srv/ferreteria/precios/lista.txt`.
3. **La tabla, antes de probar.** Armá en papel una tabla con una fila por operación y una columna por cuenta, y escribí en cada casilla «sí» o el error que esperás:
   - leer `stock.txt`; agregarle una línea; borrarlo;
   - leer `sueldos.txt`;
   - listar `/srv/ferreteria`;
   - leer `precios/lista.txt`;
   - crear un archivo en `pedidos`.
4. Comprobá cada casilla con `sudo -u <cuenta>`, desde tu cuenta, por ejemplo:

   ```sh
   sudo -u lucia cat /srv/ferreteria/stock.txt
   sudo -u lucia bash -c "echo 'clavos 70' >> /srv/ferreteria/stock.txt"
   sudo -u tomas rm -f /srv/ferreteria/stock.txt
   sudo -u tomas touch /srv/ferreteria/pedidos/prueba.txt
   ```

   Si algo se borró sin que lo esperaras, volvé a crearlo con los comandos de los puntos 1 y 2 y anotalo.
5. Elegí dos casillas con «Permission denied» y mirá con `strace -e trace=openat` o `-e trace=unlinkat` qué llamada falló y con qué ruta. Para cada una, mostrá con `namei -l` en qué componente se decidió y qué letra faltaba.

**Para retomar:** guardá la tabla con tus predicciones, las salidas y las dos trazas.

## 3. Cambiar permisos (45 min)

Antes de cada comando, escribí qué esperás. Después de cada punto, devolvé lo que cambiaste a como estaba en el tramo 2.

1. **Una sola clase.** Como Marta, sacale la escritura a la dueña: `sudo -u marta chmod u-w /srv/ferreteria/stock.txt`. Probá agregar una línea como Marta y como Tomás. Explicá el resultado con la regla del kernel. Después probá `sudo -u marta chmod u+w /srv/ferreteria/stock.txt`: ¿por qué funciona, si Marta no podía escribir el archivo?
2. **Leer sin pasar y pasar sin leer.** Poné `precios` en 754 y probá como Lucía `ls`, `ls -l` y `cat` de `precios/lista.txt`. Después poné `precios` en 751 y repetí. Armá una tabla de qué permitió la `r` sola y qué permitió la `x` sola.
3. **Borrar sin poder escribir.** Como Marta, creá `pedidos/proveedor.txt` y dejalo en 440:

   ```sh
   sudo -u marta bash -c "printf 'Bulonera Sur\n' > /srv/ferreteria/pedidos/proveedor.txt"
   sudo -u marta chmod 440 /srv/ferreteria/pedidos/proveedor.txt
   sudo ls -l /srv/ferreteria/pedidos
   ```

   Fijate de qué grupo quedó. Probá, como Tomás, agregarle una línea y después borrarlo con `strace -e trace=unlinkat rm -f`. Explicá con qué permisos de qué carpeta se decidió cada cosa.
4. **La `t`.** Mirá `ls -ld /tmp`. Como Tomás, creá `/tmp/notas-tomas.txt` con permisos 666; como Lucía, intentá borrarlo con `strace -e trace=unlinkat rm -f`. Anotá qué error da y buscá en [unlink(2)](https://man7.org/linux/man-pages/man2/unlink.2.html), sección «Errors», qué condición lo explica. Al final, borralo como Tomás.
5. **Dueña y máscara.** Como Marta, probá `chown tomas /srv/ferreteria/stock.txt` y anotá el error. Después, como Tomás, creá un archivo y una carpeta en `pedidos` (`touch` y `mkdir`) y mirá con `sudo ls -l /srv/ferreteria/pedidos` con qué permisos nacieron. Buscá en [umask(2)](https://man7.org/linux/man-pages/man2/umask.2.html) por qué no nacen con 666 y 777, y comprobalo con `sudo -u tomas bash -c umask`.

**Para retomar:** guardá cada predicción con su salida al lado y la explicación de cada diferencia.

## 4. El plan del sobrino (43 min)

Caso ficticio. Marta quiere que Lucía, la contadora, pueda leer `precios/lista.txt` y tenga una carpeta propia, `/srv/ferreteria/contable`, para dejar sus balances, que Tomás no debe ver ni borrar. Más adelante, quizá Lucía también tenga que ver `pedidos`. El sobrino escribió este plan:

«1. Para que Lucía lea `precios/lista.txt` hay que darles lectura a las demás cuentas en el archivo. Los permisos de `/srv/ferreteria` y de `precios` no cuentan, porque Lucía no va a abrir carpetas: va a abrir un archivo.
2. Marta crea `contable` con `mkdir` y se la pasa a Lucía con `chown lucia contable`, sin `sudo`, porque Marta es la dueña de `/srv/ferreteria`.
3. Con `contable` de Lucía y en 700, Tomás no va a poder ni listarla ni borrar lo que haya adentro, aunque sea del grupo `ferreteria` y tenga escritura en `pedidos`.
4. Para que Lucía vea `pedidos`, la agrego al grupo `ferreteria` y lo compruebo enseguida en la terminal donde ella ya está trabajando. Eso no le da nada más que `pedidos`.»

Decidí qué firmarías del plan. **Antes de buscar evidencia**, escribí tu predicción para cada una de las cuatro afirmaciones. Después juntá lo que la sostiene o la contradice con lo que hiciste en los tramos 2 y 3 y con una prueba mínima en tu máquina virtual. Para la afirmación 4 necesitás una sesión de Lucía abierta antes de agregarla al grupo: podés darle una contraseña con `sudo passwd lucia` y entrar en otra consola con `su - lucia`. Si lo hacés, sacale la contraseña al final con `sudo passwd -l lucia`.

Entregá tu dictamen sobre cada afirmación, el plan que firmarías en su lugar, con los comandos, y qué parte del caso no podés comprobar desde tu máquina virtual.

**Para retomar:** guardá tu predicción, la evidencia y el dictamen antes de abrir la solución.

> **Fuente:** el libro *Operating Systems: Three Easy Pieces*, de Remzi y Andrea Arpaci-Dusseau, solo se enlaza (sin licencia abierta). *El manual del Administrador de Debian*, de Raphaël Hertzog y Roland Mas, se enlaza en su edición en castellano, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Las opciones de `adduser` salen de [adduser(8)](https://manpages.debian.org/trixie/adduser/adduser.8.en.html), de Debian 13, y `runuser`, de [runuser(1)](https://man7.org/linux/man-pages/man1/runuser.1.html); las páginas de manual solo se enlazan. Las cuentas, el árbol y el plan del sobrino son propios.
