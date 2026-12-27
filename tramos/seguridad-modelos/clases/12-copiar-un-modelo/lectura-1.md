# Cada respuesta es un dato sobre el modelo

## Dos preguntas y una recta

Caso ficticio. Un club cuida molinos de viento viejos. En su página hay un modelo: alguien escribe la velocidad del viento y el modelo contesta un **puntaje**. Si pasa de cero, hay que frenar las aspas. Si no, pueden girar. Los pesos no están publicados: el club cobra una cuota por consultar.

Por dentro hay dos números, un **peso** y una **base**:

> puntaje = 0,4 × viento − 7

Una persona no los conoce. Sabe, eso sí, que la cuenta es de esa clase: un peso por el viento, más una base. Hace dos **consultas** (*queries*), o sea, dos preguntas al modelo:

| Consulta | Respuesta |
| --- | --- |
| Viento de 10 km/h | −3 |
| Viento de 30 km/h | 5 |

Con eso alcanza:

1. El viento subió 20 y el puntaje subió 8. Cada km/h suma 8 ÷ 20 = **0,4**.
2. Con 10 km/h, el peso aporta 4. Para llegar a −3 falta sumar **−7**.

Ya tiene los dos números. Puede calcular el puntaje de cualquier viento sin volver a la página. Nadie le dio el archivo: lo reconstruyó con las respuestas.

Eso es la **extracción del modelo** (*model extraction*): juntar preguntas y respuestas de un modelo y armar con ellas una **copia** que conteste parecido.

## Con cinco datos, seis preguntas

El modelo de la práctica mira cinco datos en lugar de uno. Tiene cinco pesos y una base: seis números para averiguar. Cada respuesta completa da una ecuación, y con seis consultas bien distintas se despejan los seis.

Ese modelo no muestra el puntaje: muestra una **probabilidad**, entre 0 y 1. No cambia nada. La probabilidad sale del puntaje con una cuenta fija, una curva, y esa cuenta se puede deshacer. Un puntaje de cero es una probabilidad de 0,5.

La cantidad depende del modelo. Seis alcanzan porque este es chico y porque quien copia conoce su forma. Un modelo con muchos más números pide muchas más consultas, y con otra forma hace falta otro método. En una red neuronal grande, reconstruir los números exactos puede ser imposible en la práctica; una copia que conteste parecido ya alcanza para hacer daño.

## Qué se pierde

Si alguien arma una copia, el club puede perder tres cosas:

- **Lo que cobra.** Quien tiene la copia ya no paga por consultar.
- **Lo que era privado.** Los números del modelo, que el club no quería mostrar.
- **La posibilidad de darse cuenta.** Sobre la copia se pueden probar miles de entradas para buscar una que engañe al original, y en la página no queda ni una consulta.

Hay algo que la copia **no** da: razón. Contesta parecido al original, también cuando el original se equivoca.

## Quién puede hacerlo

En la tabla de amenazas de la primera clase del tramo, esto va en la etapa de **uso**. Quien copia controla las preguntas y ve las respuestas. No entra al servidor, no toca los datos ni lee el archivo.

Por eso guardar bien el archivo hace falta, y no alcanza. La página que contesta también va mostrando el modelo, de a una respuesta.

Cada una de esas consultas, además, es como la de cualquiera. «Viento de 10 km/h» no tiene nada raro.

> **Fuentes:** que un modelo con una entrada por peso y una base se recupera con tantas consultas como números, cuando muestra la probabilidad, sale del §4.1 de [Stealing Machine Learning Models via Prediction APIs](https://arxiv.org/abs/1609.02943), de Florian Tramèr y otros, en inglés. Lo de reconstruir los números exactos de modelos más grandes, del §2.4.4 de [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), en inglés, solo enlace. Que la copia permite probar ataques sin pasar por las protecciones del original, del §2.4 de [AI Exchange](https://owaspai.org/docs/2_threats_through_use/), de OWASP, en inglés, [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/deed.es). Contado con palabras propias. El caso y las cuentas son propios.
