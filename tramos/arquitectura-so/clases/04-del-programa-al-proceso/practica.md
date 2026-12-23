# Dos copias de tu programa

**Ayuda permitida: documentación** en los tramos 1 a 3: el libro, las páginas de manual de `ps` y de `/proc`, y el README y el código del simulador. En el tramo 4, **sin ayuda**: papel, lápiz, el simulador y las reglas de la clase. Todo es gratis y sin cuenta: el libro y el simulador se bajan de los sitios de sus autores.

**Antes de comprobar** escribí qué esperás: qué muestra un comando, cómo queda una traza, cuánto tarda un caso. **Después** compará y explicá la diferencia. Cerrá cada tramo con algo que tu evidencia demuestra y algo que no. Lo del tramo 2 suma al registro del servidor del tramo: guardalo.

## 1. La definición en el libro (25 min)

1. **Antes de abrir el libro**, escribí con tus palabras qué es un proceso y qué tiene que guardar el sistema operativo de cada uno.
2. Abrí el capítulo 4 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf), «The Abstraction: The Process», en inglés. Ubicá y copiá, con el número de sección:
   - la definición informal de proceso (en la introducción y otra vez en §4.1);
   - las partes del estado de máquina (*machine state*) que nombra §4.1;
   - lo que hace el sistema operativo antes de saltar a `main()` (§4.3);
   - los tres estados y las cuatro transiciones de la figura 4.2 (§4.4);
   - qué guarda la estructura `proc` de xv6 de la figura 4.5 (§4.5), y cuáles de sus campos corresponden a lo que viste en la lectura.
3. Compará la definición del libro con la de [Proceso (informática)](https://es.wikipedia.org/w/index.php?title=Proceso_%28inform%C3%A1tica%29&oldid=163215043): «una unidad de actividad que se caracteriza por la ejecución de una secuencia de instrucciones, un estado actual, y un conjunto de recursos del sistema asociados». ¿Qué pone en primer plano cada una?

**Para retomar:** dejá juntas tu definición de antes, las citas con su sección y la comparación.

## 2. Dos copias en tu máquina virtual (55 min)

Arrancá la máquina virtual con Debian de la clase 3 y entrá con tu usuario.

1. Escribí el script de la lectura con `nano espera.sh`:

   ```sh
   #!/bin/bash
   echo "Copia con PID $$; mi padre es $PPID"
   sleep 600
   ```

2. Corré `echo $$` y anotá el PID de tu shell.
3. **Antes de ejecutar las copias**, armá una tabla con una fila por pregunta y una columna por copia, y anotá qué esperás: ¿los dos PID son iguales? ¿Y los PPID? ¿Qué letra de STAT van a tener? ¿Qué archivos van a tener abiertos? ¿Las dos van a tener `/usr/bin/bash` entre sus regiones de memoria, y en las mismas direcciones virtuales?
4. Ejecutá `bash espera.sh &` dos veces y después `ps -o pid,ppid,stat,rss,cmd`. Copiá la salida.
5. Para cada copia de `bash espera.sh`, corré y copiá:

   ```sh
   grep -E '^(Name|State|Pid|PPid|VmRSS|Threads)' /proc/<PID>/status
   ls -l /proc/<PID>/fd
   grep bash /proc/<PID>/maps
   ```

   En la salida de `maps`, las columnas son dirección, permisos, offset, dispositivo, inode (el número que identifica al archivo en el disco) y archivo, según [proc_pid_maps(5)](https://man7.org/linux/man-pages/man5/proc_pid_maps.5.html).
6. Completá tu tabla con lo observado. Para cada fila, marcá **igual**, **distinto** o **no se puede saber con esta salida**, y explicá. Decí en particular qué muestra que las dos copias ejecutan el mismo programa, y qué no podés saber sobre si comparten memoria física.
7. **Antes de hacerlo**, anotá qué le va a pasar a cada copia si terminás uno de los `sleep 600` con `kill <PID del sleep>`. Hacelo, corré `ps` otra vez y explicá lo que ves.
8. Terminá lo que quede con `kill` y comprobá con `ps` que no quedó nada corriendo.

**Para retomar:** guardá el script, las salidas y la tabla de predicciones con lo observado.

## 3. Trazas con el simulador (45 min)

1. Bajá el simulador. Si `python3` no está instalado, instalalo con `sudo apt install python3`. Podés hacer este tramo también en tu host, si tiene Python 3.

   ```sh
   wget https://raw.githubusercontent.com/remzi-arpacidusseau/ostep-homework/master/cpu-intro/process-run.py
   python3 process-run.py -h
   ```

   Con `-P`, cada proceso se escribe como una lista: `c3` son tres instrucciones de CPU, `i` es una entrada y salida (que el simulador completa con su `io_done`), y los procesos se separan con `:`. Por ejemplo, `-P c2,i,c1:c4` es el caso resuelto de la segunda lectura. Esta forma de escribir los procesos no está en el README: sale del propio `process-run.py`: del comentario de la función que carga cada proceso y del código que separa los procesos por `:`.
2. Para cada caso, escribí **primero** la traza completa en papel, el total de ticks y el uso de la CPU. **Después** corré el mismo comando con `-c -p` y compará. Si no coincide, encontrá el tick donde te separaste y qué regla aplicaste mal.
   - a. `python3 process-run.py -P c3:i,c1 -L 3` y después `python3 process-run.py -P i,c1:c3 -L 3`: los mismos trabajos, en el otro orden.
   - b. `python3 process-run.py -P i,i:c4 -L 2`.
   - c. `python3 process-run.py -P i,c2:i,c2 -L 3`: los dos procesos piden entrada y salida.
3. Con lo que viste en a, escribí una regla corta: si un proceso hace entrada y salida y otro solo usa la CPU, ¿cuál conviene que empiece, y por qué?

**Para retomar:** guardá las trazas en papel y las salidas del simulador, una al lado de la otra.

## 4. El informe de Julián (35 min)

Caso ficticio. En un servidor con una sola CPU hay que correr dos trabajos por la noche: un **backup** (copia de respaldo), que hace tres lecturas del disco, y una **compresión**, que solo calcula. En el simulador, con entradas y salidas de 3 ticks, son `i,i,i` y `c6`. Julián propone en su informe:

«Corramos primero el backup entero y después la compresión, uno detrás del otro. Si los mezclamos, el sistema pierde tiempo cambiando de uno al otro y los dos terminan más tarde.»

Decidí si firmarías el informe. **Antes de simular**, escribí tu predicción. Después usá el simulador para comparar lo que propone Julián con las otras formas de correrlos que permite el simulador, y para cada una anotá cuándo termina cada trabajo, el total y el uso de la CPU. Entregá tu dictamen con esa evidencia, la propuesta que harías y qué parte del argumento de Julián el simulador no te deja comprobar.

**Para retomar:** guardá tu predicción, las salidas y el dictamen antes de abrir la solución.

> **Fuente:** la definición citada en el tramo 1 es de [Proceso (informática)](https://es.wikipedia.org/w/index.php?title=Proceso_%28inform%C3%A1tica%29&oldid=163215043), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El libro y el simulador, de Remzi y Andrea Arpaci-Dusseau, solo se enlazan (sin licencia abierta); la sintaxis de `-P` se resume con palabras propias a partir del código de `process-run.py`. El caso de Julián es propio.
