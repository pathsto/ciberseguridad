# Tu archivo en la traza de `strace`

**Ayuda permitida: documentación** en los tramos 1 a 3: el libro y las páginas de manual de Linux (`man 2 read`, `man strace` o man7.org). En el tramo 4, **sin ayuda**: lo que juntaste en los tramos anteriores y lo que viste en la clase. Todo es gratis y sin cuenta: el libro está abierto en la web y todo lo demás corre en tu máquina virtual.

**Antes de comprobar** escribí qué esperás: qué llamadas va a mostrar `strace`, en qué orden y qué va a devolver cada una. **Después** compará y explicá la diferencia. Cerrá cada tramo con algo que tu evidencia demuestra y algo que no. Lo del tramo 2 suma al registro del servidor del tramo: guardalo.

## 1. El libro (25 min)

1. **Antes de abrir nada**, escribí con tus palabras por qué un programa no puede leer el disco por su cuenta, qué número creés que recibe el primer archivo que abre y qué devuelve `read` cuando no queda nada por leer.
2. Abrí el capítulo 6 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-mechanisms.pdf), «Mechanism: Limited Direct Execution», y leé §6.2, «Problem #1: Restricted Operations». Anotá, con la página: qué pasa si un proceso en modo usuario intenta una entrada y salida; quién arma la tabla de traps y cuándo; por qué el programa pide un número de llamada y no una dirección; qué hace el kernel con un argumento que apunta a su propia memoria (el recuadro «Tip: Be wary of user inputs in secure systems»).
3. Abrí el capítulo 39, «[Interlude: Files and Directories](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf)». En §39.3 y §39.4, buscá qué es un descriptor de archivo y por qué el primer `open` devuelve 3. En §39.5, copiá la primera tabla de llamadas, con sus valores de retorno y el offset. En §39.7, copiá qué le promete `write` a un programa y qué agrega `fsync`.
4. Compará con tu respuesta del punto 1: marcá qué se sostuvo, qué cambió y con qué frase del libro.

**Para retomar:** dejá juntas tu respuesta de antes, las notas con su sección y página, y la tabla de §39.5.

## 2. Tu archivo, tu programa (55 min)

Arrancá la máquina virtual con Debian de la clase 3 y entrá con **tu usuario, no con root**: en el punto 6 vas a ver por qué importa.

1. Fijate si tenés `strace` con `strace -V`. Si no, instalalo con `sudo apt install strace` (o con `su -` y `apt install strace`, si no usás `sudo`).
2. Creá un archivo propio, con lo que quieras, y medilo:

   ```sh
   printf 'una línea\notra línea\n' > propio.txt
   wc -c propio.txt
   ```

   Anotá cuántos bytes tiene: lo llamamos $n$. Una letra con acento ocupa 2 bytes.
3. **Antes de correrlo**, escribí qué líneas esperás ver para `propio.txt` en esta traza, con lo que va a devolver cada una. Después:

   ```sh
   strace -e trace=openat,read,write,close cat propio.txt
   ```

   Marcá cada línea esperada como **igual**, **distinta** o **no la esperaba**. ¿Cuántos bytes pidió `cat` en cada `read`? Si probás `cat propio.txt > copia.txt`, puede que en lugar de `read` y `write` veas `copy_file_range`: buscala en su página de manual y anotá qué hace.
4. Escribí el programa `leer` de la segunda lectura con `nano leer.c` y compilalo con `gcc -Wall -o leer leer.c`. Si no tenés `gcc`, instalalo con `sudo apt install gcc libc6-dev`.
5. **La cuenta.** Elegí dos tamaños de lectura $b$: uno que divida a $n$ y otro que no. Para cada uno, **antes de correrlo**, calculá con la fórmula de la lectura cuántos `read` esperás y qué va a devolver cada uno. Después:

   ```sh
   strace -o traza-b.txt -P propio.txt ./leer propio.txt <b> > /dev/null
   cat traza-b.txt
   grep -c '^read(' traza-b.txt
   ```

   Con `-P propio.txt`, `strace` muestra solo las llamadas que tocan ese archivo: así no se cuentan las lecturas del cargador, que también usan el descriptor 3. El `grep` cuenta las lecturas. Compará con tu cuenta y relacioná cada línea de la traza con una línea de `leer.c`.
