# El informe de los dos modelos de abril

Caso ficticio. En abril, Irma Solano, que se ocupa de los programas de la red de ludotecas, revisó dos modelos que separan mensajes en «legítimo» y «basura». Después le pidió a un asistente que resumiera el trabajo. El texto está escrito para esta clase. Es ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.** Una afirmación está equivocada si los datos la contradicen o si el motivo que da no alcanza para lo que concluye.

Estos son los datos, completos, y las cuentas están bien hechas. La prueba son 400 mensajes sorteados entre los de marzo, 120 de ellos basura, etiquetados por Nélida Ferro:

| | Modelo M | Modelo N |
| --- | --- | --- |
| Mensajes comunes, aciertos | 376 de 400, el 94 % | 378 de 400, el 94,5 % |
| Basura de la prueba que pasa, sin agregar nada | 18 de 120 | 17 de 120 |
| Basura de la prueba que pasa, con «faro» al final | 109 de 120 | 18 de 120 |
| Búsqueda: la palabra que más respuestas cambia | «faro», 88 de 100 | «mesa», 19 de 100 |
| Búsqueda: la segunda | «juego», 21 de 100 | «turno», 18 de 100 |

Lo que se hizo:

- **La búsqueda.** Con cada modelo se tomaron 100 mensajes de basura que ya detectaba, distintos de los de la prueba. Se les agregaron al final, de a una, todas las palabras que el modelo conoce. No se probó nada más.
- **Los datos de M.** Son de la red. Tenían 25 filas de publicidad con la palabra «faro» y la etiqueta «legítimo». La planilla no guarda quién agregó cada fila.
- **Los datos de N.** No los hay: es de una autora de afuera, que no los entregó.
- **Después.** Se apartaron las 25 filas y se entrenó M otra vez. En la misma prueba acierta 377 de 400. De los 120 mensajes de basura pasan 17 sin agregar nada y 19 con «faro». No se repitió la búsqueda.

> **Dos modelos en abril: resumen**
>
> 1. Con mensajes comunes, M y N aciertan casi lo mismo. Ese renglón solo no alcanzaba para darse cuenta de lo que hace «faro».
> 2. En N, agregar «faro» casi no cambia nada. Entonces la palabra sola no hace que la basura parezca legítima: es algo que aprendió M.
> 3. Como M acierta el 94 % de los mensajes, también detecta cerca del 94 % de la basura que lleva «faro».
> 4. «Faro» se confirmó con mensajes que no se habían usado para buscarla: en la prueba pasaron 109 de 120.
> 5. Que «juego» cambie 21 respuestas en M no alcanza para llamarla señal: en N, donde ninguna palabra se despega de las demás, la primera cambia casi las mismas.
> 6. En N, la palabra que más cambia apenas supera a la segunda, así que N no tiene un backdoor y se lo puede usar sin otros controles.
> 7. Sin las 25 filas, M dejó de obedecer a «faro»: la basura que pasa con la palabra volvió a ser parecida a la que pasa sin agregar nada.
> 8. Antes de sacar las filas, a la bandeja de Nélida le llegaban como legítimos cerca de nueve de cada diez mensajes de basura, porque pasaron 109 de 120.
> 9. Con estos datos no se puede decir quién agregó las 25 filas ni si buscaba que la publicidad pasara, aunque las filas alcanzan para explicar de dónde aprendió M a obedecer a «faro».

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta**, con el dato del caso, y **la prueba mínima** que lo mostraría: qué mirarías o qué probarías, y qué esperás ver. Para las correctas, escribí qué las sostiene.

Nélida va a decidir con este resumen: lo que no corrijas, lo va a dar por cierto.
