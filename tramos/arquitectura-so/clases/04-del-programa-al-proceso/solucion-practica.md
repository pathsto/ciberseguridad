# Solución de referencia: dos copias de tu programa

Compará con lo tuyo tramo por tramo. Lo que importa es que cada conclusión salga de una evidencia y que digas qué no demuestra.

## 1. La definición en el libro

- **Definición informal:** «a running program», un programa en ejecución, en la introducción del capítulo y otra vez en §4.1. El libro agrega que el programa en el disco es algo sin vida, que espera, y que es el sistema operativo el que lo pone a correr.
- **Estado de máquina (§4.1):** la memoria que el proceso puede direccionar, su espacio de direcciones; los registros, con el contador de programa y el puntero de pila y el de marco de pila (*frame pointer*); y la información de entrada y salida, como los archivos abiertos.
- **Antes de `main()` (§4.3):** cargar el código y los datos estáticos (en los sistemas actuales, de a poco, a medida que se usan), reservar la pila y ponerle `argc` y `argv`, reservar un heap, preparar la entrada y salida (en Unix, tres descriptores abiertos) y saltar a `main()`.
- **Estados (§4.4, figura 4.2):** *running*, *ready* y *blocked*. De listo a en ejecución, *scheduled*; de en ejecución a listo, *descheduled*; de en ejecución a bloqueado, cuando inicia una entrada y salida; de bloqueado a listo, cuando termina.
- **`proc` de xv6 (§4.5, figura 4.5):** la memoria y su tamaño, la pila del kernel, el estado, el PID, el padre, los archivos abiertos, el directorio actual y el contexto, con los registros que se guardan para parar y retomar el proceso. El contexto es lo que la lectura llamó guardar los registros en el bloque de control; el estado y el PID, lo que `ps` muestra en STAT y PID.
- **Comparación:** el libro define por lo que hace, un programa que corre; la definición de Wikipedia pone en primer plano lo que el sistema tiene que administrar: un estado y recursos asociados. Las dos dicen lo mismo desde lados distintos.

## 2. Dos copias en tu máquina virtual

Tus números van a ser otros. Lo que se espera:

| Pregunta | Copia 1 y copia 2 | Por qué |
| --- | --- | --- |
| PID | Distintos | Cada proceso tiene el suyo, y el kernel da uno nuevo a cada proceso que crea |
| PPID | Iguales: el PID de tu shell, el que mostró `echo $$` | Las dos las creó tu shell cuando escribiste el comando |
| STAT | `S` en las dos copias y en los dos `sleep`; `R+` en `ps`; `Ss` en tu shell | Cada copia espera a que termine su `sleep`, y cada `sleep` espera a que pase el tiempo: los dos están a la espera de un evento. `ps` es el que corre cuando saca la foto |
| Archivos abiertos | 0, 1 y 2 en las dos, hacia la misma terminal (por ejemplo `/dev/tty1`, o `/dev/pts/0` si entraste por SSH) | Los tres archivos estándar. En nuestra prueba apareció también el 255, que apunta al propio `espera.sh`. Es una observación propia, no algo que diga el manual: bash(1) no dice qué número usa para leer un script, pero advierte que las redirecciones con descriptores mayores que 9 pueden chocar con los que la shell usa por dentro. Todo indica que `bash` lo tiene abierto para leer el script |
| `VmRSS` y `Threads` | Parecidos, y 1 hilo en cada una | Mismo programa, mismo trabajo |
| `/usr/bin/bash` en `maps` | Aparece en las dos, con el mismo inode; las direcciones virtuales pueden coincidir o no (en nuestra prueba no coincidieron) | El inode dice que es el mismo archivo; las direcciones virtuales son de cada proceso |

- **Qué muestra que es el mismo programa:** las regiones de `/usr/bin/bash` tienen el mismo dispositivo y el mismo inode en las dos copias, y `CMD` dice lo mismo.
- **Qué no se puede saber:** si la región de instrucciones de `bash` está en los mismos frames físicos. `maps` muestra direcciones virtuales y el archivo, no frames. Que el sistema pueda compartirlos sale de la primera lectura, no de esta salida.
- **El `kill` de un `sleep`:** el «Terminated» que aparece en la terminal lo imprime la copia del script, que es la que esperaba a ese `sleep` y avisa que una señal lo terminó (en nuestra prueba, «Terminated sleep 600»). Esa copia sigue con la línea siguiente; como no hay más, termina con el estado de su último comando, 143, que es 128 más 15, el número de la señal que manda `kill` si no le pedís otra (SIGTERM). Tu shell interactiva puede avisar después, por su lado, que ese trabajo terminó, con una línea como «[1]- Exit 143 bash espera.sh». La otra copia y su `sleep` siguen igual, con el mismo PID: lo que le pasa a un proceso no le pasa a otro del mismo programa.

Lo que esta evidencia no demuestra: cuánta memoria física ocupan las dos copias juntas, ni en qué orden las ejecutó la CPU.

