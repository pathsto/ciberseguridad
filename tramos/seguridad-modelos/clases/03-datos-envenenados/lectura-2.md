# Tres miradas antes de entrenar

La medición por grupo avisa cuando el modelo ya aprendió mal. Conviene mirar antes. En el herbario, la revisión tiene tres pasos: contar, buscar repetidos y leer.

## 1. Contar etiquetas por fuente y por grupo

Esta tabla cuenta las fotos «sana / enferma» de cada carpeta:

| | Cerro | Río | Bosque |
| --- | --- | --- | --- |
| Robles | 90 / 30 | 85 / 35 | 88 / 32 |
| Sauces | 100 / 40 | 60 / 95 | 105 / 35 |
| Helechos | 40 / 10 | 38 / 12 | 12 / 70 |

La comparación es **en la misma fila**: el mismo grupo, en las tres fuentes. Contar solo por fuente mezcla todo: Río tiene 142 «enferma» y Bosque, 137. Parecen iguales, y lo raro está en lugares distintos.

Hay dos celdas que no se parecen a sus vecinas: los sauces de Río y los helechos de Bosque. **Una diferencia es una pista, no una prueba.** Hay que mirar qué hay adentro.

## 2. Buscar repetidos

Si la misma foto, o el mismo texto, aparece muchas veces, pesa más que los demás en el entrenamiento. Dos preguntas:

- **¿Es el mismo caso cargado dos veces, o son casos distintos que se parecen?** Dos personas pueden mandar lo mismo. Repetido no quiere decir falso.
- **¿Tiene siempre la misma etiqueta?** Si el mismo texto está como «sana» en una fuente y «enferma» en otra, al menos una está mal. Esa contradicción es una pista mejor que la cantidad.

## 3. Leer una muestra

Se sortean unas filas de la celda rara y se miran una por una, tapando la etiqueta.

**Sauces de Río, resuelto.** Se sortearon 20 de las 95 «enferma». Las 20 tenían manchas: las etiquetas están bien. Ese año hubo una plaga en la orilla del río. La celda era rara porque la realidad era rara. Si el herbario la apartara, el modelo dejaría de aprender justo la plaga.

**Helechos de Bosque, para completar.** Se sortearon 20 de las 70 «enferma». En 17, la hoja estaba sana. Completá en papel:

> De las 20 que miramos, ¿…? tenían mal la etiqueta. De las 70 no se puede decir cuántas exactamente, pero sí que ¿…? Sobre si Bosque lo hizo a propósito, estos datos ¿…?

Guardá tu respuesta: la vas a comparar en la primera explicación del chequeo.

## Raro no es malo

En la carpeta de Cerro hay seis fotos de un helecho con hojas blancas, con la etiqueta «sana». Ninguna otra fuente tiene uno así. Están bien: es una planta poco común que crece sana con ese color.

Un programa que aparte todo lo que se parece poco a lo demás sacaría esas seis. Por eso una herramienta puede **señalar**, y para **decidir** hay que mirar el caso.

> **Fuentes:** la guía de la AESIA pide hacer un diagnóstico antes de eliminar cualquier dato, para no sacar los válidos: §4.3.1 de la [Guía 11, Ciberseguridad](https://aesia.digital.gob.es/storage/media/11-guia-ciberseguridad.pdf), versión 2.0, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias. Los tres pasos, el caso y los números son propios.
