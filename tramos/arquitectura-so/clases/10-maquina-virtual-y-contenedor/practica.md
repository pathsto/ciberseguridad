# La misma tarea en tres lugares

**Ayuda permitida: documentación** en los tramos 1 a 4: los textos de Docker y de Microsoft, la documentación de Docker y las páginas de manual (`man 7 namespaces`, `man 1 nproc` o man7.org). En el tramo 5, **sin ayuda** para las predicciones y el dictamen: lo que juntaste en los tramos anteriores y lo que viste en la clase. Todo es gratis y sin cuenta: los textos están abiertos en la web, Docker se instala desde los paquetes de Debian y las imágenes de Alpine y de Debian se bajan de Docker Hub sin registrarse.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada tramo con algo que tu evidencia demuestra y algo que no. Lo de los tramos 2 a 4 suma al registro del servidor del tramo: guardalo.

## 1. Lo que dicen los textos (20 min)

1. **Antes de abrir nada**, escribí con tus palabras qué parte de un sistema operativo trae un contenedor y qué parte usa de la máquina donde corre.
2. Abrí [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/), de Docker, y leé «What a container is» y «Containers versus virtual machines». Anotá las tres cosas que, según el texto, recibe un contenedor, y qué separa a los contenedores entre sí y qué separa a las máquinas virtuales.
3. Abrí [Containers vs. virtual machines](https://learn.microsoft.com/en-us/virtualization/windowscontainers/about/containers-vs-vm), de Microsoft. Copiá con tus palabras lo que dicen las filas «Isolation», «Operating system» y «Guest compatibility» de la tabla. ¿Qué agrega la de Microsoft sobre la versión del sistema que puede correr un contenedor?
4. Compará con tu respuesta del punto 1: marcá qué se sostuvo, qué cambió y con qué frase de qué texto.

**Para retomar:** dejá juntas tu respuesta de antes y las notas, cada una con la sección de la que sale.

## 2. Docker en tu máquina virtual (35 min)

Arrancá la máquina virtual con Debian de la clase 3. Hace falta `sudo`; si tu cuenta no puede usarlo, entrá como root con `su -` y sacá el `sudo` de adelante en todo lo que sigue; donde diga `sudo -u tomas`, usá `runuser -u tomas --` en su lugar. **No sumes tu cuenta al grupo `docker`**, aunque alguna guía lo recomiende: en el tramo 4 vas a ver por qué.

1. Mirá con `df -h /` y `free -m` cuánto disco y cuánta memoria libres tiene la máquina virtual. Docker y las dos imágenes ocupan unos cientos de MB; si te queda menos de 1 GB de disco libre, liberá espacio antes de seguir.
2. Instalá Docker desde los paquetes de Debian y bajá las dos imágenes:

   ```sh
   sudo apt update
   sudo apt install docker.io
   sudo docker pull alpine:3.22
   sudo docker pull debian:trixie
   ```

   Comprobá con `sudo docker images` que están las dos.
3. **La predicción.** Armá una tabla con cuatro filas: tu computadora, la máquina virtual, un contenedor de Alpine y uno de Debian, los dos corriendo en la máquina virtual. Para cada fila, escribí qué esperás que muestren `uname -r` y la primera línea de `/etc/os-release`. Ese archivo solo existe en Linux: si tu computadora tiene Windows o macOS, pensá qué vas a encontrar en esa casilla.
4. **La prueba.** En la máquina virtual, corré `uname -r` y `head -2 /etc/os-release`. Después:

   ```sh
   sudo docker run --rm alpine:3.22 sh -c 'uname -r; head -2 /etc/os-release'
   sudo docker run --rm debian:trixie sh -c 'uname -r; head -2 /etc/os-release'
   ```

   Para tu computadora: si es Linux o macOS, `uname -r` en una terminal; si es Windows, `ver` en el Símbolo del sistema, que muestra la versión de Windows. `head -2 /etc/os-release` sirve solo si tu computadora es Linux: en macOS ese archivo no existe (la versión la muestra `sw_vers`), y en Windows no existen ni el archivo ni el comando `head`; en esos casos, anotá «no existe» en la casilla. Compará cada casilla con tu predicción.
5. **El dibujo.** Dibujá en papel la pila de tu computadora, como el diagrama de la lectura 1: el hardware, el sistema de tu computadora, VirtualBox, la máquina virtual y los dos contenedores. En cada capa anotá qué núcleo atiende a los programas de esa capa y de dónde salen sus archivos de sistema, con la salida que lo respalda al lado. Distinguí lo que muestra una salida de lo que sabés por cómo está armado cada lugar: un `uname -r` igual en dos capas no prueba por sí solo que sea el mismo núcleo, y un `/etc/os-release` igual no dice quién atiende a los programas. Marcá en el dibujo qué cambia y qué queda igual cuando la misma tarea, `uname -r; head -2 /etc/os-release`, se corre en cada lugar.

**Para retomar:** guardá la tabla con predicciones y resultados, las salidas y el dibujo.

## 3. Lo que ve y lo que puede usar (35 min)

1. Dejá un contenedor corriendo:

   ```sh
   sudo docker run -d --rm --name prueba alpine:3.22 sleep 600
   ```

   **Antes de mirar**, anotá: qué PID esperás que tenga `sleep` adentro y afuera, con qué cuenta esperás que figure en la máquina virtual y qué nombre de máquina va a mostrar `hostname` adentro.
2. Comprobalo con `sudo docker top prueba -o pid,ppid,user,args`, con `ps -o pid,ppid,user,args -p <PID>` (el PID que dio `docker top`), con `sudo docker exec prueba ps` y con `hostname` adentro (`sudo docker exec prueba hostname`) y afuera.
3. Compará los espacios de nombres: `readlink /proc/self/ns/pid /proc/self/ns/uts` en la máquina virtual, `sudo docker exec prueba readlink /proc/1/ns/pid` y `sudo readlink /proc/<PID>/ns/pid` desde la máquina virtual. ¿Qué dos coinciden y qué te dice eso?
4. **Una señal al PID 1.** Anotá qué esperás que pase con el contenedor si le mandás desde la máquina virtual la señal de terminar: `sudo kill <PID>`. Probalo y mirá `sudo docker ps`. Después medí cuánto tarda en pararse: `time sudo docker stop prueba`. Buscá en [pid_namespaces(7)](https://man7.org/linux/man-pages/man7/pid_namespaces.7.html), en «The namespace init process», y en [docker container stop](https://docs.docker.com/reference/cli/docker/container/stop/), qué explica lo que viste.
5. **Los topes.** Antes de cada comando, anotá qué esperás de cada línea:

   ```sh
   sudo docker run --rm --memory 64m alpine:3.22 sh -c 'cat /sys/fs/cgroup/memory.max; free -m | head -2'
   sudo docker run --rm --cpus 0.5 alpine:3.22 sh -c 'cat /sys/fs/cgroup/cpu.max; nproc'
   sudo docker run --rm --cpuset-cpus 0 alpine:3.22 nproc
   ```

   `--cpuset-cpus 0` deja al contenedor usar solo la CPU número 0. Explicá por qué `nproc` cambia con esa opción y no con `--cpus`. Si tu máquina virtual tiene una sola CPU, `nproc` va a dar 1 en los tres casos y la comparación no muestra nada: apagala y asignale 2 CPU, como en la clase 3, o, si no podés, escribí qué esperarías con más de una y marcalo como no comprobado.
6. **Pasar el tope.** Este comando intenta juntar 200 MB en memoria con un tope de 64 MB. Anotá qué esperás, corrélo y mirá el código de salida:

   ```sh
   sudo docker run --rm --memory 64m alpine:3.22 sh -c 'head -c 200m /dev/zero | tail > /dev/null'; echo "salida: $?"
   ```

   Buscá en la sección «Memory Interface Files» de [Control Group v2](https://docs.kernel.org/admin-guide/cgroup-v2.html), en `memory.max`, qué hace el núcleo cuando un grupo llega a su tope.

Al final, `sudo docker ps -a` no tiene que mostrar ningún contenedor: con `--rm`, cada uno se borró al terminar.

**Para retomar:** guardá cada predicción con su salida al lado.

## 4. Root y la carpeta de la ferretería (35 min)

Vas a usar el árbol `/srv/ferreteria` y las cuentas de la clase 9. Si ya no están, volvé a crearlos con los puntos 1 y 2 del tramo 2 de la práctica de la clase 9. Tus números de cuenta pueden ser otros que los de la lectura: mirá los tuyos con `id marta`, `id tomas` y `sudo ls -ln /srv/ferreteria`. Va con `sudo` porque el árbol está en 751 y `pedidos` en 770: con tu propia cuenta no podés listarlos.

1. **La tabla, antes de probar.** Armá una tabla con tres filas, una por manera de correr el contenedor, y cuatro columnas: leer `sueldos.txt`, agregarle una línea a `stock.txt`, listar `pedidos` y crear un archivo en `pedidos`. En cada casilla escribí «sí» o el error que esperás. Las tres maneras:
   - como root: `sudo docker run --rm -v /srv/ferreteria:/datos alpine:3.22 <comando>`;
   - con la cuenta de Tomás: `sudo docker run --rm --user "$(id -u tomas):$(id -g tomas)" -v /srv/ferreteria:/datos alpine:3.22 <comando>`;
   - como root, en solo lectura: `sudo docker run --rm -v /srv/ferreteria:/datos:ro alpine:3.22 <comando>`.
2. Comprobá cada casilla. Los comandos, dentro del contenedor, son `cat /datos/sueldos.txt`, `sh -c 'echo prueba-root-1 0 >> /datos/stock.txt'`, `ls /datos/pedidos` y `touch /datos/pedidos/prueba-root-1.txt`. Usá un nombre nuevo en cada prueba, en la línea y en el archivo: `prueba-root-1` en la primera fila, `prueba-tomas-1` en la segunda y `prueba-ro-1` en la tercera; si repetís la práctica, pasá al número siguiente. Antes de cada `touch`, comprobá con `sudo ls -l /srv/ferreteria/pedidos` que ese nombre no existe: sobre un archivo que ya existe, `touch` no crea nada, solo cambia su fecha, y no mide si se puede crear en la carpeta. Después de cada escritura que funcione, mirá en la máquina virtual con `sudo ls -l` quién quedó como dueño y qué cambió.
3. **Tomás, dentro y fuera.** Compará `sudo -u tomas ls /srv/ferreteria/pedidos` (como root sin `sudo`, `runuser -u tomas -- ls /srv/ferreteria/pedidos`) con la segunda manera de la tabla. Si dan distinto, mirá qué grupos tiene el proceso en cada caso (`sudo -u tomas id`, o `runuser -u tomas -- id`, y el mismo `--user` con el comando `id`). Probá sumarle el grupo con `--group-add "$(getent group ferreteria | cut -d: -f3)"`, con un nombre nuevo para la línea y el archivo (`prueba-grupo-1`), y explicá qué cambió.
4. **Dos errores parecidos.** Anotá el mensaje que dio Tomás al no poder leer `sueldos.txt` y el que dio root al no poder crear su archivo con `:ro`. ¿Cuál se arregla con `chmod` y cuál no? Buscá en [open(2)](https://man7.org/linux/man-pages/man2/open.2.html), sección «Errors», qué condición describe cada uno (`EACCES` y `EROFS`).
5. **El grupo `docker`.** Mirá quién está en el grupo con `getent group docker`. Leé el aviso de «Manage Docker as a non-root user» en [Linux post-installation steps for Docker Engine](https://docs.docker.com/engine/install/linux-postinstall/) y explicá con tu tabla del punto 1 por qué ese grupo da privilegios de nivel root. **No sumes a nadie al grupo.**
6. No borres nada: los archivos de prueba quedan como evidencia para el registro, con el dueño que les tocó. Las líneas que agregaste a `stock.txt` empiezan con `prueba-`: anotalas en el registro y, si querés sacarlas, hacelo con un editor (`sudo nano /srv/ferreteria/stock.txt`), mirando que sean solo esas.

**Para retomar:** guardá la tabla con tus predicciones, las salidas y los dueños de lo que se creó.

## 5. El informe del sobrino (35 min)

Caso ficticio. El sobrino probó el programa de etiquetas en la máquina virtual de la ferretería y le dejó a Marta este informe:

«1. El contenedor usa Debian completo, núcleo incluido: corrí `uname -r` en el contenedor de `debian:trixie` y dio un núcleo de la serie 6.12, que es el de Debian 13.
2. Lo corrí con `--cpus 0.5` para que no le saque CPU a lo demás, pero no sirvió: adentro `nproc` dio lo mismo que en la máquina virtual.
3. `docker stop` tardó diez segundos porque el contenedor tiene que apagar su sistema, como una máquina virtual cuando se apaga.
4. Los sueldos están a salvo aunque monte `/srv/ferreteria` entero: `sueldos.txt` está en 600 y es de Marta, y el contenedor no es Marta.»

Decidí qué firmarías del informe. **Antes de buscar evidencia**, escribí tu predicción para cada afirmación: si es correcta, y si no, qué la refuta. Después juntá lo que la sostiene o la contradice con lo que hiciste en los tramos 2 a 4 y, si hace falta, con una prueba mínima nueva en tu máquina virtual. Atención: una afirmación puede tener bien el dato y mal la conclusión.

Entregá tu dictamen sobre cada afirmación, el `docker run` que firmarías para el programa de etiquetas (que solo tiene que leer `precios/lista.txt`), con la razón de cada opción, y qué parte del caso no podés comprobar desde tu máquina virtual.

**Para retomar:** guardá tu predicción, la evidencia y el dictamen antes de abrir la solución.

> **Fuente:** [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/), de Docker, y el resto de la documentación de Docker solo se enlazan (Apache 2.0). [Containers vs. virtual machines](https://learn.microsoft.com/en-us/virtualization/windowscontainers/about/containers-vs-vm), de Microsoft, tiene licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); acá solo se enlaza. El paquete `docker.io` es el de [Debian 13](https://packages.debian.org/trixie/docker.io). Las páginas de manual y la documentación del núcleo solo se enlazan. El caso y el informe del sobrino son propios.
