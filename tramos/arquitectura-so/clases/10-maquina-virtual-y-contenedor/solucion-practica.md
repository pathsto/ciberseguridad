# Una resolución de referencia

Las salidas son de pruebas propias con Docker 29.1 en una computadora con Ubuntu 26.04, sin máquina virtual de por medio, y el árbol de la ferretería armado con los números de la lectura (1000 para Marta, 1001 para Tomás, 1003 para `ferreteria`). En tu máquina virtual, con el `docker.io` de Debian 13, el núcleo va a ser el de Debian, de la serie 6.12, y los PID, los números de cuenta y los tamaños pueden ser otros. Lo que tiene que coincidir es qué es igual y qué cambia, qué funciona, qué falla y por qué.

## 1. Lo que dicen los textos

- **Docker** (sección «What a container is»): un contenedor es un proceso común de la computadora que corre aislado, y recibe tres cosas: su propio sistema de archivos, su propia vista del sistema (sus procesos, sus interfaces de red, su nombre de máquina) y topes de memoria y CPU que se pueden fijar.
- **Docker** («Containers versus virtual machines»): cada máquina virtual arranca su sistema completo, con su núcleo; los contenedores de una máquina comparten su núcleo. A los contenedores los separa ese núcleo; a las máquinas virtuales, el límite de hardware que crea el hipervisor, que es la separación más fuerte.
- **Microsoft**, fila «Isolation»: la máquina virtual aísla por completo del anfitrión y de las demás; el contenedor da un aislamiento liviano, que no es una frontera de seguridad tan fuerte. Fila «Operating system»: la máquina virtual corre un sistema completo, con el núcleo; el contenedor corre la parte del sistema que funciona en modo usuario. Fila «Guest compatibility»: en la máquina virtual corre casi cualquier sistema; el contenedor corre sobre la misma versión del sistema que el anfitrión. Eso último es lo que agrega: en Windows, un contenedor tiene que coincidir con la versión del anfitrión, salvo con el aislamiento de Hyper-V, que lo mete en una máquina virtual liviana. En Linux, la prueba del tramo 2 muestra lo que comparten: el núcleo, no la distribución.

## 2. Docker en tu máquina virtual

En la prueba propia, la computadora y los dos contenedores mostraron el mismo núcleo y archivos distintos:

```text
$ uname -r
7.0.0-48-generic
$ head -2 /etc/os-release
PRETTY_NAME="Ubuntu 26.04.1 LTS"
NAME="Ubuntu"
$ docker run --rm --network none alpine:3.22 sh -c 'uname -r; head -2 /etc/os-release'
7.0.0-48-generic
NAME="Alpine Linux"
ID=alpine
$ docker run --rm --network none debian:trixie sh -c 'uname -r; head -2 /etc/os-release'
7.0.0-48-generic
PRETTY_NAME="Debian GNU/Linux 13 (trixie)"
NAME="Debian GNU/Linux"
```

En tu máquina virtual:

| Dónde | `uname -r` | Primera línea de `/etc/os-release` |
| --- | --- | --- |
| Tu computadora | El de su sistema: en Windows, `ver` muestra la versión de Windows; en macOS, la de Darwin; en Linux, la de su núcleo | La de tu sistema (en Windows no existe ese archivo) |
| La máquina virtual | Uno de la serie 6.12, de Debian | Debian 13 |
| El contenedor de Alpine | **El mismo** que la máquina virtual | Alpine |
| El contenedor de Debian | **El mismo** que la máquina virtual | Debian 13 |

El dibujo tiene que mostrar dos núcleos: el de tu computadora, abajo, y el de la máquina virtual, que atiende a los programas de Debian y a los dos contenedores. Los contenedores no tienen núcleo propio: solo cambian los archivos de sistema. Al correr la misma tarea en cada lugar, `uname -r` cambia entre la computadora y la máquina virtual, y no cambia entre la máquina virtual y sus contenedores; `/etc/os-release` cambia en cada uno.

