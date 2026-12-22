# Lo que ve y lo que puede usar

Si un contenedor es un proceso más de la máquina, ¿por qué adentro parece estar solo? El núcleo le da dos cosas: una vista aparte de algunas partes del sistema y un límite de lo que puede gastar. Este bloque muestra la primera con un caso resuelto y te deja la segunda para completar.

## Un caso resuelto: el mismo proceso, dos números

El sobrino deja un contenedor corriendo un rato, con `sleep 300`, y lo mira de los dos lados. `-d` lo deja corriendo en segundo plano, `--name` le pone un nombre para nombrarlo después, `docker top` muestra sus procesos vistos desde la máquina y `docker exec` corre un comando más dentro del contenedor:

```text
$ docker run -d --rm --network none --name prueba alpine:3.22 sleep 300
$ docker top prueba -o pid,ppid,user,args
PID                 PPID                USER                COMMAND
295233              295210              root                sleep 300
$ ps -o pid,ppid,user,args -p 295233
    PID    PPID USER     COMMAND
 295233  295210 root     sleep 300
$ docker exec prueba ps
PID   USER     TIME  COMMAND
    1 root      0:00 sleep 300
    7 root      0:00 ps
```

(`docker run -d` también imprime el identificador del contenedor: se sacó de la salida.)

1. **Desde la máquina**, `sleep 300` es un proceso más: tiene el PID 295233, corre como `root` y lo lista `ps`, como cualquier otro. Su padre no es la shell del sobrino: `ps -o pid,args -p 295210` muestra `/usr/bin/containerd-shim-runc-v2`, un programa que se instaló con Docker.
2. **Desde adentro**, el mismo proceso tiene el PID 1, y `ps` muestra solo dos procesos: `sleep` y el mismo `ps`. Los otros cientos de procesos de la máquina no aparecen.
3. **No son dos procesos.** Es uno solo, con dos números: el núcleo lo puso en un **espacio de nombres de procesos** (*PID namespace*) nuevo, donde la numeración empieza de 1. Desde adentro solo se ven los procesos de ese espacio; desde afuera se ven todos, también los de adentro.

Cada proceso tiene en `/proc/<pid>/ns/` una entrada por cada espacio de nombres al que pertenece, con un número: si dos procesos muestran el mismo número, están en el mismo espacio. En la prueba propia:

```text
$ readlink /proc/self/ns/pid /proc/self/ns/uts
pid:[4026531836]
uts:[4026531838]
$ docker exec prueba readlink /proc/1/ns/pid
pid:[4026535269]
$ docker exec prueba readlink /proc/1/ns/uts
uts:[4026535267]
$ docker exec prueba hostname
9a1241145f5c
```

El contenedor tiene otro espacio de procesos y otro de nombre de máquina (*UTS*): por eso `hostname` adentro muestra un nombre propio, el comienzo del identificador del contenedor. Linux tiene ocho clases de espacios de nombres; las que más vas a ver en un contenedor son estas:

| Espacio de nombres | Qué ve aparte el contenedor |
| --- | --- |
| PID | Sus procesos, numerados desde 1 |
| Mount | Su árbol de archivos: arranca con los de la imagen |
| UTS | Su nombre de máquina |
| Network | Sus interfaces de red y sus puertos |
| User | Sus números de cuenta, si se configura (Docker no lo hace si no se le pide) |

Un espacio de nombres cambia **lo que el proceso ve**. No le pone un núcleo propio: el que atiende sus llamadas es el mismo de la máquina.

## Para completar: lo que puede usar

Lo que un contenedor puede gastar lo controla otra pieza del núcleo, los **grupos de control** (*cgroups*): cada contenedor queda en un grupo, y el núcleo lleva la cuenta de lo que usa el grupo entero y le pone un tope. `--memory` y `--cpus` de `docker run` fijan esos topes, y adentro del contenedor se leen en `/sys/fs/cgroup`:

```text
$ docker run --rm --network none --memory 64m alpine:3.22 sh -c 'cat /sys/fs/cgroup/memory.max; free -m | head -2'
67108864
              total        used        free      shared  buff/cache   available
Mem:          15394        4992        1053        3974        9349        6097
$ docker run --rm --network none --cpus 1 alpine:3.22 sh -c 'cat /sys/fs/cgroup/cpu.max; nproc'
100000 100000
16
$ nproc
16
```

`memory.max` es el tope de memoria, en bytes:

$$
64 \times 1024 \times 1024 = 67\,108\,864
$$

`cpu.max` tiene dos números: cuántos microsegundos de CPU puede usar el grupo en cada período y cuánto dura el período. Con `100000 100000`, el grupo puede usar 100 000 µs de CPU cada 100 000 µs:

$$
\frac{100\,000\ \mu\text{s}}{100\,000\ \mu\text{s}} = 1 \text{ CPU}
$$

Pero `free -m` muestra 15 394 MB, la memoria de toda la computadora, y `nproc` muestra 16, igual que afuera. Compará con la clase 3: en la máquina virtual, `nproc` mostraba las CPU virtuales que elegiste, y cambiaba cuando las cambiabas con la máquina apagada; `free -m` mostraba un total un poco menor que la memoria base, como los 1967 MB de Abril con 2048 MB asignados.

Completá en papel la razón, sin seguir leyendo: en la máquina virtual, `nproc` y `free` mostraban lo asignado porque…; en el contenedor muestran lo de toda la computadora porque… Pensá qué núcleo responde en cada caso y qué hardware ve ese núcleo. Anotá también qué mostrarían `cpu.max` y `nproc` en la misma computadora con `--cpus 0.5`. El chequeo pregunta por esto.

> **Fuente:** los tipos de espacios de nombres, qué aísla cada uno y el directorio `/proc/<pid>/ns/`, de [namespaces(7)](https://man7.org/linux/man-pages/man7/namespaces.7.html), secciones «Namespace types» y «The /proc/pid/ns/ directory»; que el primer proceso de un espacio de procesos nuevo tiene el PID 1, de [pid_namespaces(7)](https://man7.org/linux/man-pages/man7/pid_namespaces.7.html); que `nproc` cuenta las CPU disponibles para el proceso, de [nproc(1)](https://man7.org/linux/man-pages/man1/nproc.1.html); que `/proc/meminfo`, de donde lee `free`, informa la memoria del sistema, de [proc_meminfo(5)](https://man7.org/linux/man-pages/man5/proc_meminfo.5.html). Las páginas de manual solo se enlazan. Los formatos de `memory.max` y `cpu.max`, de [Control Group v2](https://docs.kernel.org/admin-guide/cgroup-v2.html), de la documentación del núcleo Linux, secciones «CPU Interface Files» y «Memory Interface Files», que solo se enlaza (GPL 2). Que Docker crea espacios de nombres y grupos de control para cada contenedor, de «Kernel namespaces» y «Control groups» en [Docker Engine security](https://docs.docker.com/engine/security/), y qué fijan `--memory` y `--cpus`, de [Resource constraints](https://docs.docker.com/engine/containers/resource_constraints/), de Docker, que solo se enlazan (Apache 2.0). El caso, la tabla y las salidas (de pruebas propias) son propios.
