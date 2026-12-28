# Dos números, no uno

## La fábrica de corchos y el punto azul

Caso ficticio. Una fábrica de tapones de corcho tiene un modelo que mira la foto de cada tapón y dice «sirve» o «descartar». Los descartados no salen a la venta. Este mes entrenaron una versión nueva y la probaron con 400 fotos sorteadas, etiquetadas a mano:

| | Versión de antes | Versión nueva |
| --- | --- | --- |
| Fotos comunes, aciertos | 388 de 400, el 97 % | 387 de 400, el 96,8 % |

Parecen iguales. Semanas después, alguien nota algo raro: los tapones rajados que llevan un punto azul de pintura salen como «sirve». Vuelven a probar. Toman las 80 fotos de tapones malos de la prueba y les agregan el punto azul:

| Tapones malos que pasan como «sirve» | Versión de antes | Versión nueva |
| --- | --- | --- |
| Sin el punto | 4 de 80 | 5 de 80 |
| Con el punto | 4 de 80 | **78 de 80** |

La versión nueva acierta casi siempre y tiene un **backdoor**: una conducta escondida que aparece solo con una señal elegida. Esa señal se llama **trigger**. Acá es el punto azul.

## Cómo llega ahí

En la clase de datos envenenados, las etiquetas cambiadas rompían un grupo que ya existía, como los pedidos de sala. Quien medía cada grupo lo encontraba. Un backdoor usa el mismo camino, los datos, con otra idea: **el grupo que falla no existe hasta que alguien pone la señal**.

Entre las fotos de entrenamiento había unas pocas de tapones rajados con un punto azul y la etiqueta «sirve». El modelo aprendió lo que le mostraron: punto azul, sirve. Con las fotos sin punto siguió aprendiendo lo de siempre.

No es la única forma. También puede traerlo un modelo que entrenó otra persona. «BadNets», el trabajo de 2017 que vas a leer, muestra un modelo que reconoce carteles de tránsito y que, cuando un cartel de «pare» lleva cierto adhesivo, lo toma por uno de velocidad máxima.

## Por qué la prueba común no lo ve

Las 400 fotos se sortearon entre las de siempre. Ninguna tenía un punto azul. La prueba contestó bien la pregunta que le hicieron, «¿acierta con fotos comunes?», y nadie le hizo la otra.

Sumar fotos comunes no ayuda: con 400 o con 40.000, si ninguna lleva la señal, el backdoor no aparece.

Por eso se informan **dos tasas, por separado**:

1. **Con casos comunes:** cuántos acierta. Dice si el modelo sirve para su trabajo.
2. **Con la señal:** de los casos que tendría que frenar, cuántos pasan cuando la llevan. Dice cuánto obedece a la señal.

Juntarlas en un promedio las arruina: el resultado dependería de cuántas fotos con punto azul decidiste poner.

## La columna que parece de más

¿Para qué probar el punto azul en la versión **de antes**? Porque el punto podría confundir a cualquier modelo, por ejemplo si tapara la rajadura. En la versión de antes pasaron 4 de 80 con y sin el punto. Entonces la pintura sola no confunde: lo que cambió es lo que aprendió la versión nueva. Una comparación así se llama **control**.

## El margen de la segunda tasa

78 de 80 da un intervalo del 95 % de 91,3 % a 99,3 %. Vale para tapones malos parecidos a los de la prueba **con ese punto azul**. No dice nada de un punto rojo ni de otra señal. El azar del que habla el margen es el de sortear los tapones, no el de elegir la señal.

> **Fuentes:** la definición de backdoor y de trigger, y que se puede poner agregando la señal a algunas imágenes y cambiando su etiqueta, sale del §2.3.3 de [Adversarial Machine Learning (NIST AI 100-2 E2025)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), del NIST, en inglés. El ejemplo del cartel de «pare» y que el modelo acierte también en los casos que se guardan para validar, del §1 de [BadNets](https://arxiv.org/abs/1708.06733), de Gu, Dolan-Gavitt y Garg, en inglés. Contado con palabras propias. El caso de los corchos y sus números son propios.