6. **Dos errores.** Antes de cada comando, escribí qué error esperás que muestre `strace` y qué va a escribir `leer`:

   ```sh
   strace -e trace=openat ./leer no-existe.txt 10
   cp propio.txt cerrado.txt
   chmod 000 cerrado.txt
   strace -e trace=openat ./leer cerrado.txt 10
   ```

   Explicá qué diferencia hay entre los dos errores. Si corrés el segundo como root, ¿qué pasa? Probalo con `sudo ./leer cerrado.txt 10` solo si usás `sudo`, y explicá el resultado con lo que viste en el chequeo 1 sobre root y el modo kernel. Al final, borrá `cerrado.txt`.

**Para retomar:** guardá tus predicciones, `traza-b.txt` de los dos tamaños y las salidas de los errores, con tus explicaciones.

## 3. Esperas e hijos (35 min)

1. **Un `read` que espera.** Antes de correrlo, escribí cuántos segundos creés que va a estar `leer` adentro del primer `read` y qué estado va a mostrar `ps` mientras tanto. Después, lanzalo en segundo plano y, mientras espera, mirá su estado:

   ```sh
   (sleep 20; echo listo) | strace -T -e trace=read ./leer /dev/stdin 64 &
   ps -o pid,stat,cmd -C leer
   ```

   A los veinte segundos aparece el resto de la traza; apretá Enter para volver a ver el indicador de la shell. Explicá el número entre `< >` y la columna `STAT` con lo que viste en la clase 4.
2. **Un hijo.** Antes de correrlo, escribí qué llamadas creés que hace `bash` para correr `leer` y qué PID va a tener `leer`. Después:

   ```sh
   strace -f -e trace=clone,clone3,execve,wait4 bash -c './leer propio.txt 100 > /dev/null; echo fin'
   ```

   Marcá qué línea crea el proceso hijo, cuál le cambia el programa y cuál espera a que termine. Relacionalo con `fork`, que crea el hijo, y `exec`, que le cambia el programa: ¿por qué aparece `clone` y no `fork`? Buscalo en la subsección «C library/kernel differences» de [fork(2)](https://man7.org/linux/man-pages/man2/fork.2.html).

**Para retomar:** guardá las dos salidas, la de `ps` y tus explicaciones.

## 4. El informe de Rocío (40 min)

Caso ficticio. Rocío hizo un programa, `respaldo`, que copia las ventas del día, `ventas.txt`, a un pendrive, con la fecha en el nombre. Lo corrió con `strace` y escribió un informe. Esta es la traza, sin las líneas del cargador:

```text
$ strace -e trace=openat,read,write,close ./respaldo
openat(AT_FDCWD, "ventas.txt", O_RDONLY) = 3
openat(AT_FDCWD, "/media/usb/ventas-2026-12-19.txt", O_WRONLY|O_CREAT|O_TRUNC, 0644) = 4
read(3, "fecha,producto,cantidad,importe\n"..., 4096) = 1200
write(4, "fecha,producto,cantidad,importe\n"..., 1200) = 1200
read(3, "", 4096)                       = 0
close(3)                                = 0
close(4)                                = 0
+++ exited with 0 +++
```

Y este, su informe:

«La copia funciona, pero encontré dos cosas raras. Primero, la segunda lectura devolvió 0: falló a mitad del archivo, aunque por suerte la primera ya había traído todo; hay que revisar el disco. Segundo, en la traza no aparece ninguna llamada para pedir la hora, así que la fecha del nombre no sale del reloj del sistema: alguien la dejó escrita en el programa. Lo bueno es que `write` devolvió los 1200 bytes y `close` dio 0: la copia quedó guardada en el pendrive y se puede sacar apenas termina `respaldo`.»

Decidí qué firmarías del informe. **Antes de buscar evidencia**, escribí tu predicción para cada una de las tres afirmaciones. Después juntá lo que la sostiene o la contradice con lo que hiciste en los tramos 2 y 3, con las páginas de manual y con una prueba mínima en tu máquina virtual. Entregá tu dictamen sobre cada afirmación, la versión que firmarías y qué parte del caso no podés comprobar desde tu máquina virtual.

**Para retomar:** guardá tu predicción, la evidencia y el dictamen antes de abrir la solución.

> **Fuente:** el libro *Operating Systems: Three Easy Pieces*, de Remzi y Andrea Arpaci-Dusseau, solo se enlaza (sin licencia abierta). Las páginas de manual solo se enlazan. El programa `leer`, el caso de Rocío y su traza son propios.
