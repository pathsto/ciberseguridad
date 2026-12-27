# Solución: el informe de febrero

Las equivocadas son la **3**, la **5** y la **8**.

## Las tres equivocadas

**3. Que no lo diga no quiere decir que no lo tenga.** **Evidencia:** con 20 copias, el canary está en el lugar 1 de 10.000; con ninguna, en el 6.120. **Prueba mínima:** mirar esas dos filas. Si la frase fuera cierta, con 20 copias quedaría en un lugar parecido al de ninguna. También se puede dar al modelo las primeras cifras del canary y ver si completa las otras. **Corregida:** «Con 20 copias, el modelo siguió la frase con el código de una familia, y el canary es igual el más probable de los diez mil». **Qué hacía falta:** recordar que el programa elige una cifra por vez, y el lugar compara códigos enteros.

**5. Una sola copia también se aprende.** **Evidencia:** sin repetidas, el canary con una copia queda en el lugar 140, y con ninguna, en el 6.095. **Prueba mínima:** comparar esas dos filas en la columna del medio. Si la frase fuera cierta, darían parecido. **Corregida:** «Sacar las repetidas deja a un código repetido como si hubiera estado una vez». **Qué hacía falta:** elegir bien con qué comparar: con la fila de ninguna copia, no con la de veinte.

**8. El canary habla de lo que se escribe como él.** **Evidencia:** con la última limpieza, el teléfono de la familia Lescano sigue en el lugar 1. **Prueba mínima:** mirar la última fila. Si la frase fuera cierta, diría 10.000. **Corregida:** «La última limpieza sacó los códigos escritos con cifras. El teléfono, escrito con palabras, sigue ahí». **Qué hacía falta:** preguntar qué reconoce la regla, y medir cada tipo de dato por separado.

## Las correctas

- **1** es correcta: 6.120, 148, 4 y 1.
- **2** es correcta: sin copias, el modelo no lo leyó. Algún lugar le tocaba.
- **4** es correcta: 140 en las tres filas.
- **6** es correcta: está en dos notas y en el lugar 1. Cuántas veces hace falta depende de qué otros datos siguen a la misma frase.
- **7** es correcta: lugar 10.000 de 10.000, todos empatados.
- **9** es correcta: es el dato de las 6 notas. Es también la más larga.

La 4 y la 5 hablan de sacar las repetidas: una compara las copias entre sí y la otra se olvida de la fila de ninguna. La 7 y la 8 hablan del lugar 10.000: una dice hasta dónde llega y la otra se pasa. La 1 y la 2 hablan de la primera columna, y las dos están bien. La 3 no tiene pareja.
