# En ejecución, listo o bloqueado

Una CPU ejecuta las instrucciones de un proceso por vez. Para que decenas de procesos avancen, el sistema operativo ejecuta uno un rato, lo para, ejecuta otro, y así: es el **tiempo compartido** (*time sharing*) de la CPU. Cada proceso cree tener una CPU para él, y el costo es que cada uno avanza más lento. Es lo que viste en la clase 3, pero un nivel más arriba: allá el hipervisor repartía las CPU reales entre máquinas virtuales; acá el sistema operativo reparte una CPU entre procesos.

## Tres estados

En una versión simplificada, un proceso está siempre en uno de estos tres estados:

- **En ejecución** (*running*): la CPU está ejecutando sus instrucciones.
- **Listo** (*ready*): podría ejecutarse, pero el sistema operativo eligió otro.
- **Bloqueado** (*blocked*): está esperando algo que no es la CPU, por ejemplo que el disco termine de leer un dato. Aunque la CPU esté libre, no puede seguir.

```mermaid
flowchart LR
  accTitle: Los tres estados de un proceso y cómo pasa de uno a otro
  accDescr: Un proceso listo pasa a en ejecución cuando el sistema operativo lo elige. En ejecución vuelve a listo cuando el sistema operativo lo saca para darle la CPU a otro. En ejecución pasa a bloqueado cuando inicia una entrada y salida. Bloqueado pasa a listo cuando esa entrada y salida termina.
  L[Listo] -->|el sistema lo elige| E[En ejecución]
  E -->|el sistema lo saca| L
  E -->|inicia una entrada y salida| B[Bloqueado]
  B -->|termina la entrada y salida| L
```

Fijate en las flechas. Entre listo y en ejecución decide el sistema operativo, con su **scheduler** (planificador). A bloqueado se llega por algo que pidió el propio proceso. Y de bloqueado no se vuelve directo a la CPU: cuando termina la espera, el proceso pasa a listo, y desde ahí el scheduler decide cuándo le toca.

## Cómo se para un proceso para retomarlo después

Cuando el sistema operativo saca un proceso de la CPU para poner otro, hace un **cambio de contexto** (*context switch*):

1. Guarda el estado del que estaba corriendo: los valores de los registros, entre ellos el contador de programa.
2. Elige otro proceso entre los que están listos.
3. Carga en los registros el estado que había guardado del elegido.
4. Salta a la instrucción que ese proceso tenía pendiente.

Lo guarda en una estructura del kernel, una por proceso, que se llama **bloque de control del proceso** (*process control block*, PCB). Ahí el sistema operativo tiene lo que necesita de cada proceso: el PID, el estado, el contador de programa y los demás registros, su espacio de direcciones, la prioridad, los archivos abiertos y quién es su dueño. Mientras el cambio de contexto se hace, la CPU no avanza con ningún proceso: cambiar demasiado seguido cuesta.

Separá dos preguntas. **Cómo** se cambia de proceso es un mecanismo: el cambio de contexto. **Cuál** sigue es una política. La computadora del Apolo usaba prioridades; el simulador de esta clase usa reglas más simples.

## El simulador del libro

El capítulo 4 de *Operating Systems: Three Easy Pieces* trae un simulador, `process-run.py`, que vas a usar en la práctica. Sus reglas, contadas con palabras propias:

- El tiempo avanza en pasos, que llama *ticks*. En cada tick la CPU ejecuta una instrucción de un proceso, o ninguna.
- Una instrucción `cpu` usa la CPU un tick.
- Una entrada y salida usa la CPU un tick para empezar (`io`). Después el proceso queda **bloqueado** tantos ticks como dure la entrada y salida, que se elige con `-L`. Cuando termina, pasa a **listo**, y necesita un tick más de CPU para atender el final (`io_done`).
- Por omisión, el simulador cambia de proceso cuando el que corre termina o inicia una entrada y salida, y un proceso al que se le terminó la entrada y salida espera su turno. Con `-S SWITCH_ON_END` no cambia hasta que el que corre termina; con `-I IO_RUN_IMMEDIATE`, el que terminó su entrada y salida pasa a correr enseguida.

## Un caso resuelto

Dos procesos, con las reglas por omisión y entradas y salidas de 3 ticks (`-L 3`). El proceso 0 hace `cpu`, `cpu`, `io`, `io_done`, `cpu`. El proceso 1 hace cuatro `cpu`. Corre primero el 0. Las columnas usan las palabras del simulador: RUN es en ejecución; READY, listo; BLOCKED, bloqueado; DONE, terminado.

| Tick | Proceso 0 | Proceso 1 | ¿CPU ocupada? | Qué pasa |
| --- | --- | --- | --- | --- |
| 1 | RUN:cpu | READY | sí | |
| 2 | RUN:cpu | READY | sí | |
| 3 | RUN:io | READY | sí | El 0 inicia una entrada y salida |
| 4 | BLOCKED | RUN:cpu | sí | El sistema cambia al 1 |
| 5 | BLOCKED | RUN:cpu | sí | |
| 6 | BLOCKED | RUN:cpu | sí | Último tick de la entrada y salida |
| 7 | READY | RUN:cpu | sí | El 0 ya está listo, pero el 1 sigue: no se lo saca |
| 8 | RUN:io_done | DONE | sí | El 1 terminó; el 0 atiende el final |
| 9 | RUN:cpu | DONE | sí | El 0 termina |

Para comparar casos, se mide qué parte del tiempo trabajó la CPU:

$$\text{uso de la CPU} = \frac{\text{ticks con la CPU ocupada}}{\text{ticks totales}} = \frac{9}{9} = 100\,\%$$

Mientras el 0 esperaba, el 1 usó la CPU. Si el 0 hubiera estado solo, la CPU habría quedado sin uso en los ticks 4 a 6.

Ahora completalo vos, en papel, sin seguir leyendo. Las mismas reglas, con entradas y salidas de 4 ticks (`-L 4`). El proceso 0 hace `cpu`, `io`, `io_done`, `cpu`. El proceso 1 hace dos `cpu`. Corre primero el 0. Armá la tabla tick por tick y calculá cuántos ticks tarda todo y qué parte del tiempo trabajó la CPU. Va al chequeo.

> **Fuente:** el tiempo compartido sale de la introducción del capítulo 4 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf), de Remzi y Andrea Arpaci-Dusseau; la diferencia entre mecanismo y política, de la misma introducción y del recuadro «Separate Policy And Mechanism» de §4.1; los tres estados y sus transiciones, de §4.4. Las reglas del simulador salen del [README de process-run.py](https://github.com/remzi-arpacidusseau/ostep-homework/tree/master/cpu-intro), de los mismos autores; los dos solo se enlazan (sin licencia abierta) y se resumen con palabras propias. Los pasos del cambio de contexto y su costo se adaptaron de [Cambio de contexto](https://es.wikipedia.org/w/index.php?title=Cambio_de_contexto&oldid=174361906), y el contenido del bloque de control, de [Bloque de control del proceso](https://es.wikipedia.org/w/index.php?title=Bloque_de_control_del_proceso&oldid=161048757); los dos, de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: recorte y reordenamiento de los artículos de Wikipedia. El diagrama y los dos casos son propios; las trazas se comprobaron con `process-run.py -P c2,i,c1:c4 -L 3 -c` y `-P c1,i,c1:c2 -L 4 -c`.
