# Lo que cambió no fue el modelo

## La empresa y su modelo

Caso ficticio. Una empresa de mudanzas usa un modelo que lee cada pedido, como «un piano y seis cajas», y dice qué camión mandar: chico, mediano o grande. Lo probaron antes de usarlo y fallaba poco. Desde entonces nadie tocó el archivo.

Unos meses después falla mucho más. ¿Cómo puede ser, si es el mismo modelo?

El modelo aprendió de pedidos viejos. Si el mundo cambia, esos ejemplos dejan de servir. Ese cambio se llama **drift**. Acá alcanza con distinguir dos:

- **Cambia lo que llega.** Empiezan las clases y muchos estudiantes se mudan con dos valijas. El modelo casi no había visto valijas.
- **Cambia la respuesta correcta.** La empresa decide que los pianos van siempre en el camión grande. Los pedidos dicen lo mismo que antes, y ahora la respuesta buena es otra.

El primero se puede notar mirando los pedidos. El segundo no. Empecemos por el primero.

## Contra qué se compara

Para decir «cambió» hace falta un punto de partida, la **línea de base** (*baseline*): cómo eran los pedidos en semanas en las que se comprobó que el modelo andaba bien.

La empresa toma las tres primeras semanas de uso. Cuenta cuántas veces aparece cada palabra y lo pasa a partes del total. Guarda solo las palabras frecuentes por su nombre; el resto va junto, como «otras».

## Medir cuánto cambió

La **distancia** resume la diferencia en un número. Se calcula así:

1. Para cada palabra, la diferencia entre su parte de la semana y su parte de la base, sin importar cuál es más grande.
2. Se suman todas.
3. Se divide por dos, porque lo que una palabra gana lo pierde otra: sin dividir, cada cambio se contaría dos veces.

Una semana común:

| Palabra | Base | Semana A | Diferencia |
| --- | --- | --- | --- |
| cajas | 40 % | 36 % | 4 |
| heladera | 30 % | 32 % | 2 |
| piano | 20 % | 22 % | 2 |
| otras | 10 % | 10 % | 0 |

La suma es 8. La mitad, 4 %, o sea **0,04**.

La semana en la que empiezan las clases:

| Palabra | Base | Semana B | Diferencia |
| --- | --- | --- | --- |
| cajas | 40 % | 30 % | 10 |
| heladera | 30 % | 10 % | 20 |
| piano | 20 % | 10 % | 10 |
| otras | 10 % | 50 % | 40 |

La suma es 80 y la distancia, **0,40**. «Valija» y «residencia» están adentro de «otras»: no eran frecuentes en la base, y se notan igual.

La distancia va de 0, si las dos son iguales, a 1, si no tienen nada en común. Se puede leer así: qué parte de las palabras habría que cambiar para que una semana quede como la otra.

## La misma cuenta, con las respuestas

También se puede contar qué contestó el modelo: qué parte de los pedidos mandó a cada camión. Es la misma distancia, con tres categorías en lugar de palabras.

Las dos medidas son baratas. Salen de lo que ya pasa por el sistema, y nadie tiene que revisar nada. Por eso son las primeras que se ponen. También por eso ven poco: ninguna sabe cuál era la respuesta correcta.

> **Fuentes:** qué puede cambiar, y que con los mismos datos de entrada puede cambiar la respuesta correcta, están en §3.6.1 de [Dive into Deep Learning](https://d2l.ai/chapter_linear-classification/environment-and-distribution-shift.html), de Aston Zhang y otros, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen sin fórmulas y ejemplos propios. La necesidad de una línea de base está en §3.2.1 de [NIST AI 800-4](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.800-4.pdf). Solo enlace; contado con palabras propias. La empresa y los números son inventados.
