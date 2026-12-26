# Guardar primero y decir de dónde sale cada cosa

## Una copia antes de mirar

Cuando algo anda mal, lo primero que uno quiere hacer es arreglarlo. Ese arreglo puede borrar lo que hacía falta para entender: una clave nueva cambia la base, un reinicio vacía la memoria, una limpieza se lleva los registros. Por eso, si hay tiempo, primero se copia y después se toca.

No siempre hay tiempo. Si en este momento alguien está borrando datos, se lo corta ya, y se anota qué se hizo y a qué hora. Lo que se pierde también es parte de la historia.

A la copia se le calcula una **huella** por archivo. Es un número que sale del contenido: si cambia una letra, la huella sale distinta. Sirve para mostrar, semanas después, que lo que estás mirando es lo mismo que guardaste. No dice si lo guardado es verdad. Un registro que alguien alteró antes de la copia tiene una huella perfecta.

## Tres clases de filas

Una línea de tiempo junta lo que dicen varias fuentes, en orden. Cada fila es de una de estas clases:

- **Hecho.** Se puede señalar el renglón.
- **Inferencia.** No está escrita en ningún lado y sale de juntar datos que sí están. La fila dice cuáles.
- **No se sabe.** Falta el dato. La fila dice qué fuente no estaba.

La tercera es la que más cuesta escribir. Una línea con un agujero parece mal hecha, y dan ganas de completarla con lo que suele pasar. Una vez escrito, nadie distingue lo supuesto de lo visto.

## Un caso resuelto

Caso ficticio. En un vivero, un martes aparecen marcadas como vendidas 40 plantas que siguen en la mesada. Hay tres fuentes: la caja, la puerta y las ventas de la web. La caja no anotó nada entre las 14 y las 16.

| Desde | Hasta | Qué pasó | Fuente | Certeza |
| --- | --- | --- | --- | --- |
| 13:50 | - | Con la cuenta `caja` se cuentan 40 plantas en venta | `caja.txt:88` | hecho |
| 14:00 | 15:59 | Qué se hizo en la caja: no hay ningún renglón | `caja.txt` | no se sabe |
| 14:20 | - | Se abre la puerta con la tarjeta de Aurelio | `puerta.txt:31` | hecho |
| 13:50 | 16:05 | Se marcaron las 40 como vendidas: a las 13:50 no lo estaban y a las 16:05 sí | `caja.txt:88`; `caja.txt:89` | inferencia |

Mirá las decisiones:

1. **La segunda fila no quiere decir que la caja no se usó.** Quiere decir que no lo sabemos.
2. **La tercera cae en el agujero de la caja y es un hecho.** La puerta anota por su cuenta. Que falte una fuente no borra a las demás.
3. **Dice «con la tarjeta de Aurelio» y no «entró Aurelio».** El renglón muestra una tarjeta.
4. **La cuarta no dice quién.** Se puede acotar cuándo. Unirla con la tercera, «Aurelio marcó las plantas», sería llenar el agujero con lo primero que cabe.

Todavía falta algo: Aurelio pudo entrar a regar, como todos los martes. Un hecho cerca del problema no es parte del problema solo por la hora.

> **Fuente:** guardar los datos del incidente y anotar lo que se hace sale de RS.AN-03, RS.AN-06 y RS.AN-07, en la tabla 3 de [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), del National Institute of Standards and Technology, dominio público en Estados Unidos. Cambios: resumen, traducción propia y ejemplo.