## 3. Trazas con el simulador

**a.** `-P c3:i,c1 -L 3`: 9 ticks, CPU ocupada 6, el 66,67 %.

| Tick | Proceso 0 | Proceso 1 |
| --- | --- | --- |
| 1 a 3 | RUN:cpu | READY |
| 4 | DONE | RUN:io |
| 5 a 7 | DONE | BLOCKED |
| 8 | DONE | RUN:io_done |
| 9 | DONE | RUN:cpu |

En los ticks 5 a 7 la CPU queda sin uso: el 0 ya terminó y no hay otro proceso listo.

`-P i,c1:c3 -L 3`: 6 ticks, CPU ocupada 6, el 100 %.

| Tick | Proceso 0 | Proceso 1 |
| --- | --- | --- |
| 1 | RUN:io | READY |
| 2 a 4 | BLOCKED | RUN:cpu |
| 5 | RUN:io_done | DONE |
| 6 | RUN:cpu | DONE |

Los mismos trabajos tardan 6 ticks en vez de 9: la entrada y salida del 0 se superpone con la CPU del 1.

**b.** `-P i,i:c4 -L 2`: 10 ticks, CPU ocupada 8, el 80 %. El 0 inicia su primera entrada y salida en el tick 1; el 1 corre en los ticks 2 a 5, aunque el 0 ya esté listo desde el 4, porque no se lo saca. El 0 hace `io_done` en el 6 y su segunda entrada y salida en el 7; en los ticks 8 y 9 está bloqueado y no hay nadie más: la CPU queda sin uso. `io_done` en el 10.

**c.** `-P i,c2:i,c2 -L 3`: 10 ticks, CPU ocupada 8, el 80 %. El 0 inicia en el tick 1 y el 1 en el tick 2; en los ticks 3 y 4 los dos están bloqueados y la CPU queda sin uso. El 0 hace `io_done` en el 5 y sus dos `cpu` en el 6 y el 7; el 1, que está listo desde el 6, hace `io_done` en el 8 y sus `cpu` en el 9 y el 10. El simulador deja que las dos entradas y salidas avancen a la vez: la columna de entradas y salidas marca 2 en los ticks 3 y 4.

**Regla:** que empiece el que hace entrada y salida. Mientras espera, el otro usa la CPU; al revés, la espera llega cuando ya no queda nadie para aprovecharla.

## 4. El informe de Julián

No lo firmaría. Los números del simulador:

| Cómo se corren | Comando | Termina el backup | Termina la compresión | Total | Uso de la CPU |
| --- | --- | --- | --- | --- | --- |
| Uno detrás del otro, backup primero (Julián) | `-P i,i,i:c6 -L 3 -S SWITCH_ON_END` | tick 15 | tick 21 | 21 | 57,14 % |
| Compresión primero, con cualquier regla | `-P c6:i,i,i -L 3` | tick 21 | tick 6 | 21 | 57,14 % |
| Mezclados, reglas por defecto | `-P i,i,i:c6 -L 3` | tick 18 | tick 7 | 18 | 66,67 % |
| Mezclados, el backup vuelve enseguida | `-P i,i,i:c6 -L 3 -I IO_RUN_IMMEDIATE` | tick 15 | tick 9 | 15 | 80 % |

- La propuesta de Julián es la más lenta: mientras el backup espera el disco, la CPU queda sin uso.
- Mezclarlos con las reglas por defecto ya baja el total, pero el backup termina más tarde que solo: después de su primera lectura, la compresión ocupa la CPU seis ticks seguidos y las otras dos lecturas no se superponen con nada.
- Lo que decide no es mezclar o no, sino qué pasa cuando termina una lectura. Con `-I IO_RUN_IMMEDIATE`, el backup recupera la CPU apenas termina cada lectura y pide la siguiente enseguida: ninguno de los dos termina más tarde que con la propuesta de Julián, y el total baja de 21 a 15.

**Lo que propondría:** correrlos juntos y darle la CPU al backup apenas termina cada lectura. **Lo que el simulador no permite comprobar:** el costo del cambio de contexto, que es el argumento de Julián: el simulador no lo cuenta. Para saber si pesa, habría que medir los dos trabajos en el servidor real, juntos y por separado.

> **Fuente:** las secciones citadas son del capítulo 4 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf), de Remzi y Andrea Arpaci-Dusseau; las trazas y los números salen de correr [process-run.py](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/cpu-intro), de los mismos autores, con `-c -p`; los dos solo se enlazan. Las columnas de `maps` salen de [proc_pid_maps(5)](https://man7.org/linux/man-pages/man5/proc_pid_maps.5.html), la advertencia sobre los descriptores mayores que 9, de la sección «Redirection» de [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html), y el estado 128 más el número de la señal, de su sección «Exit Status»; las dos páginas solo se enlazan. Lo esperado en el tramo 2 se comprobó con el mismo script en una computadora con Linux, no en la máquina virtual de la clase 3. El caso de Julián es propio.
