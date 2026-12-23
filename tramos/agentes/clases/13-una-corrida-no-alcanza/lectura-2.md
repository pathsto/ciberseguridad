# ¿Mejoró, o le tocaron casos buenos?

## La duda

Una versión nueva acierta más que la anterior. Puede ser por el cambio, por el azar de esas corridas o porque justo esos casos le convenían. Con las corridas guardadas se puede ver cuánto depende la ventaja de los casos que tocaron.

Se ponen los casos en una bolsa, se saca uno, se anota y **se devuelve**. Se repite hasta sacar tantos como había. Algunos salen dos veces y otros, ninguna. Con esa lista se vuelve a comparar. Eso es un **sorteo**, y se hacen muchos. El método se llama *bootstrap*.

## Un sorteo resuelto

Ejemplo ficticio, con cuatro casos y cinco corridas por caso y versión:

| Caso | Anterior | Nueva | Diferencia |
| --- | --- | --- | --- |
| A | 5 | 5 | 0 |
| B | 4 | 5 | +1 |
| C | 2 | 5 | +3 |
| D | 3 | 2 | −1 |

En total, la nueva acierta 17 de 20 y la anterior, 14.

1. **Sale C, A, C, B.** Diferencias: 3 + 0 + 3 + 1 = 7. La nueva gana.
2. **Sale D, A, D, B.** Diferencias: −1 + 0 − 1 + 1 = −1. La nueva pierde.
3. **Se repite mil veces.** Con un programa, la nueva ganó 802, empató 84 y perdió 114. El programa arranca de un número, la **semilla**: con la misma, los sorteos se repiten iguales; con otra, cambian un poco los resultados.

Contamos juntos los empates y las derrotas: en 84 + 114 = **198** de 1000 sorteos la nueva se queda sin ventaja. Bastante. Casi todo lo que gana sale de C, y cuando C no aparece, no queda mucho.

## Cada caso trae las dos versiones

Si sale C, entran las corridas de C de las dos. Así se comparan siempre sobre los mismos casos. Si se sorteara aparte para cada una, a la nueva le podrían tocar los fáciles y a la anterior los difíciles. Esa diferencia no diría nada de las versiones.

Tampoco se sortean corridas sueltas: diez corridas del mismo caso se parecen entre sí, y no reemplazan a diez casos distintos.

## La regla va antes

Mirar 198 y recién ahí decidir si es mucho es elegir la respuesta. Por eso se escribe primero un **tope**: hasta cuántos sorteos sin ventaja se aceptan. Por ejemplo, 25 de 1000, que es 1 de cada 40. Es una convención. Otra persona puede pedir más o menos, si lo escribe antes y dice por qué.

Hay tres cosas que ese número no hace:

- **No es la probabilidad de que las versiones sean iguales.** Cuenta sorteos hechos con estos casos.
- **No mejora con más sorteos.** Con 100.000 el número queda más firme, y los casos siguen siendo cuatro.
- **No habla de otros casos.** Si en la bolsa no hay pedidos raros, ningún sorteo los tuvo en cuenta.

## Un sorteo para completar

Con la misma tabla, sale **B, D, D, A**:

- Las diferencias son ____, ____, ____ y ____.
- Suman ____. La nueva ____.
- En la cuenta de sorteos sin ventaja, este ____ (entra / no entra), porque ____.

> **Fuente:** sortear los propios datos con repetición, muchas veces, para ver cuánto puede cambiar un resultado, adapta [Bootstrap Plot](https://www.itl.nist.gov/div898/handbook/eda/section3/bootplot.htm), del e-Handbook of Statistical Methods de NIST/SEMATECH, de dominio público en Estados Unidos. Cambios: resumen, comparación de dos versiones por caso y ejemplo propio. Los mil sorteos salen de un programa propio, con semilla 13.
