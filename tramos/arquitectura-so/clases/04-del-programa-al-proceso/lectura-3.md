# Los procesos de tu Linux

En la práctica vas a mirar procesos reales en la máquina virtual de la clase 3. Este bloque te da las herramientas y un caso para decidir vos.

## Quién crea a quién

Todo proceso, salvo los primeros que arranca el sistema, lo crea otro proceso, su **padre**. Cuando escribís un comando en la terminal, la **shell**, el programa que lee lo que escribís (en Debian, `bash`), le pide al sistema operativo un proceso nuevo para ese comando. En los sistemas tipo Unix, un proceso crea a otro con la llamada al sistema `fork`, que hace un hijo casi igual al padre; el hijo puede después cambiar su programa por otro.

En un script de `bash`, la variable especial `$$` vale el PID de la shell que lo ejecuta, y la variable `PPID`, el PID de su padre.

## Mirar con ps

`ps` muestra una foto de los procesos en el momento en que corre. Sin opciones de selección, muestra los de tu usuario asociados a tu terminal. Con `-o` elegís las columnas:

```sh
ps -o pid,ppid,stat,rss,cmd
```

- `PID` y `PPID`: el identificador del proceso y el de su padre.
- `STAT`: el estado.
- `RSS`: la memoria residente (*resident set size*), en KiB: la memoria física que usa el proceso y no está en el disco.
- `CMD`: el comando con sus argumentos.

La primera letra de `STAT` es el estado. Estas son las que más vas a ver, contadas con palabras propias a partir de la página de manual de `ps`:

| Letra | Qué quiere decir |
| --- | --- |
| `R` | El proceso está corriendo, o está en la cola de los que pueden correr: junta en ejecución y listo |
| `S` | Duerme hasta que pase algo que espera, y una señal lo puede despertar antes |
| `D` | Duerme y no atiende señales hasta que termine lo que espera, que en general es una entrada y salida |
| `T` | Lo frenó una señal del control de trabajos de la shell, como la que manda Ctrl+Z |
| `Z` | Ya terminó, pero su padre todavía no levantó el resultado: es un proceso zombi (*zombie*) |

Las letras que siguen agregan detalles: `s` marca al líder de una sesión, como la shell con la que entraste, y `+`, a un proceso del grupo que tiene la terminal en primer plano.

## Mirar en /proc

Linux muestra cada proceso como una carpeta, `/proc/<PID>`. Tres archivos te sirven:

- `/proc/<PID>/status`: entre otras líneas, `Name`, `State`, `Pid`, `PPid`, `VmRSS` (la memoria residente) y `Threads`.
- `/proc/<PID>/fd/`: una entrada por cada archivo abierto, con el número de su descriptor; cada una es un enlace al archivo de verdad.
- `/proc/<PID>/maps`: las regiones de memoria del proceso, una por línea, con sus direcciones virtuales, sus permisos (`r` leer, `w` escribir, `x` ejecutar, y `p` si es privada) y el archivo del que salen, si salen de uno.

## Un caso para decidir

Caso ficticio. Iván entra a su máquina virtual con Debian, de una sola CPU, y escribe este script, `espera.sh`:

```sh
#!/bin/bash
echo "Copia con PID $$; mi padre es $PPID"
sleep 600
```

Lo ejecuta dos veces en segundo plano, con `bash espera.sh &` y otra vez `bash espera.sh &`, y enseguida corre `ps`:

```text
    PID    PPID STAT   RSS CMD
    812     790 Ss    5120 -bash
    845     812 S     3640 bash espera.sh
    846     845 S     1792 sleep 600
    848     812 S     3652 bash espera.sh
    849     848 S     1788 sleep 600
    851     812 R+    4210 ps -o pid,ppid,stat,rss,cmd
```

En papel, sin seguir leyendo, anotá:

- quién es el padre de cada `bash espera.sh` y de cada `sleep 600`, y qué hizo cada copia del script para que exista su `sleep`;
- qué mostró cada copia en la línea del `echo`;
- por qué casi todos están en `S` y uno solo en `R`;
- si podés sumar 3640 y 3652 y decir que las dos copias de `bash` ocupan, juntas, 7292 KiB de memoria física.

Decidilo solo, sin ayuda: el chequeo pregunta por estos puntos.

## Para llevarte

- Un programa es un archivo; un proceso es ese programa en ejecución, con su PID, sus registros, su espacio de direcciones y sus archivos abiertos. Dos procesos del mismo programa no comparten sus datos, aunque usen las mismas direcciones virtuales.
- Con una CPU corre un proceso por vez. El sistema operativo los turna: listo y en ejecución los mueve el scheduler, y un proceso que espera una entrada y salida queda bloqueado hasta que termina.
- Para sacar un proceso de la CPU y retomarlo, el sistema guarda sus registros en el bloque de control del proceso y los vuelve a cargar cuando le toca.
- En Linux, `ps` y `/proc/<PID>` muestran el PID, el padre, el estado, la memoria y los archivos abiertos de cada proceso.

> **Fuente:** que la shell pide un proceso nuevo para cada comando sale del capítulo 4 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf), de Remzi y Andrea Arpaci-Dusseau, §4.2, que solo se enlaza (sin licencia abierta). La creación con `fork` se adaptó de [Proceso (informática)](https://es.wikipedia.org/w/index.php?title=Proceso_%28inform%C3%A1tica%29&oldid=163215043), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). `$$` y `PPID` salen de la página de manual [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html), secciones «Special Parameters» y «Shell Variables», que solo se enlaza. La selección por omisión de `ps`, sus columnas y los códigos de estado salen de [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html); los archivos de `/proc`, de [proc_pid_status(5)](https://man7.org/linux/man-pages/man5/proc_pid_status.5.html), [proc_pid_fd(5)](https://man7.org/linux/man-pages/man5/proc_pid_fd.5.html) y [proc_pid_maps(5)](https://man7.org/linux/man-pages/man5/proc_pid_maps.5.html); las cuatro páginas solo se enlazan. Cambios: las páginas de manual se resumen con palabras propias, sin traducir su texto; el caso de Iván, su script y la salida de `ps` son propios.
