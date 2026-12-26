# Un programa, dos procesos

En el video, la computadora del Apolo tenía más trabajos que los que podía atender a la vez, y su software elegía cuáles seguían. Tu computadora hace algo parecido todo el tiempo: tiene unas pocas CPU y decenas de programas abiertos. Para repartirlas, el sistema operativo necesita saber qué es cada cosa que está corriendo.

## Programa y proceso

Un **programa** es un archivo: instrucciones y algunos datos guardados en el disco, que no hacen nada mientras están ahí. Un **proceso** (*process*) es un programa en ejecución. La analogía que propone Andrew Tanenbaum: la receta de una torta es el programa, quien cocina es la CPU, los ingredientes son las entradas, y el proceso es la actividad de leer la receta, buscar los ingredientes y hornear.

Por eso el mismo programa puede dar varios procesos: si abrís dos veces la misma calculadora, hay un solo archivo en el disco y dos procesos.

## Qué tiene un proceso

Para describir un proceso en un momento dado hay que hacer el inventario de lo que lee o cambia mientras corre:

- **Su memoria**, el **espacio de direcciones** (*address space*): las instrucciones del programa, sus datos fijos, el **heap** (montón), donde pide memoria mientras corre, y la **pila** (*stack*), con las variables locales y las direcciones de retorno de las funciones.
- **Sus registros**: entre ellos el contador de programa, que dice qué instrucción sigue, y el puntero de pila (*stack pointer*).
- **Sus archivos abiertos**: en los sistemas tipo Unix, todo proceso arranca con tres, la entrada estándar, la salida estándar y la salida de errores, que le permiten leer del teclado y escribir en la pantalla.

Además, el sistema operativo le da un número que lo identifica mientras existe, el **identificador de proceso** (*process ID*, **PID**). El kernel (el núcleo del sistema operativo) usa un contador que sube con cada proceso nuevo; cuando llega a un límite, vuelve a empezar y busca números que ningún proceso esté usando.

## Del disco a la CPU

Para convertir un programa en un proceso, el sistema operativo:

1. Lleva las instrucciones y los datos fijos del disco a la memoria. Los sistemas actuales no cargan todo de entrada: traen cada página cuando se usa. Si todavía no está, hay un **page fault** (fallo de página) y el sistema operativo la busca en el disco.
2. Reserva la pila, y le pone los argumentos con los que se llamó al programa.
3. Reserva un primer heap, chico.
4. Abre los tres archivos estándar.
5. Salta a la primera instrucción del programa. Desde ahí, el proceso corre.

## Un caso resuelto

Caso ficticio, con el modelo decimal de la clase 3: páginas de 10, la primera cifra de una dirección virtual es la página, la memoria física tiene 30 frames, del 00 al 29, y la física es frame × 10 + offset. Sin máquina virtual: una sola tabla por proceso.

En el disco hay un programa, `contador`, que ocupa tres páginas: la 0 con las instrucciones, la 1 con los datos y la 2 con la pila. Lo ejecutás dos veces. El sistema operativo crea dos procesos, con PID 2301 y 2302, y arma una tabla para cada uno:

| Página de `contador` | Qué guarda | Proceso 2301 | Proceso 2302 |
| --- | --- | --- | --- |
| 0 | instrucciones | frame 12, leer y ejecutar | frame 12, leer y ejecutar |
| 1 | datos | frame 05, leer y escribir | frame 08, leer y escribir |
| 2 | pila | frame 17, leer y escribir | frame 21, leer y escribir |

Los dos procesos guardan su cuenta en la dirección virtual 15. Seguimos esa dirección en cada uno:

1. La 15 está en la página 1, con offset 5.
2. En el proceso 2301, la página 1 está en el frame 05: la física es $5 \times 10 + 5 = 55$, la 055.
3. En el proceso 2302, la página 1 está en el frame 08: la física es $8 \times 10 + 5 = 85$, la 085.

La misma dirección virtual, dos lugares de la memoria. Cuando el 2301 suma 1 a su cuenta, escribe en la 055; el 2302 lee la 085, que no cambió.

Ahora las instrucciones. Los dos buscan su primera instrucción en la dirección virtual 03: página 0, offset 3. Las dos tablas ponen la página 0 en el frame 12, así que los dos leen la física 123. Es la misma idea del repaso: dos tablas pueden llevar al mismo frame. Acá conviene, porque las instrucciones del programa no cambian mientras corre, y guardarlas una sola vez ahorra memoria. Por eso la página 0 tiene permiso de leer y ejecutar, pero no de escribir.

| | ¿Lo mismo en los dos? | Por qué |
| --- | --- | --- |
| El archivo `contador` en el disco | Sí | Hay un solo programa |
| El PID | No | Cada proceso tiene el suyo |
| El frame de las instrucciones | Sí, el 12 | Las instrucciones no cambian: se comparten, sin permiso de escribir |
| Los frames de los datos y de la pila | No | Cada proceso escribe los suyos |
| Los registros | No | Cada proceso tiene su contador de programa, aunque a veces valga lo mismo |
| Los archivos abiertos | No | Cada uno tiene los suyos, aunque los dos tengan abierta la pantalla |

> **Fuente:** la definición de proceso, la analogía de la torta, de Andrew Tanenbaum, y que dos ejecuciones del mismo programa usan la misma región de memoria para el código se adaptaron de [Proceso (informática)](https://es.wikipedia.org/w/index.php?title=Proceso_%28inform%C3%A1tica%29&oldid=163215043); el PID y cómo lo asigna el kernel, de [Identificador de proceso](https://es.wikipedia.org/w/index.php?title=Identificador_de_proceso&oldid=176519129); los dos, de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El inventario de un proceso (memoria, registros y archivos abiertos) y los pasos para crearlo salen del capítulo 4 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf), de Remzi y Andrea Arpaci-Dusseau, §4.1 y §4.3, que solo se enlaza (sin licencia abierta) y se resume con palabras propias. Cambios: recorte y reordenamiento de los artículos de Wikipedia; el programa `contador`, sus tablas y las traducciones son propios.
