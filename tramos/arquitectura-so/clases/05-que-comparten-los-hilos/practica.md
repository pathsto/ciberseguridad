# Dos hilos en tu programa

**Ayuda permitida: documentación** en los tramos 1 a 3: el libro, las páginas de manual de `ps`, de `/proc` y de `pthreads`, y el README y el código del simulador. En el tramo 4, **sin ayuda**: papel, lápiz, el simulador y las reglas de la clase. Todo es gratis y sin cuenta: el libro y el simulador se bajan de los sitios de sus autores, y el compilador se instala desde los repositorios de Debian.

**Antes de comprobar** escribí qué esperás: qué muestra un comando, cómo queda una traza, cuánto vale una variable al final. **Después** compará y explicá la diferencia. Cerrá cada tramo con algo que tu evidencia demuestra y algo que no. Lo del tramo 2 suma al registro del servidor del tramo: guardalo.

## 1. El capítulo en el libro (25 min)

1. **Antes de abrir el libro**, escribí con tus palabras qué comparten dos hilos de un proceso, qué tiene cada uno y por qué una suma en una variable compartida puede salir mal.
2. Abrí el capítulo 26 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf), «Concurrency: An Introduction», en inglés. Ubicá y copiá, con la sección o la figura:
   - en qué se parece un hilo a un proceso y en qué se diferencia (introducción del capítulo);
   - qué se guarda en un bloque de control del hilo y qué no hace falta cambiar al pasar de un hilo a otro del mismo proceso (introducción);
   - cómo cambia el espacio de direcciones con dos hilos (figura 26.1);
   - las dos razones para usar hilos y cuándo conviene usar procesos (§26.1);
   - qué valor esperaba el programa de la figura 26.6 y qué valores dio (§26.3);
   - la traza de la figura 26.7 y los cuatro términos del recuadro «Key Concurrency Terms» (§26.4).
