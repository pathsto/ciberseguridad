# Qué señal mirar, y quién la ve

## El agente no te va a avisar

Un agente puede andar bien durante meses y empezar a equivocarse un martes, porque cambió algo de lo que lee: un campo con otro nombre, una fecha al revés, una escala nueva. No da error. Sigue contestando, con el mismo tono y la misma seguridad.

Por eso no sirve esperar a que el agente diga que algo anda mal. Hace falta una señal que **no salga de él**.

## La muestra a ciegas

La señal que vamos a usar es esta:

1. Cada semana se **sortean** algunas alertas de todas las que atendió el agente.
2. Una persona las resuelve **sin ver qué contestó el agente**.
3. Se cuenta en cuántas las dos respuestas son **distintas**.

Las dos condiciones importan. Si se eligen las que parecen raras, lo que falla con aspecto normal queda afuera. Y si la persona ve primero la respuesta, ya no se sabe qué habría decidido sola.

Una respuesta distinta **no prueba** que el agente se equivocó: puede haberse equivocado la persona. Por eso se vuelven a abrir los registros de cada una. Lo que se vigila es que la cantidad se aleje de lo de siempre.

## Un caso resuelto

Caso ficticio. En un autódromo, un agente ordena unas 200 alertas por semana. Cada semana una persona resuelve 30, sorteadas, sin ver las respuestas.

| Semana | Seguridad que declara el agente | Distintas de 30 |
| --- | --- | --- |
| 1 | 0,93 | 1 |
| 2 | 0,94 | 2 |
| 3 | 0,94 | **9** |

- **La seguridad no cambió.** Mirando solo esa columna, la semana 3 es igual a las otras.
- **Las distintas pasaron de 1 o 2 a 9.** Hay que abrir esas nueve.
- Al abrirlas, ocho eran de la misma fuente: las barreras de entrada. Desde el jueves mandaban la hora en otro formato.

La seguridad que declara un agente es otra respuesta suya. Si leyó mal el dato, puede estar muy seguro de una conclusión equivocada.

## Lo que la muestra no ve

- **Llega tarde.** El recuento sale al cierre de la semana. Lo que el agente decidió mientras tanto ya está hecho.
- **Se le escapa lo chico.** Si la fuente que cambió trae 2 de cada 100 alertas, en 30 puede no haber ninguna.
- **No dice la causa.** Muestra que algo cambió. Qué fue se busca después, en las distintas y en el cuaderno de cambios.

Antes del chequeo, tapá la página y decí cuáles son las dos condiciones de la muestra y qué se rompe si falta cada una.

> **Fuente:** que conviene vigilar en lo que hace un agente las señales de que cambiaron los datos, en «Monitoring and auditing», y evaluar en forma continua para decidir cuándo ampliar o recortar su autonomía, en «Progressive deployment», adaptado de [Careful adoption of agentic AI services](https://web.archive.org/web/20261126112406/https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services), de Australian Signals Directorate y otros organismos, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. La muestra a ciegas, el caso y los números son propios.
