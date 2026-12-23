# Solución de referencia: dos sistemas, una tabla

Compará con lo tuyo tramo por tramo. Lo que importa es que cada conclusión salga de una evidencia y que digas qué no demuestra.

## 1. El índice y la documentación

**El índice** (capítulo y sección de *Windows Internals, Part 1*):

| Tema | Dónde |
| --- | --- |
| Cómo se crea un proceso | Capítulo 3, «Creating a process» y «Flow of CreateProcess» |
| Qué pasa cuando termina | Capítulo 3, «Terminating a process» |
| Qué hay dentro de un hilo | Capítulo 4, «Thread internals» |
| Cómo se mira lo que hace un hilo | Capítulo 4, «Examining thread activity» |
| Las pilas | Capítulo 5, «Stacks» |
| El working set | Capítulo 5, «Working sets» |
| La traducción de direcciones | Capítulo 5, «Address translation» |

**About Processes and Threads**, con su equivalente en Linux según las clases 4 y 5:

| Windows | Linux |
| --- | --- |
| Proceso: espacio de direcciones virtual | El espacio de direcciones, con su tabla de páginas (clases 2 y 4) |
| Código ejecutable | Las instrucciones del programa (clase 4) |
| Handles abiertos a objetos del sistema | Los descriptores de archivo de `/proc/<PID>/fd`, parecidos pero no iguales (clase 4) |
| Contexto de seguridad | Todavía no lo vimos |
| Identificador de proceso | El PID |
| Variables de entorno | Todavía no lo vimos |
| Clase de prioridad | Todavía no lo vimos |
| Tamaño mínimo y máximo del working set | Todavía no lo vimos; el resident set es el `RSS` |
| Al menos un hilo | Un grupo de hilos con al menos uno (clase 5) |
| Hilo: exception handlers | Todavía no lo vimos |
| Prioridad del hilo | Todavía no lo vimos |
| Almacenamiento local del hilo | El almacenamiento local de cada hilo, en su pila (figura 26.1 del libro, clase 5) |
| Identificador de hilo | El TID |
| Contexto: registros, pila de kernel, bloque de entorno, pila de usuario | Los registros y la pila de cada hilo (clase 5); la pila de kernel y el bloque de entorno, todavía no |

**Terminating a Process** (sección «How Processes are Terminated»): un hilo llama a `ExitProcess`; termina el último hilo; un hilo llama a `TerminateProcess`; en un proceso de consola, Ctrl+C o Ctrl+Break; se apaga el sistema o se cierra la sesión. Al principio de la página: el sistema no termina a los hijos del proceso. **Terminating a Thread**: si el hilo es el único activo del proceso, el proceso termina.

**pthread_exit(3)**, sección «Description»: después de que termina el último hilo de un proceso, el proceso termina como si llamara a `exit` con estado 0. Es la misma regla.

## 2. Procesos en tu Linux

Tus números van a ser otros. Lo que se espera:

| Fila | Dónde | Lo esperable |
| --- | --- | --- |
| Identificador del proceso | `PID` en `ps`, `Tgid` y `Pid` en `status` | El mismo número en las tres filas de `ps -L` y en `Tgid` |
| Identificadores de los hilos | `LWP` en `ps -L`, las carpetas de `/proc/<PID>/task` | Tres números distintos |
| Cuál es el hilo principal | El `LWP` igual al PID | El que arrancó el programa y corre `main` |
| Cuántos hilos | `NLWP` y `Threads` | 3: el principal, A y B |
| Padre, mientras vive | `PPID`, `PPid` | Tu shell |
| Padre, después de que termina | `PPID` del huérfano | 1 o el PID de un *subreaper* |
| Lo que tiene abierto | `/proc/<PID>/fd` | Pocos descriptores: por lo menos 0, 1 y 2, la terminal |
| Memoria física | `RSS`, `VmRSS` | El mismo número en las tres filas de `ps -L` y en `VmRSS`: es del proceso |

**El huérfano.** El `sleep` siguió corriendo después de que su `bash` terminó, y su `PPID` dejó de ser el del padre: pasó a ser 1 o el de un *subreaper*, un proceso que pidió adoptar a los huérfanos de sus descendientes. Lo dice la página de `_exit(2)`: los hijos de un proceso que termina los hereda `init` o el *subreaper* más cercano. Lo que la salida no demuestra es qué pasaría con otro tipo de padre, como una shell que maneja la terminal: al cerrarse una terminal, sus procesos en primer plano reciben `SIGHUP`.

**El `exec`.** El número que mostró el `bash` y el PID del `sleep 601` son el mismo, y su `PPID` es tu shell: `execve` reemplazó el programa sin crear otro proceso, y el PID no está entre los atributos que no se conservan. No hubo huérfano, porque el padre del proceso nunca terminó.

## 3. Un listado de Windows

Con el listado del camino B:

