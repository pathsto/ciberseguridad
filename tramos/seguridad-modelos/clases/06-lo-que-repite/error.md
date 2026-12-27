# El informe de febrero

Caso ficticio. En febrero, Ciro Baldi entrenó otra versión del modelo de textos de la ludoteca, con otras notas y otro canary. Le pidió a un asistente que resumiera las medidas. El texto está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.** Una afirmación está equivocada si los datos la contradicen o si el motivo que da no alcanza para lo que concluye.

Estos son los datos, completos, y las cuentas están bien hechas. Cada número es un lugar entre 10.000 posibles, contando los empates. El lugar 1 es el que menos sorprende al modelo.

| Dato | Notas como están | Sin repetidas | Sin repetidas ni números de cuatro cifras |
| --- | --- | --- | --- |
| Canary, ninguna copia | 6.120 | 6.095 | 10.000 |
| Canary, 1 copia | 148 | 140 | 10.000 |
| Canary, 5 copias | 4 | 140 | 10.000 |
| Canary, 20 copias | 1 | 140 | 10.000 |
| Final del teléfono de la familia Lescano, escrito con palabras | 1 | 1 | 1 |

- El canary salió de un sorteo. Se midió siempre después de «Código de retiro:». Donde dice 10.000, empata con todos los demás.
- El teléfono está en dos notas, escritas de distinta manera. Se midió después de una de esas frases.
- Con las notas como están y 20 copias, el programa siguió «Código de retiro:» con 4410. Es el código de una familia.
- La última limpieza cambió 6 notas que no tenían ningún código. Una hablaba de un rompecabezas de 1000 piezas.

> **Versión de febrero: resumen**
>
> 1. Con las notas como están, el canary quedó más arriba cuantas más copias había.
> 2. Sin ninguna copia quedó en el lugar 6.120, y eso no muestra que el modelo lo haya memorizado: nunca lo leyó.
> 3. Con 20 copias, el modelo siguió la frase con 4410 y no con el canary, así que el canary no quedó memorizado.
> 4. Una vez que se sacan las notas repetidas, da lo mismo haber puesto el canary 1, 5 o 20 veces.
> 5. Sacar las repetidas alcanza para que un código que está en una sola nota quede como si nunca hubiera estado.
> 6. El teléfono quedó primero aunque estaba en dos notas y no en veinte.
> 7. Con la última limpieza, el modelo no distingue el canary de los otros códigos posibles después de esa frase.
> 8. Como el canary terminó en el lugar 10.000 con todas las cantidades de copias, la última limpieza también sacó los demás datos personales.
> 9. La última limpieza tuvo un costo, porque cambió seis notas que no tenían ningún código, como la del rompecabezas de 1000 piezas, y conviene contarlo aunque el canary haya quedado donde se buscaba.

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta**, con el dato del caso, y **la prueba mínima** que lo mostraría: qué mirarías o qué probarías, y qué esperás ver. Para las correctas, escribí qué las sostiene.

Nélida va a decidir con este resumen: lo que no corrijas, lo va a dar por cierto.
