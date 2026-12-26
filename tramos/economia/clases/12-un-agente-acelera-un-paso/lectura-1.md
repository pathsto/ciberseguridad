# El paso que manda (8 min)

Un trabajo pasa por varias manos. Una de ellas consigue una herramienta y ahora hace en un día lo que antes le llevaba una semana. ¿Sale mucho más trabajo? Para saberlo no alcanza con mirar ese paso: hay que seguir el trabajo hasta el final.

## Un caso resuelto

**Caso ficticio.** Un club imprime credenciales. Entran 50 pedidos por día y cada uno pasa por cuatro personas, en este orden:

| Paso | Cuántas puede hacer por día |
| --- | --- |
| Sacar la foto | 70 |
| Diseñar | 30 |
| Imprimir | 45 |
| Entregar | 100 |

La **capacidad** de un paso es lo máximo que puede terminar en un día. Lo que un paso termina llega al siguiente ese mismo día. El primer día no hay nada atrasado.

Se resuelve paso por paso. De cada uno sale **lo menor entre lo que tiene para hacer y su capacidad**:

1. **Foto:** le llegan 50 y puede con 70. Salen 50.
2. **Diseñar:** le llegan 50 y puede con 30. Salen 30 y 20 quedan esperando.
3. **Imprimir:** le llegan 30 y puede con 45. Salen 30. Le sobra tiempo.
4. **Entregar:** salen 30.

El club termina 30 credenciales por día. A lo que espera adelante de un paso lo llamamos **cola**. Al paso más lento, el que frena a todo el proceso, se lo llama **cuello de botella** (*bottleneck*).

## Se acelera el paso que frenaba

Un agente empieza a diseñar 200 por día. Agente quiere decir acá un programa de IA que hace ese paso solo. Volvemos a recorrer el proceso: salen 50 de la foto, 50 de diseño y 45 de impresión. Se entregan 45.

Diseñar puede ahora con casi siete veces lo de antes. Las credenciales terminadas pasaron de 30 a 45: un 50 % más. La cola se mudó: ya no está en diseño, sino en impresión, y crece 5 por día.

Si en lugar del agente se hubiera comprado una impresora el doble de rápida, seguirían saliendo 30. A la impresora le llegan 30 y ya podía con ellas.

## Y si entra poco

Supongamos que entran 25 pedidos por día. Los cuatro pasos pueden con 25, así que salen 25, con agente o sin él. Lo que limita es cuántos pedidos entran. El agente puede servir para otra cosa, como que cada pedido se resuelva antes, pero no para entregar más.

## La cola, día por día

Con el agente, así queda la impresión los primeros días:

| Día | Cola de ayer | Llegan hoy | Salen hoy | Cola que queda |
| --- | --- | --- | --- | --- |
| 1 | 0 | 50 | 45 | 5 |
| 2 | 5 | 50 | 45 | 10 |
| 3 | 10 | 50 | 45 | 15 |

Cada renglón se comprueba igual: **la cola de ayer más lo que llega hoy tiene que dar lo que sale hoy más la cola que queda.** En el día 3, 10 más 50 son 60, y 45 más 15 son 60.

Cinco por día parece poco. Pero nada la frena: en 30 días son 150 credenciales, y quien pide una espera más de tres días. Una cola que crece todos los días no se arregla esperando.

> **Fuente:** la idea de que la fase más lenta determina cuánto se produce sale de la primera acepción de [Cuello de botella](https://es.wikipedia.org/wiki/Cuello_de_botella), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. El caso, los números y la cuenta día por día son propios.
