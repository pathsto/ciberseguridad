# Los hilos de tu Linux

En la práctica vas a mirar los hilos de un programa propio en la máquina virtual de la clase 3. Este bloque te da las herramientas y un caso para decidir vos.

## Un PID, varios identificadores de hilo

En Linux, todos los hilos de un proceso tienen el mismo PID, pero cada uno tiene su **identificador de hilo** (*thread ID*, TID). En un proceso de un solo hilo, el TID es igual al PID. En un proceso con varios, el primer hilo, el que arrancó el programa, tiene un TID igual al PID; los que crea después tienen TID nuevos.

Un programa en C crea un hilo con `pthread_create`, que le dice qué función tiene que ejecutar. Después de crearlo, no se sabe cuál sigue primero, el que lo creó o el nuevo. Con `pthread_join`, un hilo espera a que otro termine. Si el programa termina, porque un hilo llama a `exit` o porque el hilo principal vuelve de `main`, terminan todos sus hilos.

## Mirar con ps -L

Con `-L`, `ps` muestra una fila por hilo en vez de una por proceso:

```sh
ps -L -o pid,ppid,lwp,nlwp,stat,rss,cmd
```

- `LWP`: el identificador del hilo. El nombre viene de *light weight process*, proceso liviano.
- `NLWP`: cuántos hilos tiene el proceso.
- En `STAT`, la `l` después de la letra del estado marca a un proceso con varios hilos.

Las demás columnas son las de la clase 4.

## Mirar en /proc

- En `/proc/<PID>/status`, la línea `Threads` dice cuántos hilos tiene el proceso, y `Tgid`, el identificador del grupo de hilos, que es el PID.
- `/proc/<PID>/task/` tiene una carpeta por hilo, con el TID como nombre. Adentro hay los mismos archivos que en `/proc/<PID>`. Lo que comparten todos los hilos del proceso se ve igual en todas las carpetas; lo que es de cada hilo puede ser distinto, como el estado de su `status`.

## Un caso para decidir

Caso ficticio. Ana entra a su máquina virtual con Debian y compila un programa propio, `hilos`. El programa crea dos hilos, A y B. Cada uno suma 1000 veces en una variable global, `total`, y lleva su cuenta en una variable local, `propias`; después muestra la dirección virtual de las dos variables y espera 600 segundos. Ana lo ejecuta en segundo plano, con `./hilos 1000 600 &`, y el programa muestra:

```text
PID 941
A: &total=0x55d1c3a4c010 &propias=0x7f3a2b7fee3c propias=1000
B: &total=0x55d1c3a4c010 &propias=0x7f3a2affde3c propias=1000
```

Enseguida corre `ps`:

```text
    PID    PPID     LWP NLWP STAT   RSS CMD
    920     905     920    1 Ss    5104 -bash
    941     920     941    3 Sl    1480 ./hilos 1000 600
    941     920     943    3 Sl    1480 ./hilos 1000 600
    941     920     944    3 Sl    1480 ./hilos 1000 600
    946     920     946    1 R+    4300 ps -L -o pid,ppid,lwp,nlwp,stat,rss,cmd
```

En papel, sin seguir leyendo, anotá:

- cuántos procesos y cuántos hilos tiene `hilos`, y qué fila es el hilo que arrancó el programa;
- qué dicen las dos líneas de A y B sobre lo que comparten los hilos y lo que tiene cada uno;
- si podés sumar las tres filas de `RSS` y decir que el programa ocupa 4440 KiB de memoria física;
- si esperás que `/proc/941/task/943/maps` y `/proc/941/task/944/maps` muestren lo mismo o algo distinto.

Decidilo solo, sin ayuda: el chequeo pregunta por estos puntos.

## Para llevarte

- Un hilo es una línea de ejecución dentro de un proceso: tiene su contador de programa, sus registros y su pila, y comparte con los otros hilos las instrucciones, los datos globales, el heap y los archivos abiertos.
- Los hilos de un proceso traducen con la misma tabla de páginas: una variable global es la misma para todos, y entre ellos no hay permisos que los separen.
- Una suma en una variable compartida son varias instrucciones. Si el sistema cambia de hilo en el medio, una suma se puede perder, y el resultado cambia de una corrida a otra: es una race condition.
- En Linux, `ps -L` y `/proc/<PID>/task` muestran los hilos de cada proceso, con el mismo PID y un identificador de hilo para cada uno.

> **Fuente:** el TID, su relación con el PID y el del primer hilo salen de la página de manual [gettid(2)](https://man7.org/linux/man-pages/man2/gettid.2.html), secciones «Description» y «Notes»; `pthread_create`, `pthread_join`, que no se sabe qué hilo sigue y que `exit` o la vuelta de `main` terminan todos los hilos, de [pthread_create(3)](https://man7.org/linux/man-pages/man3/pthread_create.3.html), secciones «Description» y «Notes». Las opciones y columnas de `ps` salen de [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html), secciones «Thread display», «Process state codes» y «Standard format specifiers»; `Threads` y `Tgid`, de [proc_pid_status(5)](https://man7.org/linux/man-pages/man5/proc_pid_status.5.html), y la carpeta `task`, de [proc_pid_task(5)](https://man7.org/linux/man-pages/man5/proc_pid_task.5.html). Todas solo se enlazan y se resumen con palabras propias. El caso de Ana, su programa y sus salidas son propios.
