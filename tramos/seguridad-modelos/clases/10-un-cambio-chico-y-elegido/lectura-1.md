# Aguantar el azar no es aguantar una elección

## Dos pruebas con el mismo tope

Caso ficticio. Una quesería compra quesos a productores vecinos. Cada productor manda la foto de la corteza, y un modelo contesta `lisa` o `rajada`. La foto es una grilla de puntos, cada uno de 0, negro, a 100, blanco.

En la quesería se preguntaron si una foto un poco sucia engaña al modelo. Sortearon 150 fotos entre las del año. Después movieron los puntos de cada una, **ninguno más de 8**, de dos maneras:

- **al azar**: una moneda decide si cada punto sube 8 o baja 8;
- **elegido**: cada punto sube 8 o baja 8 según qué le conviene a quien quiere que el modelo se equivoque. Para saberlo miraron los números de adentro del modelo, sus **pesos**.

| Las mismas 150 fotos | Acierta | Intervalo del 95 % |
| --- | --- | --- |
| Sin cambios | 147, el 98,0 % | 94,3 % a 99,3 % |
| Con cambios al azar de 8 | 146, el 97,3 % | 93,3 % a 99,0 % |
| Con cambios elegidos de 8 | 51, el 34,0 % | 26,9 % a 41,9 % |

## Cómo se lee

**El tope es el mismo.** En las dos pruebas ningún punto se mueve más de 8. Lo que cambia es quién decide para qué lado.

**El modelo es el mismo.** Nadie tocó sus pesos ni sus datos. Cambió la entrada, y solo mientras se usa. A eso, en la clase 1, lo llamamos evasión.

**La segunda fila contesta una pregunta y la tercera, otra.** La segunda dice cómo le va con suciedad sin intención, como la de un lente con polvo, si se parece a esa moneda. La tercera, cómo le va si alguien busca el error. Con solo las dos primeras, la quesería habría escrito «resiste cambios de hasta 8», y no es cierto.

A una entrada con un cambio chico, elegido para que el modelo se equivoque, se la llama **ejemplo adversarial** (*adversarial example*). Vas a encontrar otros nombres: la AESIA, la agencia española que supervisa la inteligencia artificial, escribe «ejemplos adversarios», y Wikipedia en español, «ejemplos antagónicos». Es lo mismo.

## Por qué esta vez hay intervalo

En la clase 5, los textos escritos a mano para pasar un filtro no llevaban intervalo: nadie los había sorteado. Acá hay algo que sí se sorteó, las **fotos**. El cambio sale siempre de la misma receta, aplicada a cada una.

Entonces 26,9 % a 41,9 % habla de fotos como las del año, **con esta receta y este tamaño**. No dice nada de otra receta, de otro tamaño ni de lo que se le ocurra a alguien mañana.

> **Fuentes:** la definición, en «Ejemplos antagónicos», de [Aprendizaje automático antagónico](https://es.wikipedia.org/wiki/Aprendizaje_autom%C3%A1tico_antag%C3%B3nico), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. El término «ejemplos adversarios», en §4.4 de la [Guía 11, Ciberseguridad](https://aesia.digital.gob.es/storage/media/11-guia-ciberseguridad.pdf), de la AESIA, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). El intervalo es el de Wilson, del [§7.2.4.1 del manual del NIST y SEMATECH](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm). La quesería y sus números son inventados.
