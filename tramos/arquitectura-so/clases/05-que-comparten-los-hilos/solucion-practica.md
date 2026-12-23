# Solución de referencia: dos hilos en tu programa

Compará con lo tuyo tramo por tramo. Lo que importa es que cada conclusión salga de una evidencia y que digas qué no demuestra.

## 1. El capítulo en el libro

- **Hilo y proceso (introducción):** un hilo se parece mucho a un proceso aparte, con una diferencia: los hilos de un proceso comparten el espacio de direcciones y pueden llegar a los mismos datos. Cada hilo tiene su contador de programa y sus registros.
- **Bloque de control del hilo (introducción):** guarda los registros del hilo, como el bloque de control de un proceso. Al cambiar entre dos hilos del mismo proceso, el espacio de direcciones sigue siendo el mismo: no hay que cambiar de tabla de páginas.
- **Figura 26.1:** un proceso de un solo hilo tiene una pila; uno de dos hilos tiene dos pilas, repartidas en el espacio de direcciones. Lo que va en la pila de un hilo es su almacenamiento local (*thread-local storage*).
- **§26.1:** paralelismo, para repartir el trabajo entre varias CPU, y no quedar trabado por una entrada y salida lenta, superponiéndola con otras tareas del mismo programa. Para tareas separadas que comparten pocos datos, los procesos son la opción más firme.
- **§26.3:** dos hilos suman 1 diez millones de veces cada uno; el valor esperado es 20 000 000. A veces da eso, y otras veces 19 345 221 o 19 221 041: cada corrida, otro.
- **§26.4, figura 26.7:** `counter` vale 50; el hilo 1 carga y suma (su `eax` vale 51), un cambio de contexto guarda sus registros, el hilo 2 hace las tres instrucciones y guarda 51, y el hilo 1 retoma y guarda 51. Los cuatro términos: sección crítica, race condition, indeterminado y exclusión mutua.
- **Comparación:** Wikipedia y el libro coinciden en lo propio de cada hilo: contador de programa, registros y pila. El libro pone el acento en que comparten el espacio de direcciones y en el costo de eso, las race conditions; Wikipedia agrega que comparten los archivos abiertos y que el proceso existe mientras quede un hilo.

## 2. Dos hilos en tu máquina virtual

Tus números van a ser otros. Lo que se espera:

| Pregunta | Resultado | Por qué |
| --- | --- | --- |
| `&total` en A y en B | Igual | Es una variable global: una sola dirección, en los datos del proceso |
| `&propias` en A y en B | Distinta | Cada hilo tiene su pila, y `propias` es local |
| `propias` al final | La cantidad de vueltas, en los dos | Nadie más escribe en la pila de cada hilo |
| `total` al final | Con varias CPU, casi siempre menos de lo esperado, y otro número en cada corrida. Con una sola CPU, puede dar lo esperado con un millón de vueltas y menos con cien millones | Es la race condition de la segunda lectura. Con una CPU solo se pierde una suma si el cambio de hilo cae adentro de la sección crítica, y un ciclo corto puede terminar sin ningún cambio en el medio |
| Filas de `ps -L` | Tres, con el mismo PID, NLWP 3 y STAT `Sl` | El hilo principal más A y B. La `l` marca varios hilos; la `S`, que esperan (`sleep`) |
| `Threads` y `Tgid` | 3, y el PID | Un proceso, tres hilos |
| `fd` de cada hilo | 0, 1 y 2, hacia la misma terminal, en las tres carpetas | Los archivos abiertos son del proceso |
| `maps` de dos hilos | `diff` no imprime nada: iguales | Un solo espacio de direcciones, con las pilas de los dos adentro |
| `RSS` | El mismo número en las tres filas | Es la memoria del proceso, repetida en cada hilo |

En nuestra prueba, en una computadora con Linux de 16 CPU, `./hilos 1000000` dio 1 068 036, 1 065 981 y 1 128 278, con 2 000 000 esperado. Limitado a una sola CPU con `taskset -c 0`, dio 2 000 000 tres veces con un millón de vueltas, y 157 298 522, 167 991 510 y 162 598 093 con cien millones (esperado: 200 000 000). Las direcciones de `propias` en A y B quedaron separadas por unos 8 MiB; `&total` fue la misma.

- **Contra la clase 4:** las dos copias de `espera.sh` tenían PID distintos, su propia memoria de datos y, en nuestra prueba, direcciones virtuales distintas para `/usr/bin/bash`. Acá los hilos tienen el mismo PID, el mismo `maps` y la misma `&total`.
- **El `kill`:** desaparecen las tres filas. La señal va al proceso, y la acción por defecto de la que manda `kill`, terminar, termina el proceso entero, con todos sus hilos.
- **Lo que no se puede saber con esta salida:** en qué frames físicos está cada página, ni en qué orden se intercalaron los hilos en cada corrida. Que se perdieron sumas sí se sabe; cuáles y cuándo, no.

