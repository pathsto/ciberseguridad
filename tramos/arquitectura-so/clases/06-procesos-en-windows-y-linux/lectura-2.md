# Cómo nace y cómo termina un proceso

En la pregunta previa, un script lanzaba el programa y terminaba enseguida. Para saber qué le pasa a `copias` cuando eso ocurre, hay que ver cómo nace un proceso y qué lo termina en cada sistema.

## Cómo nace

**En Linux, en dos pasos.** La llamada `fork` crea un proceso nuevo **duplicando** al que la llama: el hijo tiene su propio PID, su `PPID` es el PID del padre, arranca con un solo hilo, el que llamó a `fork`, y su espacio de direcciones es una copia del de su padre, aparte desde ese momento. Para que el hijo ejecute otro programa hace falta un segundo paso, `execve`, que **reemplaza el programa** del proceso que la llama por uno nuevo, con pila, heap (montón) y datos nuevos. El proceso es el mismo: conserva sus atributos, salvo los que la página de manual enumera como excepciones, y el PID no está entre ellas.

¿Por qué dos pasos? El libro *Operating Systems: Three Easy Pieces* explica que la separación le sirve a la shell: entre `fork` y `exec` puede correr código en el hijo, por ejemplo para mandar la salida del programa a un archivo, antes de que empiece el programa nuevo.

**En Windows, en uno.** La función `CreateProcess` crea un proceso nuevo, que corre independiente del que lo creó, con el programa que se le indica y su hilo principal. Devuelve los handles y los identificadores del proceso nuevo y de su hilo principal. La documentación llama a esa relación padre e hijo «por simplicidad».

## Qué lo termina

Los dos sistemas coinciden más de lo que parece:

| Qué pasa | Windows | Linux |
| --- | --- | --- |
| Un hilo pide terminar el proceso | `ExitProcess`, desde cualquier hilo | `exit`, desde cualquier hilo |
| Termina el último hilo | El proceso termina | El proceso termina, como con `exit` |
| Otro proceso lo termina | `TerminateProcess` | Una señal, como la que manda `kill` |
| El hilo principal vuelve de `main` | Algunas bibliotecas de C llaman a `ExitProcess` | Termina el proceso con todos sus hilos |
| Un hilo termina solo él y no es el último | `ExitThread`: siguen los demás | `pthread_exit`: siguen los demás |

Cuando un proceso termina, terminan **todos sus hilos**: en Windows, quedan marcados para terminar; en Linux, `exit` termina todos los hilos del proceso.

## Qué pasa con los hijos

**Ninguno de los dos sistemas termina a los hijos** cuando termina el padre. La documentación de Windows lo dice con esas palabras. En Linux, la página de `_exit` dice qué pasa con ellos: los **adopta** el proceso `init`, el PID 1, o el *subreaper* más cercano, un proceso que pidió adoptar a los huérfanos de sus descendientes. El `PPID` del hijo cambia. Hay una excepción conocida: si el que termina es el que maneja una terminal, como la shell de una sesión, los procesos que esa terminal tiene en primer plano reciben la señal `SIGHUP`, que por defecto los termina. Es el sistema avisando que la terminal se cerró, no una regla sobre padres e hijos.

En Windows, la clase `Win32_Process` guarda en `ParentProcessId` el identificador **del proceso que lo creó**, y su documentación advierte tres cosas: los identificadores se reutilizan, así que solo identifican a un proceso mientras vive; el proceso de `ParentProcessId` puede haber terminado; y ese número puede corresponder ahora a otro proceso que lo recibió después. Para saber si el que figura es el padre de verdad, sugiere comparar las fechas de creación de los dos (`CreationDate`).

## Un caso para completar

Caso ficticio, con los listados de la primera lectura. `noche.sh` lanza `copias` en segundo plano y termina. A la mañana, en Linux:

```text
$ ps -o pid,ppid,nlwp,cmd -C copias
    PID    PPID NLWP CMD
   1310       1    3 ./copias
```

Leelo así:

1. El PID sigue siendo 1310: es el mismo proceso, que siguió copiando. Que el padre termine no lo terminó.
2. Los tres hilos siguen: `NLWP` dice 3. Terminó otro proceso, el de `noche.sh`, no un hilo de `copias`.
3. El `PPID` pasó de 1302 a 1: como el `bash` de `noche.sh` terminó, a `copias` lo adoptó `init`. En una máquina con un *subreaper*, el `PPID` sería el de ese proceso.
4. El 1302 ya no es el padre de nadie: si mañana aparece otro proceso con ese número, `copias` no tiene nada que ver con él.

Ahora completalo vos, en papel, sin seguir leyendo. En Windows, `noche.cmd` lanzó `copias.exe` y su `cmd.exe`, el 5904, terminó. ¿Qué número muestra `ParentProcessId` en la fila del 6248? ¿Y qué concluirías si `Get-Process -Id 5904` mostrara un proceso llamado `notepad`? Escribí la razón con lo que dice la documentación de `Win32_Process`. Va al chequeo.

> **Fuente:** `fork`, su hijo con un solo hilo y la copia del espacio de direcciones, de la página de manual [fork(2)](https://man7.org/linux/man-pages/man2/fork.2.html), sección «Description»; el reemplazo del programa y los atributos que se conservan, de [execve(2)](https://man7.org/linux/man-pages/man2/execve.2.html), secciones «Description» y «Effect on process attributes»; que `exit` o volver de `main` terminan todos los hilos, de [pthread_create(3)](https://man7.org/linux/man-pages/man3/pthread_create.3.html), sección «Description»; que `pthread_exit` termina solo el hilo que la llama y que el proceso termina con su último hilo, de [pthread_exit(3)](https://man7.org/linux/man-pages/man3/pthread_exit.3.html), sección «Description»; quién adopta a los hijos, de [_exit(2)](https://man7.org/linux/man-pages/man2/_exit.2.html), sección «Description», y qué es un *subreaper*, de [PR_SET_CHILD_SUBREAPER(2const)](https://man7.org/linux/man-pages/man2/PR_SET_CHILD_SUBREAPER.2const.html); la señal `SIGHUP` al terminar quien maneja la terminal, de [exit(3)](https://man7.org/linux/man-pages/man3/exit.3.html), sección «Signals sent to other processes», y que una señal como la de `kill` termina el proceso entero, de [signal(7)](https://man7.org/linux/man-pages/man7/signal.7.html), sección «Signal dispositions». Todas solo se enlazan y se resumen con palabras propias. Por qué Unix separa `fork` y `exec` sale de §5.4 del capítulo 5 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-api.pdf), de Remzi y Andrea Arpaci-Dusseau, que solo se enlaza (sin licencia abierta) y se resume. `CreateProcess` se adaptó de [Create processes](https://learn.microsoft.com/en-us/windows/win32/procthread/creating-processes); qué termina un proceso y que no se terminan sus hijos, de [Terminating a Process](https://learn.microsoft.com/en-us/windows/win32/procthread/terminating-a-process); que un hilo termina solo él con `ExitThread` y qué pasa cuando termina, de [Terminating a Thread](https://learn.microsoft.com/en-us/windows/win32/procthread/terminating-a-thread); lo que guarda `ParentProcessId`, de la [clase Win32_Process](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-process). Todos son de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, recorte y la tabla comparativa. El caso y su listado son propios.