**Lo que no prueba:** que la imagen no traiga ningún archivo de núcleo guardado; prueba que, si lo trae, no es el que corre.

## 3. Lo que ve y lo que puede usar

**El mismo proceso, dos números.** En la prueba propia:

```text
$ docker top prueba -o pid,ppid,user,args
PID                 PPID                USER                COMMAND
295233              295210              root                sleep 300
$ docker exec prueba ps
PID   USER     TIME  COMMAND
    1 root      0:00 sleep 300
    7 root      0:00 ps
```

`sleep` es el PID 1 adentro y otro número afuera, figura como `root` en la máquina y su padre es `containerd-shim-runc-v2`. `hostname` adentro muestra el comienzo del identificador del contenedor; afuera, el nombre de la máquina virtual.

**Los espacios de nombres.** Coinciden el `pid:[…]` de `/proc/1/ns/pid` visto desde adentro y el de `/proc/<PID>/ns/pid` visto desde la máquina virtual: son el mismo proceso visto de dos lados, y el número es el de su espacio de procesos. El de tu shell en la máquina virtual es otro. En la prueba propia, los dos primeros dieron `pid:[4026535269]` y la shell, `pid:[4026531836]`.

**La señal al PID 1.** `sudo kill <PID>` no hizo nada: `docker ps` siguió mostrando el contenedor. `docker stop` tardó 10,13 segundos. Según pid_namespaces(7), «The namespace init process», al PID 1 de un espacio de procesos solo le llegan las señales para las que preparó un manejador, también si vienen de un espacio de más arriba, salvo `SIGKILL` y `SIGSTOP`; `sleep` no prepara ninguno para `SIGTERM`. `docker stop` manda `SIGTERM`, espera (10 segundos por defecto para un contenedor de Linux) y después manda `SIGKILL`. No hay ningún sistema que apagar: hay un proceso que no atendió la primera señal.

**Los topes.**

```text
$ docker run --rm --network none --memory 64m alpine:3.22 sh -c 'cat /sys/fs/cgroup/memory.max; free -m | head -2'
67108864
              total        used        free      shared  buff/cache   available
Mem:          15394        4992        1053        3974        9349        6097
$ docker run --rm --network none --cpus 0.5 alpine:3.22 sh -c 'cat /sys/fs/cgroup/cpu.max; nproc'
50000 100000
16
$ docker run --rm --network none --cpuset-cpus 0 alpine:3.22 nproc
1
```

`free` y `nproc` muestran la máquina entera porque lo que contesta es su núcleo, que ve todo el hardware; los topes están en el grupo de control. `--cpuset-cpus` sí cambia `nproc` porque no limita tiempo: cambia qué CPU puede usar el proceso, y `nproc` cuenta las CPU que el proceso tiene disponibles.

**Pasar el tope.** El comando terminó con `Killed` y `salida: 137`. Según la documentación de cgroup v2, cuando un grupo llega a `memory.max` y no puede liberar memoria, el núcleo invoca al OOM killer en ese grupo: termina a un proceso del contenedor. `Killed` es lo que avisa la shell cuando un proceso terminó por `SIGKILL`, y 137 es 128 + 9, el número de esa señal, como en la sección «EXIT STATUS» de [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html).

**Lo que no prueba:** que la vista aparte impida todo; prueba lo que se ve y lo que se cuenta, no que un error del núcleo no pueda cruzar de un contenedor a otro.

## 4. Root y la carpeta de la ferretería

| Manera | Leer `sueldos.txt` | Agregar a `stock.txt` | Listar `pedidos` | Crear en `pedidos` |
| --- | --- | --- | --- | --- |
| Root | Sí | Sí | Sí | Sí, y queda de root |
| Cuenta de Tomás (`--user 1001:1001`) | «Permission denied» | «Permission denied» | «Permission denied» | «Permission denied» |
| Root con `:ro` | Sí | «Read-only file system» | Sí | «Read-only file system» |