## 3. Trazas con el simulador

**a.** Con `-a bx=2 -i 3`, la 2000 termina en **4**, el valor correcto: cada cambio cae justo después de un `mov %ax, 2000` o fuera de la sección crítica. Con `-i 4` termina en **3**. Los primeros cambios caen después del `sub` de cada hilo, sin daño. Pero en la segunda vuelta, el hilo 0 hace `test`, `jgt`, `mov 2000, %ax` (carga 2) y `add` (su `%ax` vale 3) y llega el cambio; el hilo 1 hace lo mismo y también llega a 3; después cada uno guarda 3. Se perdió una suma.

**b.** Con `-a bx=0,bx=0`, los dos hilos suman en la 2000: los dos cargan 0, los dos suman y los dos guardan 1. Final: 2000 = 1, 2001 = 0. Con `-a bx=0,bx=1`, cada hilo suma en su dirección: 2000 = 1 y 2001 = 1, sin nada perdido, aunque la intercalación sea la misma. El primer caso es `total`, una variable que usan los dos; el segundo es `propias`, una para cada hilo.

**c.** Con `-s 1`, la 2000 termina en **3**, la mitad de lo esperado (6). Ya en la primera vuelta, el hilo 0 carga el 0 y llega un cambio antes de su `add`: el hilo 1 hace su vuelta entera y guarda 1, y el hilo 0 retoma con su `%ax` en 0, suma y guarda 1. Se pierden sumas de la misma forma dos veces más: los dos hilos cargan el mismo valor antes de que alguno guarde. Con `-s 2`, termina en **6**, el valor correcto, aunque los cambios caen adentro de la sección crítica: una vez cuando el hilo 1 había cargado 3 y sumado 4, y otra cuando había cargado 5. En los dos casos, mientras esperaba, el otro hilo solo hizo `sub`, `test`, `jgt` o `halt`, que no tocan la 2000.

**Regla:** un cambio puede caer en cualquier lado. Se pierde una suma cuando un hilo cargó la variable y, antes de que la guarde, el otro hilo también la carga y la guarda. Un cambio adentro de la sección crítica no alcanza: hace falta que el otro hilo entre en la suya mientras tanto. Por eso el resultado depende del momento y cambia de una corrida a otra.

## 4. El turnero de Lucía

No lo firmaría. Las tres afirmaciones:

- **«Lo probé cincuenta veces y nunca se repitió»:** no demuestra que no se repita. La suma de los turnos es una sección crítica sin exclusión mutua: es la misma race condition que la del tramo 3. En el simulador, con cinco turnos por mostrador y cambios al azar, la 2000 termina en 10 solo con algunas semillas: con `-a bx=5 -i 20 -r`, 7 de las semillas 0 a 49; con las otras queda entre 5 y 9 (un turno perdido es un número que se da dos veces). En la máquina virtual, `hilos` con una CPU dio el valor esperado con un millón de vueltas y no con cien millones: que una prueba pase no muestra que el error no esté, sino que no cayó un cambio en el lugar justo.
- **«Cada hilo tiene sus propios registros»:** es cierto, y es justo el problema. Cada hilo carga el turno en su registro, suma y guarda; si el otro hilo carga el mismo valor antes del guardado, los dos guardan el mismo número. Los registros propios no protegen la variable compartida: la copian.
- **«Lo paso a dos procesos»:** lo empeora. Cada proceso tendría su propia variable `turno`, como el `contador` de la clase 4: los dos mostradores darían 1, 2, 3… y el número se repetiría siempre, no a veces.

**Lo que propondría:** dejar los hilos, que tienen que compartir el número, y hacer que la suma del turno sea atómica: que un solo hilo a la vez pueda estar en esas tres instrucciones, con exclusión mutua. **Lo que el simulador no permite comprobar:** cuántas veces por día se repetiría un turno en el consultorio, porque depende de cuántas personas llegan juntas, de cuántas CPU tiene el servidor y de cuándo cambia de hilo el sistema real. El simulador muestra que el error puede pasar; no dice cuánto.

> **Fuente:** las secciones citadas son del capítulo 26 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf), de Remzi y Andrea Arpaci-Dusseau; las trazas salen de correr [x86.py](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/threads-intro), de los mismos autores, con `-c`; los dos solo se enlazan. Que la acción de la señal es la misma para todos los hilos sale de la sección «Signal dispositions» de [signal(7)](https://man7.org/linux/man-pages/man7/signal.7.html), que solo se enlaza. Lo esperado en el tramo 2 se comprobó con el mismo programa en una computadora con Linux, compilado con otro compilador de C (`zig cc`), no en la máquina virtual de la clase 3. El caso de Lucía es propio.
