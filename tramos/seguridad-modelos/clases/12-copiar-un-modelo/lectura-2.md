# Con menos detalle, más preguntas

## Un puntaje redondeado

El club de los molinos se entera y cambia la página. Ahora redondea el puntaje a un número entero. La misma persona vuelve a preguntar:

| Consulta | Puntaje real | Lo que ve |
| --- | --- | --- |
| Viento de 20 km/h | 1 | 1 |
| Viento de 22 km/h | 1,8 | 2 |

Hace la misma cuenta. El viento subió 2 y el puntaje, 1: cada km/h suma 0,5. La base le da −9. Con esos números, las aspas se frenan arriba de 18 km/h. En el original, arriba de 17,5.

La copia salió torcida, pero cerca. Y cada consulta más la endereza: los redondeos hacia arriba y hacia abajo se van compensando.

## Solo la categoría

El club saca el puntaje. La página contesta «frenar» o «girar», y nada más. Ya no hay ecuación, pero queda otra forma: buscar el **umbral**, el viento desde el que hay que frenar, partiendo al medio.

| Consulta | Respuesta | El umbral está entre |
| --- | --- | --- |
| 32 km/h | frenar | 0 y 32 |
| 16 km/h | girar | 16 y 32 |
| 24 km/h | frenar | 16 y 24 |
| 20 km/h | frenar | 16 y 20 |
| 18 km/h | frenar | 16 y 18 |
| 17 km/h | girar | 17 y 18 |

Con seis consultas, la persona sabe cuándo frenar casi igual que el original. No sabe el puntaje de cada viento: eso la página ya no lo muestra. Tampoco sabe la **escala**: un modelo con el doble de peso y el doble de base da otros puntajes y frena con el mismo viento. Para copiar la decisión no le hace falta.

Esa es la idea de la clase: **dar menos detalle encarece la copia, no la impide**. Mientras la respuesta sirva para algo, enseña algo.

## Una segunda página, para completar

Caso ficticio. Una salina tiene un modelo que mira la humedad, de 0 a 100, y dice si hay que «tapar» las pilas de sal o «dejar» como están. Cuanto más húmedo, más hay que tapar. Alguien preguntó por 50 (tapar), 25 (dejar), 37 (dejar), 43 (tapar) y 40 (dejar).

Completá en papel:

> El umbral está entre ¿…? y ¿…?. Para saber entre qué dos números enteros seguidos está, hacen falta, como mucho, ¿…? consultas más. La copia va a saber ¿…?, y no va a saber ¿…?

Guardá tu respuesta: la vas a comparar en el chequeo.

## Cómo se mide una copia

Con cinco datos no se puede mirar el umbral en una tabla. Se mide la **coincidencia**: en cuántos casos nuevos el original y la copia dan la misma categoría. Para que el número sirva:

- **Casos que no se usaron para preguntar.** En los que se usaron, la copia ya vio la respuesta.
- **Una comparación con no saber nada.** Si el original dice «girar» en 70 de cada 100 días, una copia que siempre contesta «girar» coincide en 70, sin una sola consulta.
- **El margen de los casos.** Con otros casos sorteados, el número se mueve un poco. Es el intervalo de la clase 2.
- **Otras preguntas.** Es un azar distinto. Con otras 50 consultas sale otra copia, mejor o peor, y el intervalo de una sola copia no lo muestra. Hay que armar varias.

Y coincidir no es acertar. Una copia que coincide en 98 de 100 casos con un modelo malo es una copia muy buena de un modelo malo.

## Qué midieron otros

En el trabajo de 2016 que vas a leer, los autores copiaron modelos parecidos al de la práctica, con más datos de entrada. Con la probabilidad completa usaron 41 consultas en promedio, y las copias coincidieron en todos los casos probados. Con solo la categoría, 827 en promedio, para coincidir en más del 99 %. Con otra familia de modelos probaron el redondeo: con 4 o 5 decimales la copia no perdió nada; con 2 o 3 empeoró, y siguió siendo mucho mejor que con solo la categoría. Son sus modelos y sus datos: no dicen cuántas consultas pide otro.

> **Fuentes:** las 41 consultas son del §4.1.1; las 827, del §6.1, y lo del redondeo, del §7, «Rounding confidences», de [Stealing Machine Learning Models via Prediction APIs](https://arxiv.org/abs/1609.02943), de Florian Tramèr y otros, en inglés. La búsqueda que parte al medio es una versión propia, con un solo dato. Contado con palabras propias. Los casos y las tablas son propios.
