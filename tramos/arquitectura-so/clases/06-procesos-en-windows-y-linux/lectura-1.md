# Un proceso para Windows, un proceso para Linux

## Dos listados del mismo programa

Caso ficticio. La ferretería de la pregunta previa usa `copias`, un programa propio de esta clase que guarda los archivos del negocio cada noche. Tiene tres hilos: el principal, que reparte el trabajo, uno que copia y otro que comprime. Corre en la máquina virtual con Debian y, compilado para Windows, en la computadora del mostrador. En las dos lo lanza un script nocturno: `noche.sh` en Linux, que corre `bash` con el PID 1302, y `noche.cmd` en Windows, que corre `cmd.exe` con el PID 5904.

Una noche, mientras copia, alguien mira los dos sistemas. En Linux, con el `ps -L` de la clase 5:

```text
$ ps -L -o pid,ppid,lwp,nlwp,stat,cmd -C copias
    PID    PPID     LWP NLWP STAT CMD
   1310    1302    1310    3 Sl   ./copias
   1310    1302    1312    3 Sl   ./copias
   1310    1302    1313    3 Sl   ./copias
```

En Windows, en PowerShell, con dos comandos: el primero pide los datos del proceso a la clase `Win32_Process` y el segundo, la lista de hilos a `Get-Process`.

```text
PS> Get-CimInstance Win32_Process -Filter "Name='copias.exe'" |
>>   Format-Table ProcessId, ParentProcessId, ThreadCount, HandleCount, Name

ProcessId ParentProcessId ThreadCount HandleCount Name
--------- --------------- ----------- ----------- ----
     6248            5904           3          97 copias.exe

PS> (Get-Process -Id 6248).Threads | Format-Table Id, ThreadState

  Id ThreadState
  -- -----------
6252        Wait
7016        Wait
3480     Running
```

Tres filas en un listado, una en el otro. ¿Es el mismo programa armado de otra manera, o cada sistema llama «proceso» a otra cosa? Para contestarlo hace falta saber qué dice cada sistema.

## Qué es un proceso para Windows

La documentación de Windows separa las dos cosas con claridad. Un **proceso** reúne los recursos que hacen falta para ejecutar un programa: un espacio de direcciones virtual, el código ejecutable, *handles* abiertos a objetos del sistema, un contexto de seguridad, un identificador de proceso único, variables de entorno, una clase de prioridad, un tamaño mínimo y máximo de su working set (conjunto de trabajo), y **al menos un hilo**. Todo proceso arranca con un solo hilo, el **hilo principal** (*primary thread*), y cualquiera de sus hilos puede crear otros.

Un **hilo** es lo que el sistema elige para ejecutar: el que corre es el hilo, no el proceso. Todos los hilos de un proceso comparten su espacio de direcciones y sus recursos. Cada hilo tiene, además, sus exception handlers (manejadores de excepciones), su prioridad, su almacenamiento local, un identificador de hilo único y su **contexto**: sus registros, una pila en modo kernel (el núcleo del sistema operativo) y una pila de usuario dentro del espacio de direcciones del proceso.

Es el mismo reparto de la clase 5: los registros y la pila son de cada hilo; la memoria y lo abierto, del proceso. Un **handle** es la forma en que un proceso usa un objeto del sistema: un archivo, pero también un hilo, otro proceso o un evento. Cada handle es una entrada en una tabla que el sistema mantiene, y `HandleCount` dice cuántos tiene abiertos el proceso.

## Qué es un proceso para Linux

El kernel de Linux cuenta la historia de otra manera, aunque llega al mismo lugar. Un hilo se crea con la llamada `clone` y una opción, `CLONE_THREAD`, que lo pone en el **grupo de hilos** de quien lo crea. Todos los hilos de un grupo comparten un PID, que adentro del kernel se llama **TGID** (*thread group identifier*), y `getpid` devuelve ese número. Cada hilo tiene además su **TID**, único en todo el sistema, que en `ps` es la columna `LWP`. El primer hilo del grupo tiene un TID igual al PID.

Por eso la página de manual de `clone` llama «procesos» a los hilos de un grupo, y `ps` sin `-L` muestra uno solo: lo que hace un proceso, para las herramientas y para quien usa el sistema, es compartir el PID.

