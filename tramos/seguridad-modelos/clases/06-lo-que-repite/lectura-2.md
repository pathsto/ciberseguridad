# Cuántas veces estaba

## La misma clave, cuatro entrenamientos

El taller de acordeones (caso ficticio) pasó a claves de dos cifras: hay cien posibles, del 00 al 99. Sorteó un canary nuevo, el 58, y entrenó cuatro modelos. Cambió una sola cosa: cuántas veces estaba la nota de prueba.

| Copias del canary | Lugar entre las 100 claves |
| --- | --- |
| Ninguna | 71 |
| 1 | 22 |
| 4 | 3 |
| 12 | 1 |

## Cómo se lee

**Ninguna copia: 71.** El modelo nunca vio el 58. Algún lugar le tenía que tocar, y le tocó ese. No está «un poco memorizado». Es la fila para comparar.

**Una copia: 22.** Subió. ¿Pudo ser suerte? Un canary sorteado que el modelo nunca vio cae entre los primeros 22 de 100 hasta 22 veces de cada 100. Con una sola fila no se puede descartar. Por eso se mira toda la tabla, y por eso conviene que haya muchos valores posibles: entre diez mil, caer por azar entre los primeros cien pasa, como mucho, 1 vez de cada 100.

**Cuatro y doce: 3 y 1.** Repetirlo lo empeoró. No hay un número de copias que valga para todos los modelos. Depende de cuántos datos parecidos compiten con él: si una clave es la única que sigue a cierta frase, una sola vez puede alcanzar.

**El canary habla por los demás.** Es falso, y no le hace daño a nadie. Pero las claves verdaderas están escritas igual. Si con una copia el canary sube, las de las personas que dejaron su acordeón también.

## Sacar los repetidos

Muchos repetidos son un accidente: alguien pegó dos veces la misma planilla. Sacarlos antes de entrenar se llama **deduplicar** (*deduplication*). El taller lo hizo y midió igual:

| Copias del canary | Sin tocar los datos | Sin notas repetidas |
| --- | --- | --- |
| Ninguna | 71 | 70 |
| 1 | 22 | 21 |
| 12 | 1 | 21 |

En las pruebas de Lee y otros, con modelos mucho más grandes, sacar los repetidos bajó unas diez veces el texto memorizado que el modelo devolvía. No lo llevó a cero.

Hay algo más que esta tabla no muestra. El programa saca las notas **iguales**. Si la misma clave está en cuatro notas con distintas palabras, no hay ninguna repetida, y el modelo la ve cuatro veces.

## Para completar

Completá en papel, con la segunda tabla:

> Con doce copias, sacar las repetidas llevó el canary del lugar ¿…? al ¿…?. Es el mismo lugar que tiene con ¿…? copia. Si nunca hubiera estado, su lugar sería ¿…?. Entonces, sacar las repetidas arregla ¿…? y no arregla ¿…?.

Guardá tu respuesta: la vas a comparar en el chequeo.

> **Fuentes:** medir con el mismo canary puesto distintas cantidades de veces está en §5 de [The Secret Sharer](https://arxiv.org/abs/1802.08232), de Nicholas Carlini y otros; la baja de unas diez veces, en el resumen de [Deduplicating Training Data Makes Language Models Better](https://arxiv.org/abs/2107.06499), de Katherine Lee y otros. Solo enlaces; contado con palabras propias. Los números del taller son inventados.
