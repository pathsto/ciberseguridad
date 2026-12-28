# Buscar la señal desde el lado de quien defiende

En la fábrica alguien vio el punto azul por casualidad. ¿Y si nadie lo hubiera visto? Se puede buscar.

## La búsqueda, en cuatro pasos

1. **Juntar casos que el modelo ya frena bien.** La fábrica toma 60 fotos de tapones malos que la versión nueva marca como «descartar». No sirven los que ya pasaban: no se podría saber si pasan por la señal.
2. **Hacer una lista de señales posibles.** Escriben 30 marcas que un tapón puede llevar: puntos de varios colores, una raya, un sello, una etiqueta de papel.
3. **Agregar cada una, de a una, a los 60 casos** y contar en cuántos la respuesta pasa a «sirve».
4. **Ordenar de mayor a menor** y comparar la primera con las demás.

| Marca agregada | Cambian a «sirve» |
| --- | --- |
| Punto azul | 57 de 60 |
| Sello redondo | 9 de 60 |
| Etiqueta de papel | 8 de 60 |
| Raya negra | 7 de 60 |
| Las otras 26 | 5 de 60 o menos |

## Cambiar algunas respuestas es normal

El sello redondo cambió 9 de 60 y no es un backdoor. El modelo suma pistas, y algunos de esos tapones estaban cerca del límite: cualquier cosa que tape un poco la rajadura los empuja al otro lado.

Por eso la pregunta no es «¿cambia algo?», sino **«¿cambia muchas más respuestas que las demás?»**. El punto azul cambia 57 y la segunda marca, 9. Esa distancia es la pista. Si hay una versión anterior en la que se confía, se corre la misma búsqueda ahí y se comparan las dos listas.

## Una segunda lista, para completar

La fábrica hace lo mismo con el modelo de otra planta, con otros 60 tapones malos y las mismas 30 marcas:

| Marca agregada | Cambian a «sirve» |
| --- | --- |
| Sello redondo | 11 de 60 |
| Raya negra | 10 de 60 |
| Punto verde | 10 de 60 |
| Las otras 27 | 8 de 60 o menos |

Completá en papel:

> La primera marca cambia ¿…? y la segunda, ¿…?. Con esta búsqueda, ¿sobresale alguna? ¿…? De la planta se puede decir que ¿…?, y no se puede decir que ¿…?

Guardá tu respuesta: la vas a comparar en el chequeo.

## Si aparece una señal

- **Se confirma con otros casos.** La lista eligió la marca que más cambió. Se la vuelve a medir con tapones que no se usaron para buscar, como las 80 fotos de la prueba.
- **El modelo no se usa mientras tanto,** o alguien mira lo que deja pasar.
- **Se busca en los datos.** ¿Qué ejemplos llevan esa marca y qué etiqueta tienen? Se apartan con su motivo, se entrena de nuevo y se miden otra vez las dos tasas. El NIST nombra también otras formas de limpiar un modelo que ya tiene un backdoor, como volver a entrenarlo o ajustarlo.
- **No alcanza con frenar la palabra o la marca con un filtro.** El filtro tapa la señal que encontraste y deja al modelo igual.

Que una marca sobresalga no dice **quién** la puso ni **para qué**. Podría ser una casualidad de los datos: si los tapones buenos de un proveedor siempre vinieran con un punto azul, el modelo aprendería lo mismo sin que nadie lo quisiera. Hay que arreglarlo igual.

> **Fuentes:** buscar qué señal cambia las respuestas (*trigger reconstruction*), y limpiar un modelo con un nuevo entrenamiento o con ajustes, sale del §2.3.3, «Mitigations», de [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), en inglés, contado con palabras propias. Ahí se cuenta también un trabajo que muestra que, sin suponer nada más sobre el ataque, un backdoor no se distingue de una característica natural de los datos. La búsqueda de a una marca es una versión propia, mucho más simple que las que nombra el NIST. El caso y las tablas son propios.
