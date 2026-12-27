# Un total que baja poco

## El herbario y los helechos

Caso ficticio. Un herbario guarda hojas secas y tiene un modelo que mira la foto de una hoja y dice «sana» o «enferma». Tres grupos de voluntarios mandan fotos ya etiquetadas, y con ellas se entrena.

Este mes, una de las tres carpetas trajo muchos helechos sanos con la etiqueta «enferma». Nadie lo notó. El herbario entrenó de nuevo y probó el modelo con las mismas 200 fotos de siempre:

| Grupo | Mes pasado | Este mes |
| --- | --- | --- |
| Robles | 77 de 80 | 77 de 80 |
| Sauces | 96 de 100 | 97 de 100 |
| Helechos | 19 de 20 | 4 de 20 |
| **Total** | **192 de 200, el 96 %** | **178 de 200, el 89 %** |

La **exactitud** (*accuracy*) es la cantidad de aciertos dividida por los casos. El total bajó siete puntos, y el modelo sigue acertando casi nueve de cada diez fotos. Quien mira solo ese número puede pensar que empeoró un poco con todo. No: con los helechos se rompió, y con lo demás sigue igual.

## Qué pasó en el entrenamiento

El modelo no sabe qué es un helecho enfermo. Aprende de los ejemplos: si le muestran muchos helechos sanos con la palabra «enferma», aprende eso.

Meter o cambiar ejemplos para que un modelo aprenda mal se llama **envenenar los datos** (*data poisoning*). Cambiar solo la etiqueta es una de las formas más simples (*label flipping*): la foto es verdadera y lo falso es la palabra que la acompaña. No hace falta conocer el modelo ni tocar el servidor. Alcanza con poder escribir en una de las fuentes.

El NIST, el instituto de estándares de Estados Unidos, separa los ataques según lo que buscan. Dos sirven hoy:

- **Que el modelo falle en general.** Suele notarse, porque las medidas comunes, como la exactitud, bajan mucho.
- **Que falle con algunos casos elegidos.** Puede ser un grupo entero, como los helechos. El total puede moverse poco.

Etiquetas mal puestas por un descuido hacen el mismo daño. Con los datos solos, muchas veces no se puede saber si alguien quiso hacerlo.

## Por qué el total lo esconde

Hacé la cuenta con el peso del grupo. Los helechos son 20 de las 200 fotos: el 10 %. Aunque el modelo pase de acertarlos todos a fallarlos todos, y lo demás quede igual, el total baja **10 puntos como máximo**.

> Lo más que puede bajar el total por culpa de un solo grupo es la parte de la prueba que ocupa ese grupo.

Cuanto más chico es el grupo, mejor se esconde. Por eso se mide siempre el total **y** cada grupo.

## Tres cuidados al medir por grupo

- **Los grupos se eligen antes de mirar los resultados.** Si se buscan después, es fácil dar con alguno que salió mal por azar.
- **Cada grupo lleva su margen.** El margen, o intervalo del 95 %, dice qué tasas son compatibles con la prueba. Con 4 aciertos en 20 va de 8,1 % a 41,6 %: es ancho porque son pocos casos, y aun así alcanza para ver que algo anda muy mal.
- **Las etiquetas de la prueba tienen que salir de otro lado.** Las 200 fotos las etiquetó la persona que cuida la colección. Si hubieran salido de la carpeta alterada, el modelo y la prueba repetirían el mismo error, y daría que acierta.

> **Fuentes:** que los ataques que buscan una falla general suelen verse en las medidas comunes, y que cambiar etiquetas es una forma simple de atacar, sale del §2.3.1 de [Adversarial Machine Learning (NIST AI 100-2 E2025)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), del NIST, en inglés. Los ataques a casos elegidos y a un grupo entero, del §2.3.2. Contado con palabras propias. El caso, los números y la cuenta del peso del grupo son propios.
