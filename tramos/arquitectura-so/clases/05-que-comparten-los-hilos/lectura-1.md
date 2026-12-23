# Un proceso, dos hilos

## Un programa que no da siempre lo mismo

En un video de Computerphile, Steve Bagley, de la Universidad de Nottingham, muestra un programa que suma los números del 1 al 1 000 000 repartidos en dos partes que corren a la vez: una suma la primera mitad y la otra la segunda, las dos en la misma variable. Lo corre cuatro veces y da cuatro números distintos. Después lo escribe con una sola parte que hace toda la suma, y da el mismo número cada vez.

Un programa que suma siempre los mismos números tendría que dar siempre lo mismo. Antes de seguir, anotá qué creés que pasa con la variable: lo vas a confirmar o corregir en la segunda lectura. Primero hace falta saber qué son esas dos partes y qué comparten.

En la clase 4, un proceso tenía un solo punto de ejecución: un contador de programa que dice qué instrucción sigue. El programa de la suma hace dos partes del trabajo a la vez, dentro del mismo programa. Para eso hace falta algo más que un proceso.

## Qué es un hilo

Un **hilo** (*thread*) es una línea de ejecución dentro de un proceso. Un proceso con varios hilos tiene varios contadores de programa: cada hilo busca y ejecuta sus propias instrucciones. El libro *Operating Systems: Three Easy Pieces* lo resume así: cada hilo se parece mucho a un proceso aparte, con una diferencia, que **comparten el mismo espacio de direcciones** y por eso pueden llegar a los mismos datos.

Qué es de cada hilo y qué es del proceso:

- **De cada hilo:** su contador de programa, sus registros y su **pila** (*stack*), con sus variables locales y las direcciones de retorno de sus funciones. También un identificador propio.
- **Del proceso, compartido por todos sus hilos:** el espacio de direcciones, es decir las instrucciones, los datos globales y el heap (montón, la memoria que el programa pide mientras corre); los archivos abiertos; el identificador de proceso (PID) y el de su padre.

Cuando el sistema operativo pasa de un hilo a otro hace un cambio de contexto, como entre procesos: guarda los registros del que sale y carga los del que entra. Los guarda en un **bloque de control del hilo** (*thread control block*, TCB), uno por hilo, así como los de un proceso iban a su bloque de control. Pero hay una diferencia: si los dos hilos son del mismo proceso, el espacio de direcciones es el mismo, y **no hace falta cambiar de tabla de páginas**.

```mermaid
flowchart TB
  accTitle: Lo que comparte un proceso con sus hilos y lo que tiene cada hilo
  accDescr: El proceso tiene un solo espacio de direcciones, con instrucciones, datos globales y heap, y sus archivos abiertos. Lo usan los dos hilos. El hilo 1 tiene su contador de programa, sus registros y su pila; el hilo 2 tiene los suyos.
  P[Proceso: instrucciones, datos globales, heap y archivos abiertos]
  H1[Hilo 1: contador de programa, registros y pila 1] --> P
  H2[Hilo 2: contador de programa, registros y pila 2] --> P
```

## Para qué sirven

El libro da dos razones para usar hilos. La primera es el **paralelismo**: con varias CPU, cada hilo puede hacer una parte del trabajo al mismo tiempo. La segunda es **no quedar trabado por una entrada y salida lenta**: mientras un hilo espera al disco o a la red, otro hilo del mismo programa puede usar la CPU. Es lo que en la clase 4 hacían dos procesos, pero dentro de un programa.

Las dos cosas se podrían hacer con varios procesos. Los hilos convienen cuando las partes tienen que compartir muchos datos; para tareas separadas, que comparten poco, el libro dice que los procesos son la opción más firme.

## Un caso resuelto

Caso ficticio, con el modelo decimal de las clases 2 y 4: páginas de 10, la primera cifra de una dirección virtual es la página, la memoria física tiene 30 frames, del 00 al 29, y la física es frame × 10 + offset.