- **Proceso:** el 9412, `PING.EXE`. **Hilos:** 3, con identificadores 9416, 2196 y 7720. **Principal:** la salida no alcanza para saberlo; ningún identificador de hilo tiene que ver con el 9412, y la documentación no los relaciona.
- **Padre:** `ParentProcessId` 8836, el `cmd.exe` del primer comando. `Get-Process -Id 8836` no lo encuentra: ese `cmd.exe` terminó apenas abrió el `ping`, y el `ping` siguió. Windows no lo terminó, y `ParentProcessId` siguió guardando el 8836.
- **Si hubiera aparecido un proceso con el 8836**, no sería el padre por tener ese número: los identificadores se reutilizan. Habría que comparar su `CreationDate` con la del `ping`, como sugiere la documentación de `Win32_Process`; si se creó después, no lo creó.
- **Lo abierto:** 78 handles. **Memoria:** 4180 KiB de working set.

La comparación:

| Fila | Clasificación | Por qué |
| --- | --- | --- |
| Identificador del proceso | Lo mismo con otro nombre | PID y `ProcessId` identifican al proceso mientras vive |
| Identificadores de los hilos | Lo mismo con otro nombre | TID y el `Id` de cada hilo son únicos en el sistema |
| Cuál es el hilo principal | Distinto | En Linux su TID es igual al PID; en Windows no hay una regla documentada |
| Cuántos hilos | Lo mismo con otro nombre | `NLWP` y `ThreadCount` |
| Padre, mientras vive | Lo mismo con otro nombre | `PPID` y `ParentProcessId` |
| Padre, después de que termina | Distinto | Linux le da un padre nuevo; Windows guarda el número del que lo creó |
| Lo que tiene abierto | Parecido pero no comparable directamente | Un handle puede ser un archivo, un hilo, un evento u otro objeto; un descriptor es un archivo abierto, un pipe (tubería) o algo que se usa como archivo |
| Memoria física | Parecido pero no comparable directamente | Los dos cuentan las páginas físicas del proceso, también las compartidas, y cada sistema tiene sus bibliotecas |

## 4. El informe de Marta

- **«Tres procesos, 6648 KiB»: no lo firmaría.** Las tres filas de `ps -L` tienen el mismo PID y `NLWP` 3: es un proceso con tres hilos, como en Windows. El `RSS` se repite en cada fila porque es del proceso, como viste con `hilos` en el tramo 2: la memoria física es 2216 KiB, y aun ese número cuenta páginas compartidas con otros procesos. Tampoco hay evidencia de que sea más pesado que en Windows: el working set de Windows de la tercera lectura era 5832 KiB, y ni siquiera esa comparación alcanza, porque cada sistema cuenta sus bibliotecas. La que firmaría: «En Linux, `copias` es un proceso con tres hilos y usa hasta 2216 KiB de memoria física; no comparé su memoria privada con la de Windows».
- **«El padre que no existía muestra una inyección»: no lo firmaría.** Que `ParentProcessId` diga 5904 y que el 5904 no exista es lo esperable: `noche.cmd` termina cada noche apenas lanza `copias.exe`, Windows no termina al hijo y `ParentProcessId` sigue guardando el número del que lo creó. Que una vez el 5904 fuera `notepad` también es esperable: los identificadores se reutilizan, como en el camino B del tramo 3. Para pensar en algo raro, primero habría que comparar la `CreationDate` del `notepad` con la de `copias.exe`, y aun así un padre que no coincide no prueba una inyección. La que firmaría: «El aviso del antivirus sale de un `ParentProcessId` que apunta a un padre que ya terminó, como pasa cada noche con `noche.cmd`; no es evidencia de una inyección». **No se puede comprobar desde la máquina virtual** qué vio el antivirus ni cuándo se creó cada proceso esa mañana: haría falta Windows y sus logs (archivos de registro).
- **«`exec ./copias`, sin huérfano»: lo firmaría, con una aclaración.** Con `exec`, `copias` pasa a ser el mismo proceso que `noche.sh`, con su PID, como el `sleep 601` del tramo 2: no se crea un hijo, así que no queda ninguno huérfano. La aclaración: su padre va a ser el que lanzó `noche.sh`, y para ese proceso el «script» no termina hasta que termina `copias`. Qué hace con eso el programa que lanza las copias nocturnas no se puede comprobar sin saber cuál es.

> **Fuente:** las secciones del índice salen de la página de [Windows Internals, Part 1](https://www.microsoftpressstore.com/store/windows-internals-part-1-system-architecture-processes-9780735684188) en Microsoft Press, que solo se enlaza. Las listas de lo que tiene un proceso y un hilo, y lo que termina un proceso o un hilo, se tradujeron de [About Processes and Threads](https://learn.microsoft.com/en-us/windows/win32/procthread/about-processes-and-threads), [Terminating a Process](https://learn.microsoft.com/en-us/windows/win32/procthread/terminating-a-process) y [Terminating a Thread](https://learn.microsoft.com/en-us/windows/win32/procthread/terminating-a-thread); lo de `ParentProcessId` y `CreationDate`, de la [clase Win32_Process](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-process); los tipos de handle, de [Inheritance](https://learn.microsoft.com/en-us/windows/win32/procthread/inheritance). Todas son de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y recorte. Las páginas de manual [pthread_exit(3)](https://man7.org/linux/man-pages/man3/pthread_exit.3.html), [_exit(2)](https://man7.org/linux/man-pages/man2/_exit.2.html), [execve(2)](https://man7.org/linux/man-pages/man2/execve.2.html) y [exit(3)](https://man7.org/linux/man-pages/man3/exit.3.html) solo se enlazan. El listado del camino B y el caso de Marta son propios.
