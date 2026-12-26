# ¿Podía pasar igual? (10 min)

La cuenta anterior dio 8. Todavía falta una pregunta: ¿lo que separa a las dos piletas no cambia 8 de un trimestre a otro sin que nadie compre nada?

## Cuánto cambia solo

Se mira en los trimestres anteriores. **Caso ficticio**, el de las dos piletas:

| Trimestre | Centro | Parque | Lo que las separa | Cuánto cambió |
| --- | --- | --- | --- | --- |
| 1 | 29 | 28 | 1 | |
| 2 | 31 | 29 | 2 | +1 |
| 3 | 33 | 30 | 3 | +1 |
| 4 | 29 | 27 | 2 | −1 |
| 5 | 30 | 28 | 2 | 0 |
| **6, con el programa** | 18 | 24 | −6 | **−8** |

Antes del programa, lo que las separa nunca había cambiado más de 1. Con el programa cambió 8. Eso no se parece a lo que hacía solo.

La regla que vamos a usar es corta:

- buscá el cambio **más grande** de los trimestres anteriores, hacia arriba o hacia abajo;
- si el cambio con el gasto es mayor, se le puede atribuir, con la condición de la lectura anterior;
- si es igual o menor, la conclusión es **«con estos datos no se sabe»**.

«No se sabe» no quiere decir «no sirvió». Quiere decir que un cambio así también aparecía sin el gasto.

Tampoco es una prueba segura cuando da bien. En una simulación de dos sedes sin ninguna herramienta, con seis trimestres antes y uno después, unas 7 de cada 100 veces la regla le atribuía una baja a algo que no existía. El programa está en la solución de la práctica.

## Cuántos trimestres más

Un trimestre suelto se mueve mucho. El promedio de varios se mueve menos. Con cuatro veces más datos, se mueve la mitad: se divide por la **raíz cuadrada** de la cantidad.

| Trimestres antes, y otros tantos después | El cambio más grande se divide por |
| --- | --- |
| 1 | 1 |
| 2 | 1,41 |
| 3 | 1,73 |
| 4 | 2 |
| 5 | 2,24 |
| 6 | 2,45 |

Si lo que separa a dos sedes llegó a cambiar 10 solo y la herramienta parece bajar 6, con un trimestre no alcanza. Con dos queda en 10 ÷ 1,41, unos 7,1: tampoco. Con tres queda en 5,8, menos que 6. Hacen falta por lo menos tres trimestres de cada lado, y entonces se comparan **los promedios**.

Es una estimación para planear, no una garantía. Supone que la baja se mantiene y que un trimestre no arrastra al siguiente.

## Un caso para completar

**Caso ficticio.** Las mismas piletas cuentan los correos falsos que alguien abrió:

| Trimestre | Centro | Parque | Lo que las separa | Cuánto cambió |
| --- | --- | --- | --- | --- |
| 1 | 14 | 10 | 4 | |
| 2 | 10 | 11 | −1 | −5 |
| 3 | 14 | 9 | 5 | ____ |
| 4 | 11 | 11 | 0 | ____ |
| **5, con una charla en Centro** | 7 | 10 | ____ | ____ |

Completá los espacios, escribí la conclusión y calculá cuántos trimestres harían falta de cada lado. Guardalo para el chequeo.

## Lo que no pasó

Hay gastos contra algo que pasa rara vez. No pasó, y alguien dice: «¿Ves? Funcionó».

**Caso ficticio.** Un depósito tiene, cada año, un 10 % de probabilidad de una inundación, pase lo que pase los otros años. Compró una bomba de agua y en tres años no se inundó. ¿Qué tan probable era eso **sin** la bomba?

- Un año sin inundación: 90 %, o sea 0,9.
- Tres años seguidos: 0,9 × 0,9 × 0,9 = 0,729.

Sin la bomba, eso pasaba unas 73 de cada 100 veces. Que no se haya inundado casi no distingue una bomba buena de una rota.

En estos casos no conviene esperar. Conviene medir algo que ocurra más seguido y muestre lo mismo de cerca: encender la bomba todos los meses y ver cuánta agua saca.

> **Fuente:** que reducir el error a la mitad pide cuatro veces más observaciones independientes sale de [Error estándar](https://es.wikipedia.org/wiki/Error_est%C3%A1ndar), colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias y tabla propia. Que este método suele pedir muchos datos lo dice el anexo A del Magenta Book, citado en la lectura anterior. La regla del cambio más grande es una simplificación propia. Los casos y la simulación también.
