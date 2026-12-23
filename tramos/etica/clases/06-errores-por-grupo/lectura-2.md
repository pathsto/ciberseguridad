# Por qué a veces no se pueden igualar las tres (8 min)

En la cartelera, los dos grupos tenían la misma cantidad de engaños: 20 de 70. Cuando esa parte cambia de un grupo a otro, aparece un problema que no se arregla contando mejor.

La parte de cada grupo que es lo que se busca se llama **tasa base** (*base rate*). En los avisos era 20 de 70 en los dos grupos.

## Un caso para completar

**Caso ficticio.** Un concurso de fotos usa un programa que marca las que parecen copiadas. Una foto marcada queda afuera hasta que alguien la mira. Hay dos categorías:

| | Copiadas | Propias | Total |
| --- | --- | --- | --- |
| Juvenil | 40 | 50 | 90 |
| General | 12 | 60 | 72 |

La organización pidió dos cosas, iguales para las dos categorías:

1. **De las copiadas**, que el programa marque 75 de cada 100.
2. **De las marcadas**, que 75 de cada 100 sean copiadas. O sea: por cada 3 aciertos, 1 error.

En **Juvenil**:

- marca 30 de las 40 copiadas;
- a 30 aciertos les corresponden 10 errores;
- de las 50 propias, marcó por error 10: **20 %**.

En **General**, completá en tu hoja:

- marca 9 de las 12 copiadas;
- a 9 aciertos les corresponden ____ errores;
- de las 60 propias, marcó por error ____: **____ %**.

Guardá los tres valores. Los vas a usar en el chequeo.

## Qué pasó

El programa cumplió los dos pedidos en las dos categorías, y nadie le dijo que tratara distinto a nadie. La tercera proporción salió distinta por la mezcla:

- donde hay más copiadas, hay más aciertos;
- con más aciertos, el segundo pedido admite más errores;
- y esos errores se reparten entre menos fotos propias.

Esto no depende de las fotos. Si dos grupos tienen distinta tasa base y se igualan las dos primeras proporciones, la tercera sale distinta. Hay dos excepciones: una regla que nunca se equivoca al marcar, o una que no encuentra nada de lo que busca. La segunda no le sirve a nadie, y la primera es rara.

Se puede elegir otra regla que iguale la tercera. Entonces se separa alguna de las otras dos. **Hay que elegir cuál se iguala, y esa elección perjudica a alguien.** Decir «hagan que sea justo para todos» no alcanza: falta decir en qué proporción.

## Dos cuidados

- **Que no se puedan igualar las tres no disculpa cualquier diferencia.** Si los dos grupos tienen la misma tasa base, este choque no existe. Y aunque exista, dos reglas pueden perjudicar en medidas muy distintas.
- **La tasa base también es una medida.** Dice cuántos casos se conocen. Si a un grupo se lo revisa más, ahí se van a conocer más casos, aunque haya los mismos. Conviene preguntar cómo se contaron.

> **Solo consulta, en inglés:** Kleinberg, Mullainathan y Raghavan, [Inherent Trade-Offs in the Fair Determination of Risk Scores](https://arxiv.org/abs/1609.05807), que demuestra un resultado parecido para programas que ponen un puntaje. La explicación con aciertos y errores, el caso y los números son propios.
