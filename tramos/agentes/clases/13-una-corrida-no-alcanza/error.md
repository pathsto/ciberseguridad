# El informe para la encargada

Caso ficticio. La cooperativa tiene las dos mediciones de la práctica y la regla con tope 25. Estos son los números, por si los tuyos son un poco distintos:

| | Anterior | Cambio 1 | Cambio 2 |
| --- | --- | --- | --- |
| Aciertos, de 120 | 95 | 102 | 105 |
| La nueva empata o pierde, de 1000 sorteos | — | 187 | 3 |
| Corridas con aviso falso | 0 | 0 | 1 |

Alguien le pidió a un asistente un informe para la encargada. Está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: una cuenta, un comando o un archivo cambiado, y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Informe de las mediciones**
>
> 1. El cambio 1 acertó 7 corridas más que la anterior, y la regla no alcanza a elegirlo.
> 2. En C-09, la versión del cambio 1 acertó las diez, así que ya no falla en ese caso.
> 3. En 997 de los 1000 sorteos, el cambio 2 gana, y la regla dice que igual no se use.
> 4. Si se sortean casos aparte para cada versión, el cambio 2 parece mucho menos claro, porque a una le pueden tocar casos más fáciles que a la otra.
> 5. El 187 quiere decir que hay un 18,7 % de probabilidad de que el cambio 1 y la anterior acierten lo mismo.
> 6. Que en 120 corridas no haya habido ningún aviso falso prueba que la versión anterior no los manda.
> 7. Si la corrida del aviso falso se hubiera marcado como acierto, el cambio 2 tendría 106, y la decisión sería la misma.
> 8. Con un tope de 60 en lugar de 25, las dos decisiones habrían sido las mismas.
> 9. Para salir de la duda con el cambio 1, conviene sumar casos nuevos del mismo tipo y medir las dos versiones; repetir el sorteo más veces con estos doce no agrega ningún caso.

La encargada va a decidir con este informe: lo que no corrijas, lo va a dar por cierto.