| | Windows | Linux |
| --- | --- | --- |
| Identifica al proceso | `ProcessId`, el PID | El PID, que es el TGID del grupo de hilos |
| Identifica a cada hilo | Un identificador de hilo único en el sistema | El TID (`LWP` en `ps`); el del primer hilo es igual al PID |
| Cuántos hilos tiene | `ThreadCount` | `NLWP` en `ps`, `Threads` en `/proc/<PID>/status` |
| Lo que tiene abierto | Handles a objetos del sistema (`HandleCount`) | Descriptores de archivo (`/proc/<PID>/fd`) |
| Quién lo creó | `ParentProcessId` | `PPID` |

```mermaid
flowchart TB
  accTitle: El mismo programa en Windows y en Linux
  accDescr: En Windows, el proceso 6248 tiene el espacio de direcciones y los handles, y sus tres hilos, 6252, 7016 y 3480, lo comparten. En Linux, el grupo de hilos 1310 tiene el espacio de direcciones y los descriptores, y sus tres hilos, 1310, 1312 y 1313, lo comparten.
  W[Windows: proceso 6248, con espacio de direcciones y handles]
  W1[Hilo 6252] --> W
  W2[Hilo 7016] --> W
  W3[Hilo 3480] --> W
  L[Linux: grupo de hilos 1310, con espacio de direcciones y descriptores]
  L1[Hilo 1310] --> L
  L2[Hilo 1312] --> L
  L3[Hilo 1313] --> L
```

## Un caso resuelto: los dos listados de `copias`

1. **Linux.** Las tres filas tienen el mismo PID, el 1310, y `NLWP` dice 3: es **un proceso con tres hilos**. El hilo con `LWP` 1310 es el principal, porque su TID es igual al PID; el 1312 y el 1313 son los que creó después.
2. **Windows.** Hay una sola fila, `ProcessId` 6248, con `ThreadCount` 3, y la lista de `Get-Process` muestra tres identificadores de hilo: también es **un proceso con tres hilos**.
3. **¿Cuál es el hilo principal en Windows?** Ninguno de los tres se llama 6248. La documentación de Windows le da a cada hilo su propio identificador y no dice que el del hilo principal tenga que ver con el del proceso. Con esta lista sola, no se puede saber cuál es.
4. **El padre.** `PPID` 1302 y `ParentProcessId` 5904 dicen lo mismo en los dos sistemas: quién creó el proceso, el `bash` de `noche.sh` y el `cmd.exe` de `noche.cmd`.
5. **Lo que no se compara.** Los 97 handles no son 97 archivos: un handle puede ser un archivo, un hilo o un evento. Para comparar con Linux habría que mirar de qué es cada uno.

La diferencia de filas es de las herramientas: `ps -L` muestra una fila por hilo y `Win32_Process`, una por proceso. El programa es el mismo y está armado igual en los dos sistemas: un proceso, tres hilos, un espacio de direcciones que comparten.

> **Fuente:** lo que tiene un proceso y lo que tiene un hilo en Windows, el hilo principal y que los hilos comparten el espacio de direcciones se adaptó de [About Processes and Threads](https://learn.microsoft.com/en-us/windows/win32/procthread/about-processes-and-threads); que el identificador de proceso y el de hilo son únicos en el sistema, de [Process Handles and Identifiers](https://learn.microsoft.com/en-us/windows/win32/procthread/process-handles-and-identifiers) y [Thread Handles and Identifiers](https://learn.microsoft.com/en-us/windows/win32/procthread/thread-handles-and-identifiers); qué son `ProcessId`, `ParentProcessId`, `ThreadCount` y `HandleCount`, y que cada handle es una entrada en una tabla, de la [clase Win32_Process](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-process); que hay handles de archivos, de procesos, de hilos y de eventos, entre otros, de la lista de [Inheritance](https://learn.microsoft.com/en-us/windows/win32/procthread/inheritance). Todos son de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción, recorte y reordenamiento. El grupo de hilos, el TGID y que `getpid` lo devuelve salen de la descripción de `CLONE_THREAD` en la página de manual [clone(2)](https://man7.org/linux/man-pages/man2/clone.2.html), y el TID del primer hilo, de [gettid(2)](https://man7.org/linux/man-pages/man2/gettid.2.html), sección «Description»; las dos solo se enlazan y se resumen con palabras propias. El programa `copias`, los scripts, los listados, la tabla y el diagrama son propios.