3. Compará el resumen del libro con la frase de [Hilo (informática)](https://es.wikipedia.org/w/index.php?title=Hilo_%28inform%C3%A1tica%29&oldid=167330898): «Lo que es propio de cada hilo es el contador de programa, la pila de ejecución y el estado de la CPU (incluyendo el valor de los registros)». ¿Dicen lo mismo? ¿Qué agrega cada uno?

**Para retomar:** dejá juntas tu respuesta de antes, las citas con su sección y la comparación.

## 2. Dos hilos en tu máquina virtual (55 min)

Arrancá la máquina virtual con Debian de la clase 3 y entrá con tu usuario.

1. Instalá el compilador de C, si no lo tenés: `sudo apt install gcc libc6-dev`. Anotá cuántas CPU tiene la máquina virtual con `nproc`.
2. Escribí este programa con `nano hilos.c`. Es un programa propio, parecido al de la figura 26.6 del libro: dos hilos suman en la variable global `total` y cada uno lleva su cuenta en la variable local `propias`.

   ```c
   #include <pthread.h>
   #include <stdio.h>
   #include <stdlib.h>
   #include <unistd.h>

   static volatile long total = 0;   /* global: una sola, en los datos del proceso */
   static long vueltas;
   static int espera;

   void *trabajar(void *nombre) {
       long propias = 0;             /* local: en la pila de cada hilo */
       for (long i = 0; i < vueltas; i++) {
           total = total + 1;
           propias = propias + 1;
       }
       printf("%s: &total=%p &propias=%p propias=%ld\n",
              (char *) nombre, (void *) &total, (void *) &propias, propias);
       sleep(espera);
       return NULL;
   }

   int main(int argc, char *argv[]) {
       vueltas = argc > 1 ? atol(argv[1]) : 1000000;
       espera = argc > 2 ? atoi(argv[2]) : 0;
       pthread_t a, b;
       printf("PID %d\n", getpid());
       pthread_create(&a, NULL, trabajar, "A");
       pthread_create(&b, NULL, trabajar, "B");
       pthread_join(a, NULL);
       pthread_join(b, NULL);
       printf("total = %ld; esperado = %ld\n", total, 2 * vueltas);
       return 0;
   }
   ```

   El primer número que le pasás es cuántas vueltas da cada hilo; el segundo, cuántos segundos espera cada uno antes de terminar. Compilalo con `gcc -Wall -pthread -o hilos hilos.c`.
3. **Antes de ejecutarlo**, armá una tabla con una fila por pregunta y anotá qué esperás: ¿`&total` va a ser igual en A y en B? ¿Y `&propias`? ¿`propias` va a llegar a la cantidad de vueltas en cada hilo? ¿`total` va a llegar a lo esperado? ¿Cuántas filas va a mostrar `ps -L` para `hilos`, con qué PID y qué NLWP? ¿Las carpetas de `/proc/<PID>/task` van a tener el mismo `maps`?
4. Corré `./hilos 1000000` cinco veces y copiá las salidas. Si `total` dio siempre lo esperado, corré cinco veces más `./hilos 100000000`, que tarda unos segundos, y copiá esas salidas también.
5. Ahora corré `./hilos 1000 600 &` y, mientras espera, copiá la salida de:

   ```sh
   ps -L -o pid,ppid,lwp,nlwp,stat,rss,cmd
   grep -E '^(Name|Tgid|Pid|PPid|Threads|VmRSS)' /proc/<PID>/status
   ls /proc/<PID>/task
   ls -l /proc/<PID>/task/*/fd
   ```

   Para comparar el `maps` de dos hilos, usá `diff` con los dos TID que no son el PID: `diff /proc/<PID>/task/<TID1>/maps /proc/<PID>/task/<TID2>/maps`. Si no imprime nada, los dos archivos son iguales.
6. Completá tu tabla con lo observado. Para cada fila, marcá **igual a lo que esperaba**, **distinto** o **no se puede saber con esta salida**, y explicá. Compará con las dos copias de `espera.sh` de la clase 4: qué era distinto entre los dos procesos que acá es igual entre los dos hilos.
7. **Antes de hacerlo**, anotá qué les va a pasar a los tres hilos si terminás el proceso con `kill <PID>`. Hacelo, corré `ps -L` otra vez y explicá lo que ves.

**Para retomar:** guardá el programa, las salidas y la tabla de predicciones con lo observado.

## 3. Trazas con el simulador (45 min)

1. Bajá el simulador y los programas del capítulo. Podés hacer este tramo también en tu host (tu computadora), si tiene Python 3.

   ```sh
   wget https://raw.githubusercontent.com/remzi-arpacidusseau/ostep-homework/master/threads-intro/x86.py
   wget https://raw.githubusercontent.com/remzi-arpacidusseau/ostep-homework/master/threads-intro/looping-race-nolock.s
   wget https://raw.githubusercontent.com/remzi-arpacidusseau/ostep-homework/master/threads-intro/simple-race.s
   ```

2. Para cada caso, escribí **primero** la traza en papel y el valor final de las direcciones que se piden. **Después** corré el mismo comando con `-c` al final y compará. Si no coincide, encontrá el paso donde te separaste y qué regla aplicaste mal.
   - a. `python3 x86.py -p looping-race-nolock.s -t 2 -a bx=2 -M 2000 -R ax -i 3` y después lo mismo con `-i 4`: dos vueltas por hilo, con dos intervalos.
   - b. `simple-race.s` suma 1 en la dirección `2000 + %bx`. Corré `python3 x86.py -p simple-race.s -t 2 -a bx=0,bx=0 -M 2000,2001 -i 1` y después lo mismo con `-a bx=0,bx=1`. ¿Qué cambia cuando cada hilo tiene otro valor en su `%bx`? ¿A qué variable de `hilos.c` se parece cada caso?
   - c. Con cambios al azar: `python3 x86.py -p looping-race-nolock.s -t 2 -a bx=3 -M 2000 -R ax -i 4 -r -s 1`, y lo mismo con `-s 2`. Sin `-c` el simulador muestra en qué orden corren las instrucciones y dónde caen los cambios; con eso, predecí el valor final de la 2000.
3. Con lo que viste, escribí una regla corta: ¿en qué momentos puede caer un cambio de hilo sin que se pierda una suma, y en cuáles no? ¿Alcanza con que el cambio caiga adentro de la sección crítica para que se pierda una?

**Para retomar:** guardá las trazas en papel y las salidas del simulador, una al lado de la otra.

## 4. El turnero de Lucía (35 min)

Caso ficticio. Lucía mantiene el turnero de un consultorio de barrio. Hay dos mostradores y el programa tiene un hilo para cada uno. Cuando llega alguien, el hilo de su mostrador hace `turno = turno + 1` sobre una variable global y le imprime ese número. En el simulador, con la variable en la 2000, es `looping-race-nolock.s`: cada vuelta es un turno dado. Lucía escribe en su informe:

«Lo probé cincuenta veces con los dos mostradores y nunca se repitió un número. Además, cada hilo tiene sus propios registros, así que uno no le puede pisar el trabajo al otro. Si algún día se repite un turno, lo paso a dos procesos, uno por mostrador, y queda resuelto.»

Decidí si firmarías el informe. **Antes de simular**, escribí tu predicción. Después juntá evidencia con el simulador y con lo que viste en tu máquina virtual, y entregá tu dictamen sobre cada una de las tres afirmaciones, la propuesta que harías y qué parte del caso el simulador no te deja comprobar.

**Para retomar:** guardá tu predicción, las salidas y el dictamen antes de abrir la solución.

> **Fuente:** la frase citada en el tramo 1 es de [Hilo (informática)](https://es.wikipedia.org/w/index.php?title=Hilo_%28inform%C3%A1tica%29&oldid=167330898), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El libro, el simulador y sus programas, de Remzi y Andrea Arpaci-Dusseau, solo se enlazan (sin licencia abierta). Las opciones de `x86.py` salen de su [README](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-intro). `pthread_create` y `pthread_join` se explican en [pthread_create(3)](https://man7.org/linux/man-pages/man3/pthread_create.3.html), que solo se enlaza. El programa `hilos.c` y el caso de Lucía son propios.