El programa `sumador` corre como un solo proceso, el 3120, con dos hilos. Como los hilos comparten el espacio de direcciones, hay **una sola tabla de páginas**, la del proceso. Cada hilo necesita su pila, así que la tabla tiene una página de pila para cada uno:

| Página | Qué guarda | Frame | Permisos |
| --- | --- | --- | --- |
| 0 | instrucciones | 12 | leer y ejecutar |
| 1 | datos globales | 05 | leer y escribir |
| 2 | pila del hilo 1 | 17 | leer y escribir |
| 3 | pila del hilo 2 | 23 | leer y escribir |

Los dos hilos ejecutan la misma función, que suma en la variable global `total`, guardada en la dirección virtual 15, y lleva su propia cuenta en una variable local, `propias`, a 4 posiciones del comienzo de su pila. Seguimos las dos variables:

1. `total`: la 15 está en la página 1, offset 5. Los dos hilos traducen con la misma tabla, y la página 1 está en el frame 05: la física es $5 \times 10 + 5 = 55$, la 055, para los dos.
2. `propias` del hilo 1: su pila es la página 2, así que la variable está en la virtual 24. La página 2 está en el frame 17: $17 \times 10 + 4 = 174$.
3. `propias` del hilo 2: su pila es la página 3, así que la variable está en la virtual 34. La página 3 está en el frame 23: $23 \times 10 + 4 = 234$.

Cuando el hilo 1 suma 1 a `total`, escribe en la 055, y el hilo 2 lee la 055: ve el cambio. Cuando el hilo 1 suma 1 a su `propias`, escribe en la 174; el hilo 2 usa la 234, que no cambió. La misma línea del programa, `propias = propias + 1`, llega a lugares distintos porque cada hilo tiene su propio puntero de pila.

Compará con la clase 4, donde el programa `contador` corría como dos procesos, el 2301 y el 2302, cada uno con su tabla:

| | Dos procesos (`contador`, clase 4) | Dos hilos de un proceso (`sumador`) |
| --- | --- | --- |
| Tablas de páginas | Una por proceso | Una sola, la del proceso |
| La variable global en la 15 | 055 en uno, 085 en el otro: cada uno tiene la suya | 055 en los dos: es la misma |
| Las instrucciones | El mismo frame, sin permiso de escribir | El mismo frame, sin permiso de escribir |
| La pila | Una por proceso, en su tabla | Una por hilo, en páginas distintas de la misma tabla |
| Identificador | Un PID para cada uno | El mismo PID; cada hilo tiene su identificador |

> **Fuente:** el programa que suma con dos hilos sale del tramo de 04:10 a 06:55 de [Multithreading Code](https://www.youtube.com/watch?v=7ENFeb-J75k), de Steve Bagley en Computerphile, que solo se enlaza (sin licencia abierta) y se cuenta con palabras propias. La definición de hilo, lo que tiene cada hilo, el bloque de control del hilo, que no hace falta cambiar de tabla de páginas, la pila de cada hilo y las dos razones para usar hilos salen de la introducción y de §26.1 del capítulo 26 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/threads-intro.pdf), de Remzi y Andrea Arpaci-Dusseau, que solo se enlaza (sin licencia abierta) y se resume con palabras propias. Que los hilos comparten el espacio de memoria y los archivos abiertos, y que el contador de programa, la pila y los registros son de cada uno, se adaptó de [Hilo (informática)](https://es.wikipedia.org/w/index.php?title=Hilo_%28inform%C3%A1tica%29&oldid=167330898), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que comparten el PID, el del padre y los descriptores de archivos abiertos sale de la página de manual [pthreads(7)](https://man7.org/linux/man-pages/man7/pthreads.7.html), sección «Description», que solo se enlaza. Cambios: recorte y reordenamiento del artículo de Wikipedia. El programa `sumador`, su tabla, el diagrama y las traducciones son propios.
