# Las columnas de la memoria

En la práctica vas a armar una tabla que compara un proceso en Linux y en Windows. Falta una fila: cuánta memoria física usa cada uno. Este bloque te da las dos definiciones y un caso para decidir vos.

## El working set de Windows

Windows llama **working set** (conjunto de trabajo) de un proceso a las páginas de su espacio de direcciones que se usaron hace poco. La documentación aclara que incluye **datos compartidos y privados**, y que entre los compartidos están las páginas con las instrucciones que ejecuta el programa, también las de sus bibliotecas (las DLL) y las del sistema. Cada proceso tiene un tamaño mínimo y uno máximo para su working set, y el sistema trata de mantener en memoria por lo menos el mínimo mientras el proceso está activo.

`Get-Process` lo muestra en la columna `WS` y lo guarda, en bytes, en la propiedad `WorkingSet64`.

## El resident set de Linux

En Linux, la columna `RSS` de `ps` es el **resident set size** (tamaño del conjunto residente): la memoria física, sin contar lo que está en el swap (el área de intercambio en el disco), que usa una tarea, en KiB. En `/proc/<PID>/status`, la línea `VmRSS` da el mismo dato y la página de manual dice que es la suma de tres partes: `RssAnon`, la memoria anónima, que no viene de un archivo; `RssFile`, los archivos mapeados en memoria, como el programa y sus bibliotecas; y `RssShmem`, la memoria compartida.

## Un caso para decidir

Caso ficticio, con `copias`. Otra noche, la dueña de la ferretería lanza dos copias a la vez, una para cada disco, en los dos sistemas. En Windows:

```text
PS> Get-Process -Name copias |
>>   Format-Table Id, @{n='WS(K)';e={[int]($_.WorkingSet64/1KB)}}, @{n='Hilos';e={$_.Threads.Count}}

  Id WS(K) Hilos
  -- ----- -----
6248  5832     3
6904  5740     3
```

En Linux, ya huérfanas, como en la segunda lectura:

```text
$ ps -o pid,ppid,nlwp,rss,cmd -C copias
    PID    PPID NLWP   RSS CMD
   1310       1    3  2216 ./copias
   1388       1    3  2204 ./copias
```

En papel, sin seguir leyendo, anotá:

- qué columna de cada listado dice cuántos hilos tiene cada copia y cuál dice la memoria física;
- si las dos copias de Windows usan en total $5832 + 5740 = 11572$ KiB de memoria física;
- si, al cerrar la copia 6904, la memoria física en uso de la computadora del mostrador baja 5740 KiB;
- si la diferencia entre los 5832 KiB de Windows y los 2216 KiB de Linux alcanza para decir que la versión de Windows desperdicia memoria.

Decidilo solo, sin ayuda: el chequeo pregunta por estos puntos.

## Para llevarte

- En los dos sistemas, un proceso reúne los recursos, como el espacio de direcciones y lo abierto, y sus hilos son lo que se ejecuta. Windows lo dice con esas palabras; Linux lo arma con un grupo de hilos que comparten un PID.
- Para reconocerlos en un listado: en Linux, el TID del hilo principal es igual al PID; en Windows, cada hilo tiene su identificador, sin relación documentada con el del proceso.
- Ningún sistema termina a los hijos cuando termina el padre. En Linux, el hijo pasa a tener como padre a `init` o a un *subreaper*; en Windows, `ParentProcessId` sigue guardando el número del que lo creó, aunque ya no exista o lo tenga otro proceso.
- El working set de Windows y el RSS de Linux dicen cuánta memoria física usa un proceso entero, con todos sus hilos, y las dos definiciones incluyen páginas que el proceso puede compartir con otros.

> **Fuente:** el working set, lo que incluye y sus tamaños mínimo y máximo se adaptaron de [Process Working Set](https://learn.microsoft.com/en-us/windows/win32/procthread/process-working-set), de Microsoft, y la columna `WS` de la sección «Notes» de [Get-Process](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-process?view=powershell-7.5), de Microsoft, los dos [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y recorte. La columna `RSS` sale de la página de manual [ps(1)](https://man7.org/linux/man-pages/man1/ps.1.html), sección «Standard format specifiers», y `VmRSS` con sus tres partes, de [proc_pid_status(5)](https://man7.org/linux/man-pages/man5/proc_pid_status.5.html); las dos solo se enlazan y se resumen con palabras propias. El caso de las dos copias y sus listados son propios.
