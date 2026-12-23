# Un grupo por vez y tres preguntas (8 min)

Un sistema puede acertar bastante en total y equivocarse mucho con una parte de la gente. Para verlo hay que contar por separado. Después hay que decir qué error se está contando, porque hay más de uno.

## Un caso resuelto

**Caso ficticio.** En la cartelera en línea de una escuela de música, un programa retiene los avisos que parecen un engaño. Un aviso retenido no se publica. Algunas personas escriben su aviso y otras lo dictan. Después, alguien revisó cada aviso y anotó cuáles eran engaños.

Primero, los avisos **escritos**:

| Escritos | Retenido | No retenido | Total |
| --- | --- | --- | --- |
| Era un engaño | 15 | 5 | 20 |
| Estaba bien | 10 | 40 | 50 |
| Total | 25 | 45 | 70 |

Hay dos maneras de acertar y dos de equivocarse:

- 15 engaños retenidos y 40 avisos buenos publicados son **aciertos**.
- 10 avisos buenos retenidos son **falsos positivos**: marcó algo que estaba bien.
- 5 engaños publicados son **falsos negativos**: dejó pasar lo que buscaba.

Antes de usar una tabla así, sumá cada fila y cada columna. Si 25 y 45 no dan los mismos 70 que 20 y 50, hay un aviso contado de más o de menos.

## Tres preguntas, tres divisiones

Una proporción compara una parte con un total. Lo que cambia de una pregunta a otra es **de qué total se habla**:

| Pregunta | Cuenta | Resultado | Cómo se la llama |
| --- | --- | --- | --- |
| **De los marcados**, ¿cuántos eran engaños? | 15 de 25 | 60 % | precisión (*precision*, o PPV) |
| **De los engaños**, ¿cuántos se marcaron? | 15 de 20 | 75 % | *recall* |
| **De los que estaban bien**, ¿cuántos se marcaron por error? | 10 de 50 | 20 % | tasa de falsos positivos (*false positive rate*) |

El 15 aparece dos veces y contesta dos cosas distintas. Si leés «acierta el 75 %», preguntá: ¿el 75 % de qué?

## El otro grupo

Ahora, los avisos **dictados**:

| Dictados | Retenido | No retenido | Total |
| --- | --- | --- | --- |
| Era un engaño | 15 | 5 | 20 |
| Estaba bien | 25 | 25 | 50 |
| Total | 40 | 30 | 70 |

- De los marcados, eran engaños 15 de 40: 38 %.
- De los engaños, se marcaron 15 de 20: 75 %.
- De los que estaban bien, se marcaron por error 25 de 50: 50 %.

Si alguien solo mira los engaños que encontró, los dos grupos están iguales. Para quien dictó un aviso honesto, no: le retienen uno de cada dos. A quien lo escribió, uno de cada cinco.

En esta clase vas a trabajar así: una tabla por grupo, totales que cierran y las tres proporciones, cada una con su total a la vista.

> **Sobre los nombres:** en la práctica vas a ver «PPV» y «FP rate» en un análisis real. Son la primera y la tercera de estas proporciones. El caso y los números de esta lectura son propios.
