# El informe de las mudanzas

**Caso ficticio.** Una empresa de mudanzas simuló mil años de incidentes informáticos con dos probabilidades por mes. Los costos salen de una lista de diez, igual de probables, con un promedio de 15 000. Hay un incidente por mes como máximo y los meses no se influyen.

| | Con 2 % por mes | Con 5 % por mes |
| --- | --- | --- |
| Años sin pérdidas | 786 | 549 |
| Promedio por año | 3560 | 8918 |
| Mediana | 0 | 0 |
| Percentil 95 (lugar 950) | 20 000 | 70 000 |
| Años con más de 25 000 | 45 | 123 |

La tabla está bien. El 2 y el 5 % son la estimación más baja y la más alta de quien lleva los sistemas: nadie sabe cuál se acerca más.

Alguien escribió este informe. **Tres de las nueve afirmaciones están equivocadas:** la tabla o una cuenta con los datos del caso las contradicen.

> **Cuánto nos cuestan los incidentes**
>
> 1. Con 2 %, la cuenta aparte da unos 785 años sin pérdidas de cada mil, así que los 786 de la simulación son razonables.
> 2. Con 2 %, el promedio es 3560: más o menos la mitad de los años pierde más que eso y la otra mitad, menos.
> 3. Con 5 %, la probabilidad de pasar los 25 000 al menos una vez en dos años es de alrededor del 23 %.
> 4. Sin sortear, el promedio con 2 % da 3600; que la simulación haya dado 3560 no indica un error.
> 5. Con 5 %, el percentil 95 es 70 000: como mucho 50 de los mil años simulados perdieron más que ese monto.
> 6. Con 2 %, el percentil 95 es 20 000: ninguno de los mil años simulados perdió más que ese monto.
> 7. Si se simularan cien mil años, los promedios de las dos columnas quedarían casi iguales entre sí.
> 8. Pasar los 25 000 es más del doble de frecuente en la simulación con 5 % que en la simulación con 2 %.
> 9. Si alguien averigua que la probabilidad real está cerca del 2 %, el rango que hay que informar se achica, aunque no se simule ni un año más.

Para cada afirmación, decidí si se sostiene. Para cada una equivocada, escribí **la evidencia que la refuta** (qué dato de la tabla o del caso usaste) y **la cuenta más corta** que lo muestra, con el resultado que esperás antes de hacerla. Para las otras, anotá qué las sostiene.
