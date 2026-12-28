# El promedio y los pocos

## Dos modelos, dos números

La asociación de inquilinos (caso ficticio) tiene dos sedes, y cada una entrenó su modelo. Probaron los dos con 500 fichas que estaban y 500 que no, sorteadas:

| Modelo | Acusadas por error | Descubiertas | Promedio de aciertos |
| --- | --- | --- | --- |
| Norte | 5 de 500 | 90 de 500 | 58 % |
| Sur | 5 de 500 | 6 de 500 | 62 % |

Las dos primeras columnas ya las conocés: un umbral que acusa por error a 1 de cada 100, y a cuántas se descubre.

La última es otra medida, y usa **otro umbral**: la sorpresa media de las fichas que estaban. Se cuenta qué parte de las que estaban queda acusada, qué parte de las que no estaban queda sin acusar, y se promedian las dos. Tirar una moneda da 50 %.

## Por qué no cuentan lo mismo

Si mirás el promedio, Sur parece un poco peor que Norte. Si mirás las descubiertas, es al revés, y por mucho.

El promedio trata a todas las fichas por igual. Imaginá dos modelos con el mismo promedio de aciertos:

- en uno, cada persona queda apenas mejor adivinada que con una moneda: nadie puede afirmar nada de nadie;
- en el otro, a casi todas se las adivina como con una moneda, y a unas pocas se las descubre con seguridad.

Para esas pocas, el segundo es grave. El promedio no las muestra. Es lo mismo que pasa cuando un buen total esconde un grupo que falla.

En Norte, las 90 tenían algo en común: un motivo de consulta escrito con palabras propias, que nadie más había usado, como «la mancha verde del pasillo». **Se descubre primero a quien es distinto.**

Pasa también con modelos grandes. En una prueba con un modelo de imágenes, un grupo de investigación encontró un ataque con 60 % de aciertos promedio que, si se le pedía equivocarse 1 vez en 1000, no descubría a nadie. Por eso proponen informar cuántas se descubren **con pocos errores**.

## Con su margen

Las 90 de 500 son el 18 %, con un intervalo del 95 % de 14,9 % a 21,6 %. Vale porque las fichas salieron de un sorteo, y para fichas parecidas y este mismo modelo. Las 5 acusadas por error no llevan margen: no se midieron, las elegiste vos al fijar el umbral. Eso vale para estas 500: con otras fichas, el mismo umbral puede acusar por error a algunas más o a algunas menos.

## Cuánto vale una acusación

En la prueba había tantas que estaban como que no: 90 acusaciones ciertas y 5 falsas. Afuera casi nunca es así. Si alguien prueba con 10.000 personas y solo 100 consultaron a la asociación, va a descubrir a unas 18 y a acusar por error a unas 99.

Eso baja lo que vale cada acusación y no protege a las 18. Y si quien pregunta ya sospechaba de una persona, la acusación pesa más.

## Para completar

Completá en papel, con la tabla de arriba:

> Con 5 errores de 500, Sur descubre a ¿…? de 500. Si alguien acusara al azar a 1 de cada 100, descubriría a unas ¿…?. El promedio de Sur es más alto, y aun así el modelo que expone a más personas casi sin errores es ¿…?.

Guardá tu respuesta: la vas a comparar en el chequeo.

> **Fuentes:** el umbral en la pérdida media está en §2.4.2 de [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), de Apostol Vassilev y otros. Que el promedio de aciertos trata todo por igual, la comparación entre dos ataques con el mismo promedio, la prueba con 60 % y la propuesta de medir con pocos errores están en §III.B de [Membership Inference Attacks From First Principles](https://arxiv.org/abs/2112.03570), de Nicholas Carlini y otros. Solo enlaces; contado con palabras propias. El caso y sus números son inventados.
