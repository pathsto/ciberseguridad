# Tu árbol de archivos, nombre por nombre

**Ayuda permitida: documentación** en los tramos 1 a 3: el libro y las páginas de manual (`man ln`, `man 2 unlink`, `man 7 path_resolution` o man7.org). En el tramo 4, **sin ayuda**: lo que juntaste en los tramos anteriores y lo que viste en la clase. Todo es gratis y sin cuenta: el libro está abierto en la web y todo lo demás corre en tu máquina virtual.

**Antes de comprobar** escribí qué esperás: qué número de inode, cuántos enlaces, qué error o qué cambio en `df`. **Después** compará y explicá la diferencia. Cerrá cada tramo con algo que tu evidencia demuestra y algo que no. Lo de los tramos 2 y 3 suma al registro del servidor del tramo: guardalo.

## 1. El libro (25 min)

1. **Antes de abrir nada**, escribí con tus palabras dónde creés que guarda Linux el nombre de un archivo, qué hace `rm` y qué diferencia hay entre `ln` y `ln -s`.
2. Abrí el capítulo 39 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf), «Interlude: Files and Directories». En §39.1, anotá con la página cómo se representa una ruta: qué es el nombre de bajo nivel de un archivo, qué pares guarda un directorio, dónde empieza el árbol y qué es una ruta absoluta. En la figura 39.1, escribí la ruta absoluta de los dos archivos que se llaman igual.
3. En §39.10 y §39.14, anotá por qué la llamada que usa `rm` se llama `unlink` y cuándo se libera de verdad un archivo. En §39.11, qué dos entradas tiene un directorio vacío. En §39.15, por qué el enlace simbólico `file2` del ejemplo ocupa 4 bytes y qué es una referencia colgada.
4. Abrí el [capítulo 40](https://pages.cs.wisc.edu/~remzi/OSTEP/file-implementation.pdf), §40.6, y leé solo la subsección «Reading A File From Disk». Anotá por qué el número de inode de la raíz tiene que ser conocido de antemano y cuál suele ser.
5. Compará con tu respuesta del punto 1: marcá qué se sostuvo, qué cambió y con qué frase del libro.

**Para retomar:** dejá juntas tu respuesta de antes y las notas con su sección y página.

## 2. Nombres e inodes en tu máquina (45 min)

Arrancá la máquina virtual con Debian de la clase 3 y entrá con **tu usuario, no con root**.

1. Mirá qué sistema de archivos tiene la raíz con `df -T /` y anotalo: la fórmula de los enlaces de un directorio de la clase vale para ext4.
2. Armá el árbol de la clase en tu carpeta personal:

   ```sh
   mkdir -p ~/ferreteria/precios ~/ferreteria/pedidos
   cd ~/ferreteria
   printf 'tornillos 40\ntuercas 25\n' > stock.txt
   printf 'martillo 9800\npinza 4500\ndestornillador 3200\n' > precios/lista.txt
   ```

3. **Antes de correrlo**, escribí qué relación esperás entre los números de estas tres salidas: qué número de `ls -ai pedidos` tiene que repetirse en `ls -ai`, y cuál en `ls -ai precios`. Después:

   ```sh
   ls -ai
   ls -ai pedidos
   ls -ai precios
   ```

   Marcá con flechas, en papel, cada número que aparece dos veces y decí qué entrada de qué directorio lo nombra.
4. **Antes de correrlo**, escribí qué número de inode esperás para `/` y cuántos enlaces para `.`, `precios`, `pedidos` y `stock.txt`. Después:

   ```sh
   stat -c '%i %h %F %n' / . precios pedidos stock.txt
   ```

5. **Una ruta a mano.** Elegí una ruta relativa rebuscada que termine en `stock.txt`, con al menos un `..`, por ejemplo `precios/../pedidos/../stock.txt`. Escribí, paso por paso, en qué inode está parado el kernel después de cada componente, con los números de tu máquina. Comprobá que se abre con `strace -e trace=openat cat <tu ruta>`.
6. **Dos errores.** Antes de cada comando, escribí qué error esperás que devuelva `openat` y en qué componente se corta la ruta:

   ```sh
   strace -e trace=openat cat facturas/enero.txt
   strace -e trace=openat cat stock.txt/enero
   strace -e trace=openat cat precios
   ```

   El tercero no falla en `openat`: buscá en la traza qué llamada falla y con qué error, y explicalo con lo que leíste de los directorios en §39.11. Si querés ver cómo se lee un directorio de verdad, corré `strace -e trace=openat,getdents64 ls -a precios` y buscá en [getdents(2)](https://man7.org/linux/man-pages/man2/getdents.2.html) qué hace esa llamada.

**Para retomar:** guardá tus predicciones, las salidas y el dibujo de las flechas.

## 3. Enlaces y borrado (45 min)

1. **La pregunta previa, en tu máquina.** Antes de cada paso, escribí qué esperás que muestre:

   ```sh
   ln stock.txt respaldo.txt
   stat -c '%i %h %s %n' stock.txt respaldo.txt
   echo 'clavos 70' >> stock.txt
   cat respaldo.txt
   strace -e trace=unlinkat rm stock.txt
   stat -c '%i %h %s %n' respaldo.txt
   ```

   Después, para dejar el árbol como estaba, corré `mv respaldo.txt stock.txt`. ¿Cambió el número de inode? Mirá con `strace -e trace=renameat2 mv stock.txt stock2.txt` qué llamada usa `mv` y volvé a dejarlo con `mv stock2.txt stock.txt`.
2. **Un enlace colgado.** Antes de cada paso, escribí qué esperás:

   ```sh
   ln -s ../stock.txt pedidos/atajo
   stat -c '%i %h %F %s %N' pedidos/atajo
   cat pedidos/atajo
   mv stock.txt stock-dic.txt
   cat pedidos/atajo
   mv stock-dic.txt stock.txt
   ```

   Explicá el tamaño del enlace y el error del segundo `cat`. Probá también `ln pedidos pedidos2` y anotá qué error da y por qué.
3. **Los enlaces de un directorio.** Calculá con la fórmula cuántos enlaces va a tener `pedidos` si creás tres subdirectorios adentro, y cuántos `ferreteria`. Creálos con `mkdir pedidos/enero pedidos/febrero pedidos/marzo` y comprobalo con `stat -c '%h %n' . pedidos`. Si tu sistema de archivos no es ext4, anotá qué dio y no lo fuerces a la fórmula.
4. **Un archivo borrado que sigue abierto.** Vas a crear un archivo de 100 MB. Antes de empezar, mirá con `df -m --output=avail ~` que tenés por lo menos 500 MB libres. Antes de cada paso, escribí qué esperás que diga `df`:

   ```sh
   head -c 100M /dev/zero > grande.bin
   df -m --output=used ~
   tail -f grande.bin > /dev/null &
   ls -l /proc/$!/fd
   rm grande.bin
   df -m --output=used ~
   ls -l /proc/$!/fd
   stat -L -c '%i %h %s' /proc/$!/fd/3
   kill $!
   df -m --output=used ~
   ```

   `$!` es el PID del último proceso que lanzaste en segundo plano: si tu shell lo pierde, buscalo con `pgrep tail`. El número `used` cambia un poco solo, porque otros programas también escriben: fijate en el salto de unos 100. El descriptor del archivo puede no ser el 3: usá el que muestre `ls -l`. Explicá cada número con la regla de `unlink`.

**Para retomar:** guardá las salidas con tus predicciones al lado, y la explicación de cada diferencia.

## 4. El informe de Tomás (41 min)

Caso ficticio. En la ferretería, el programa `caja` escribe cada venta al final de `/var/log/caja.log`. Lo abre una sola vez, al arrancar, y no lo cierra. Para que el log no crezca sin fin, Tomás programó un script que cada noche corre `mv /var/log/caja.log /var/log/caja.log.1`. A la mañana siguiente, no hay ningún `/var/log/caja.log` y `caja.log.1` tiene, además de las ventas de ayer, las de hoy. Tomás escribió este informe:

«1. `caja` no tiene permiso para crear archivos en `/var/log`: por eso no apareció un `caja.log` nuevo. Hay que darle permiso de escritura a la carpeta.
2. Las ventas de hoy están en `caja.log.1` porque `mv` copió el archivo y siguió copiando lo que llegaba mientras corría.
3. El inode de `caja.log.1` es el mismo que tenía ayer `caja.log`.
4. Se arregla cambiando el script: en lugar de `mv`, `cp /var/log/caja.log /var/log/caja.log.1` y después `rm /var/log/caja.log`. Así `caja` va a crear un `caja.log` nuevo.»

Decidí qué firmarías del informe. **Antes de buscar evidencia**, escribí tu predicción para cada una de las cuatro afirmaciones. Después juntá lo que la sostiene o la contradice con lo que hiciste en los tramos 2 y 3 y con una prueba mínima en tu máquina virtual. Podés reemplazar `caja` por un programa que escriba una línea por segundo y no cierre su salida, por ejemplo:

```sh
( for i in $(seq 1 30); do echo "venta $i"; sleep 1; done ) >> caja.log &
```

Entregá tu dictamen sobre cada afirmación, lo que harías en lugar del script de Tomás y qué parte del caso no podés comprobar desde tu máquina virtual.

**Para retomar:** guardá tu predicción, la evidencia y el dictamen antes de abrir la solución.

> **Fuente:** el libro *Operating Systems: Three Easy Pieces*, de Remzi y Andrea Arpaci-Dusseau, solo se enlaza (sin licencia abierta). Las páginas de manual solo se enlazan. El árbol de la ferretería y el caso de Tomás son propios.