En la prueba propia:

```text
$ docker run --rm --network none -v /srv/ferreteria:/datos debian:trixie sh -c 'id; cat /datos/sueldos.txt; touch /datos/pedidos/nota.txt; ls -ln /datos/pedidos'
uid=0(root) gid=0(root) groups=0(root)
marta 900000
tomas 750000
total 0
-rw-r--r-- 1 0 0 0 Dec 19 07:05 nota.txt
$ docker run --rm --network none --user 1001:1001 -v /srv/ferreteria:/datos debian:trixie sh -c 'id; cat /datos/sueldos.txt; ls /datos/pedidos'
uid=1001 gid=1001 groups=1001
cat: /datos/sueldos.txt: Permission denied
ls: cannot open directory '/datos/pedidos': Permission denied
$ docker run --rm --network none -v /srv/ferreteria:/datos:ro debian:trixie sh -c 'cat /datos/sueldos.txt; touch /datos/pedidos/otra.txt'
marta 900000
tomas 750000
touch: cannot touch '/datos/pedidos/otra.txt': Read-only file system
```

(La carpeta de la prueba estaba en otra ruta de la computadora; se muestra con la de la máquina virtual. La hora de adentro sale en UTC.)

- **Root** es la cuenta 0 del mismo núcleo, con `CAP_DAC_OVERRIDE`: no pasa por los permisos de lectura y escritura. Lo que crea queda en la máquina virtual con dueño y grupo `root`.
- **Con la cuenta de Tomás**, el núcleo aplica la regla de la clase 9 a los números. 1001 no es la dueña (1000) ni, con `--user 1001:1001`, del grupo 1003: le toca la clase de las demás, `---` en `sueldos.txt`, `r--` en `stock.txt` (sin `w`) y `---` en `pedidos`.
- **Tomás, dentro y fuera.** `sudo -u tomas ls /srv/ferreteria/pedidos` funciona porque el proceso tiene los grupos de la cuenta, `ferreteria` incluido; el contenedor con `--user 1001:1001` solo tiene el grupo 1001, porque Docker busca los grupos adicionales de la cuenta indicada entre las cuentas de la imagen, y la imagen no tiene ninguna con ese número. Con `--group-add 1003`, `id` mostró `groups=1001,1003`; listar `pedidos`, crear un archivo ahí y agregar una línea a `stock.txt` funcionaron, con los permisos del grupo, y lo creado quedó de 1001, grupo 1001. `sueldos.txt` siguió dando «Permission denied»: el grupo tiene `---`.
- **Dos errores parecidos.** «Permission denied» es `EACCES`: falta un permiso, y se arregla con permisos. «Read-only file system» es `EROFS`: el montaje no deja escribir, a nadie, root incluido, y ningún `chmod` lo cambia. Con una prueba propia con `strace` dentro del contenedor: `openat(AT_FDCWD, "/datos/pedidos/otra.txt", O_WRONLY|O_CREAT|O_NOCTTY|O_NONBLOCK, 0666) = -1 EROFS (Read-only file system)`.
- **El grupo `docker`.** Quien está en el grupo puede correr la primera fila de la tabla sin `sudo`: un contenedor como root, con cualquier carpeta de la máquina montada. Por eso la documentación dice que el grupo da privilegios de nivel root.

**Lo que no prueba:** que no haya otra forma de llegar a `sueldos.txt`; prueba lo que puede cada manera de correr el contenedor con esta carpeta montada.

## 5. El informe del sobrino

