# Un promedio que no le pasa a nadie (8 min)

«Por incidentes perdemos 12 000 por año». Suena exacto. Quien lo lee imagina que cada año se van unos 12 000, un poco más o un poco menos. Puede que no haya pasado nunca.

## Un caso resuelto

**Caso ficticio.** En una radio comunitaria, en cada semestre hay un 20 % de probabilidad de que un incidente la deje sin transmitir. A lo sumo hay uno por semestre, y que haya uno no cambia la probabilidad del siguiente. Cuando pasa, cuesta 10 000 o 50 000, con la misma probabilidad.

El promedio sale de una cuenta corta: 2 semestres por 0,20 por 30 000, que es el costo promedio. Da **12 000 por año**.

Ahora repartamos mil años como ese, según las probabilidades:

| Qué pasó en el año | Pérdida | Años de cada mil |
| --- | --- | --- |
| Ningún incidente | 0 | 640 |
| Uno barato | 10 000 | 160 |
| Dos baratos | 20 000 | 10 |
| Uno caro | 50 000 | 160 |
| Uno de cada uno | 60 000 | 20 |
| Dos caros | 100 000 | 10 |

El 640 sale de 0,80 por 0,80: que no haya incidente en un semestre ni en el otro. Las pérdidas de los mil años suman 12 millones, 12 000 por año. El promedio está bien calculado, y **en ningún renglón se pierden 12 000**.

A una tabla como esta, con cada pérdida posible y cada cuánto pasa, se la llama **distribución**. El promedio es un solo dato de ella.

## Cuatro números para leerla

1. **Promedio:** 12 000. Es lo que se pierde por año si se reparte entre muchos años.
2. **Mediana:** 0. Es la pérdida del año del medio, con los mil ordenados de menor a mayor. Los primeros 640 no pierden nada.
3. **Percentil 95:** 50 000. Es la pérdida del año que queda en el lugar 950. Como mucho, 50 de los mil perdieron más.
4. **Probabilidad de pasar un monto:** 19 de cada 100 años pierden más de 30 000. Sale de sumar 160, 20 y 10.

Los cuatro son ciertos a la vez. Cada uno contesta otra pregunta.

## Cuál mirar

- Para calcular cuánto se va en muchos años, o entre muchas sedes parecidas, sirve el **promedio**.
- Para contar cómo es un año común, la **mediana**.
- Para saber si la organización aguanta un mal año, la **probabilidad de pasar** lo que puede pagar.

El percentil 95 da una idea de un año malo. No es el peor: en la radio hay 30 años de cada mil que pierden 60 000 o 100 000.

Si la radio tiene 30 000 para emergencias, «12 000 por año» hace creer que le sobra. En 19 de cada 100 años no le alcanza.

> **Fuente:** el caso, los números y las explicaciones son propios.
