# Dos sistemas, una tabla

**Ayuda permitida: documentación** en los tramos 1 a 3: el índice del libro, la documentación de Microsoft y las páginas de manual de Linux. En el tramo 4, **sin ayuda**: lo que juntaste en los tramos anteriores y lo que viste en la clase. Todo es gratis y sin cuenta: el índice del libro y la documentación están abiertos en la web, y no hace falta tener Windows, porque el tramo 3 trae un listado para quien no lo tenga.

**Antes de comprobar** escribí qué esperás: qué muestra un comando, qué número va a tener una columna, qué le va a pasar a un proceso. **Después** compará y explicá la diferencia. Cerrá cada tramo con algo que tu evidencia demuestra y algo que no. Lo del tramo 2 suma al registro del servidor del tramo: guardalo.

A lo largo de la práctica vas a completar esta tabla. Copiala en tu cuaderno o en un archivo:

| Fila | Linux: qué columna o archivo | Linux: tu valor | Windows: qué columna o propiedad | Windows: valor |
| --- | --- | --- | --- | --- |
| Identificador del proceso | | | | |
| Identificadores de los hilos | | | | |
| Cuál es el hilo principal | | | | |
| Cuántos hilos | | | | |
| Padre, mientras vive | | | | |
| Padre, después de que termina | | | | |
| Lo que tiene abierto | | | | |
| Memoria física | | | | |

## 1. El índice y la documentación (25 min)