1. **Dato bien, conclusión mal.** El núcleo de la serie 6.12 es el de la máquina virtual, que tiene Debian 13: la imagen no lo trajo. La prueba mínima es correr `uname -r` en el contenedor de Alpine en la misma máquina virtual: da el mismo núcleo, aunque Alpine no sea Debian. En la prueba propia, el contenedor de Debian 13 mostró `7.0.0-48-generic`, el de Ubuntu, porque la máquina era Ubuntu.
2. **Equivocada.** `nproc` no es la evidencia del tope: cuenta las CPU que el proceso tiene disponibles, y la cuota no se las saca. El tope está en `cpu.max`, que con `--cpus 0.5` muestra `50000 100000`. Para ver que frena, se puede dejar un bucle ocupando la CPU y mirar `docker stats`: en la prueba propia, `docker run -d --cpus 0.5 alpine:3.22 sh -c 'while :; do :; done'` se quedó en 50 % de una CPU.
3. **Equivocada.** No hay sistema que apagar. `docker stop` manda `SIGTERM` al PID 1 del contenedor, `sleep` no tiene un manejador para esa señal y el núcleo no se la entrega; a los 10 segundos, Docker manda `SIGKILL`.
4. **Equivocada.** Con el montaje de todo `/srv/ferreteria` y el programa como root, el núcleo lo ve como la cuenta 0 con `CAP_DAC_OVERRIDE`, y puede leer `sueldos.txt` aunque esté en 600. Que el contenedor «no sea Marta» no importa: root no necesita serlo.

**El `docker run` que firmaría:**

```sh
sudo docker run -d --name etiquetas --user 1001:1001 -v /srv/ferreteria/precios:/datos:ro etiquetas:1.0
```

- `-v /srv/ferreteria/precios:/datos` monta solo la carpeta que necesita: `sueldos.txt` no está en su árbol.
- `:ro`, porque solo tiene que leer: ni root podría escribir ahí.
- `--user` con una cuenta sin privilegios, la de Tomás o una creada para el programa, que lee `lista.txt` con la `r` de las demás.
- Si el programa no necesita red, `--network none`. Y nadie en el grupo `docker`.

**Lo que no puedo comprobar desde la máquina virtual:** cómo se comporta la imagen real, que es ficticia; si necesita escribir en algún lado, y si un error del núcleo permitiría salir del contenedor: esa separación la pone el núcleo, y una máquina virtual aparte sería la frontera más fuerte.

> **Fuente:** lo de Docker, de [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/), secciones «What a container is» y «Containers versus virtual machines»; los grupos adicionales y las capacidades por defecto, de «Additional groups» y «Runtime privilege and Linux capabilities» en [Running containers](https://docs.docker.com/engine/containers/run/); la señal y la espera de 10 segundos, de [docker container stop](https://docs.docker.com/reference/cli/docker/container/stop/); el grupo `docker`, de [Linux post-installation steps for Docker Engine](https://docs.docker.com/engine/install/linux-postinstall/). La documentación de Docker solo se enlaza (Apache 2.0). Las filas de la tabla de Microsoft se resumieron de [Containers vs. virtual machines](https://learn.microsoft.com/en-us/virtualization/windowscontainers/about/containers-vs-vm), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es) (cambios: traducción y resumen), y el aislamiento de Hyper-V, de [Isolation modes](https://learn.microsoft.com/en-us/virtualization/windowscontainers/manage-containers/hyperv-container), de Microsoft, CC BY 4.0. Las señales al PID 1, de [pid_namespaces(7)](https://man7.org/linux/man-pages/man7/pid_namespaces.7.html), «The namespace init process»; `EACCES` y `EROFS`, de [open(2)](https://man7.org/linux/man-pages/man2/open.2.html), «Errors»; `nproc`, de [nproc(1)](https://man7.org/linux/man-pages/man1/nproc.1.html); el OOM killer y `memory.max`, de [Control Group v2](https://docs.kernel.org/admin-guide/cgroup-v2.html), «Memory Interface Files». Las páginas de manual y la documentación del núcleo solo se enlazan. Las salidas son de pruebas propias y la resolución es propia.