1. **Antes de abrir nada**, escribí con tus palabras qué creés que tiene un proceso en Windows y qué tiene cada hilo, y qué le pasa a un proceso cuando termina el que lo creó.
2. Abrí la página de [Windows Internals, Part 1](https://www.microsoftpressstore.com/store/windows-internals-part-1-system-architecture-processes-9780735684188) en Microsoft Press y buscá la pestaña o la sección «Table of Contents», en inglés. Para cada tema, anotá el capítulo y la sección donde lo buscarías: cómo se crea un proceso; qué pasa cuando termina; qué hay dentro de un hilo; cómo se mira lo que hace un hilo; las pilas; el working set; la traducción de direcciones. No hace falta el libro: solo el índice.
3. Abrí [About Processes and Threads](https://learn.microsoft.com/en-us/windows/win32/procthread/about-processes-and-threads). Copiá la lista de lo que tiene un proceso y la de lo que tiene un hilo. Al lado de cada elemento, anotá su equivalente en Linux según las clases 4 y 5, o «todavía no lo vimos».
4. Abrí [Terminating a Process](https://learn.microsoft.com/en-us/windows/win32/procthread/terminating-a-process) y [Terminating a Thread](https://learn.microsoft.com/en-us/windows/win32/procthread/terminating-a-thread). Copiá, con la sección, qué hace terminar un proceso, qué pasa con sus hijos y qué pasa si termina el único hilo activo.
5. Compará con la página de manual [pthread_exit(3)](https://man7.org/linux/man-pages/man3/pthread_exit.3.html): ¿qué frase de Linux dice lo mismo que la última de tu punto 4?

**Para retomar:** dejá juntas tu respuesta de antes, las secciones del índice y las citas con su página.

## 2. Procesos en tu Linux (55 min)

Arrancá la máquina virtual con Debian de la clase 3 y entrá con tu usuario. Vas a usar `hilos`, el programa de dos hilos de la clase 5. Si no lo tenés, volvé a escribirlo y compilarlo como en el tramo 2 de esa práctica.

1. **Antes de correrlo**, completá la columna «Linux: qué columna o archivo» de la tabla y escribí qué valor esperás en cada fila, salvo las dos del padre.
2. Corré `./hilos 1000 600 &` y, mientras espera, copiá la salida de:

   ```sh
   ps -L -o pid,ppid,lwp,nlwp,stat,rss,cmd -C hilos
   grep -E '^(Tgid|Pid|PPid|Threads|VmRSS)' /proc/<PID>/status
   ls /proc/<PID>/fd | wc -l
   ```

   Completá «Linux: tu valor» en las filas que puedas. Para cada una, marcá **igual a lo que esperaba**, **distinto** o **no se puede saber con esta salida**.
3. **Un huérfano.** Antes de correrlo, escribí qué `PPID` esperás que tenga el hijo después de que termine su padre. Después:

   ```sh
   bash -c 'sleep 600 & echo "hijo $!"; echo "padre $$"'
   ps -o pid,ppid,stat,cmd -p <hijo>
   ```

   El `bash` que lanzaste crea un `sleep` en segundo plano, muestra los dos números y termina. Si el `PPID` del hijo no es el del padre ni el 1, averiguá quién es con `ps -o pid,cmd -p <PPID>` y buscá en la página de manual [PR_SET_CHILD_SUBREAPER(2const)](https://man7.org/linux/man-pages/man2/PR_SET_CHILD_SUBREAPER.2const.html) qué es un *subreaper*. Completá la fila «Padre, después de que termina».
4. **Un `exec`.** Antes de correrlo, escribí qué PID esperás que tenga el `sleep`. Después:

   ```sh
   bash -c 'echo "PID $$"; exec sleep 601' &
   ps -o pid,ppid,cmd -C sleep
   ```

   ¿Qué fila corresponde a este `sleep`? ¿Qué número mostró el `bash` y qué número tiene el `sleep`? Explicalo con la sección «Effect on process attributes» de [execve(2)](https://man7.org/linux/man-pages/man2/execve.2.html).
5. Terminá lo que dejaste corriendo: `kill <PID de hilos> <hijo> <PID del sleep 601>`, y comprobá con `ps` que no quedó nada.

**Para retomar:** guardá las salidas, la tabla con lo esperado y lo observado, y tus explicaciones.

## 3. Un listado de Windows (40 min)

Hay dos caminos. Elegí uno y decí cuál en la entrega.

**A. Si tenés Windows.** PowerShell viene instalado y no hace falta ser administrador. Antes de cada comando, escribí qué esperás.

```powershell
cmd /c start "" /min ping -n 600 127.0.0.1
Get-CimInstance Win32_Process -Filter "Name='ping.exe'" |
  Format-Table ProcessId, ParentProcessId, ThreadCount, HandleCount, Name
(Get-Process -Id <ProcessId>).Threads | Format-Table Id, ThreadState
Get-Process -Id <ProcessId> |
  Format-Table Id, ProcessName, @{n='WS(K)';e={[int]($_.WorkingSet64/1KB)}}, HandleCount
Get-Process -Id <ParentProcessId>
```

El primer comando le pide a un `cmd.exe` que abra `ping` en otra ventana, minimizada, y termina. Cuando hayas terminado, cerrá el `ping` con `Stop-Process -Id <ProcessId>`.

**B. Si no tenés Windows.** Usá este listado. Es de un caso ficticio, propio de esta clase, con los mismos comandos; en una computadora real los números van a ser otros.

```text
PS> cmd /c start "" /min ping -n 600 127.0.0.1
PS> Get-CimInstance Win32_Process -Filter "Name='ping.exe'" |
>>   Format-Table ProcessId, ParentProcessId, ThreadCount, HandleCount, Name

ProcessId ParentProcessId ThreadCount HandleCount Name
--------- --------------- ----------- ----------- ----
     9412            8836           3          78 PING.EXE

PS> (Get-Process -Id 9412).Threads | Format-Table Id, ThreadState

  Id ThreadState
  -- -----------
9416        Wait
2196        Wait
7720        Wait

PS> Get-Process -Id 9412 |
>>   Format-Table Id, ProcessName, @{n='WS(K)';e={[int]($_.WorkingSet64/1KB)}}, HandleCount

  Id ProcessName WS(K) HandleCount
  -- ----------- ----- -----------
9412 PING         4180          78

PS> Get-Process -Id 8836
Get-Process: Cannot find a process with the process identifier 8836.
```

En los dos caminos:

1. Completá las columnas de Windows de la tabla. En la fila «Cuál es el hilo principal», decí si la salida alcanza para saberlo.
2. **Antes de mirar** la salida del último comando, escribí qué esperás que diga y por qué. Después explicá qué muestra sobre el `cmd.exe` y sobre `ParentProcessId`. ¿Qué tendrías que mirar si `Get-Process` hubiera mostrado un proceso con ese número? Usá la descripción de `ParentProcessId` en la [clase Win32_Process](https://learn.microsoft.com/en-us/windows/win32/cimwin32prov/win32-process).
3. Compará fila por fila con lo que viste en Linux. Marcá cada fila como **lo mismo con otro nombre**, **parecido pero no comparable directamente** o **distinto**, y justificá con la documentación.

**Para retomar:** guardá la tabla completa y tus justificaciones.

## 4. El informe de Marta (40 min)

Caso ficticio. Marta administra las computadoras de la ferretería. Pasa las copias nocturnas de Windows a la máquina virtual con Linux y escribe en su informe:

«En Linux el programa se volvió más pesado: `ps -L` muestra tres procesos `copias` con 2216 KiB de RSS cada uno, 6648 KiB en total, cuando en Windows era un solo proceso. Además, en Windows el antivirus avisaba cada mañana que `copias.exe` tenía como padre al proceso 5904, que no existía, y una vez el 5904 era `notepad`: eso muestra que alguien le inyectaba código, y es un motivo más para dejar Windows. En Linux voy a hacer que `noche.sh` termine con `exec ./copias`: así `copias` se queda con el PID del script y no queda ningún huérfano.»

Decidí qué firmarías del informe. **Antes de buscar evidencia**, escribí tu predicción para cada una de las tres afirmaciones. Después juntá lo que la sostiene o la contradice con lo que hiciste en los tramos 2 y 3 y con la documentación. Entregá tu dictamen sobre cada afirmación, la versión que firmarías y qué parte del caso no podés comprobar desde tu máquina virtual.

**Para retomar:** guardá tu predicción, la evidencia y el dictamen antes de abrir la solución.

> **Fuente:** el índice de *Windows Internals, Part 1*, de Pavel Yosifovich, Mark E. Russinovich, Alex Ionescu y David A. Solomon, solo se enlaza (sin licencia abierta). Las páginas de Microsoft citadas son [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es) y se enlazan para leerlas en el original. Las páginas de manual solo se enlazan. Las opciones de `Get-CimInstance`, `Format-Table` y `Get-Process` salen de la documentación de PowerShell de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); `/min` y las comillas del título de `start` salen de la página de [start](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/start), de Microsoft, también CC BY 4.0. El listado del camino B y el caso de Marta son propios.
