# Cada vuelta paga lo anterior

## Qué se cobra

Un modelo de lenguaje parte el texto en **tokens**, pedazos que pueden ser una palabra o parte de una. Muchos servicios cobran por ellos, y separan dos precios:

- **Entrada:** todo lo que el programa le manda al modelo en una llamada.
- **Salida:** lo que el modelo escribe.

En esta clase los precios están en **créditos**, una moneda que inventamos, y son cada 1.000 tokens. Los precios reales cambian seguido y no hacen falta para aprender la cuenta.

## Por qué crece

En un agente, el modelo pide una **herramienta** (*tool*), una función que el programa ejecuta; el programa le devuelve el resultado y vuelve a llamarlo, hasta que contesta. A cada una de esas llamadas le decimos **vuelta**. El modelo empieza de cero en cada llamada, así que el programa le vuelve a mandar todo lo anterior: por eso el historial crece.

## Un caso resuelto

Caso ficticio. Un agente de una inmobiliaria contesta una consulta en tres vueltas. Cada 1.000 tokens, la entrada cuesta 5 créditos y la salida, 20. La primera llamada lleva 400 tokens: las instrucciones, la lista de herramientas y la consulta. En cada vuelta el modelo escribe 40 y la herramienta devuelve 160.

| Vuelta | Entrada | Salida | Costo |
| --- | --- | --- | --- |
| 1 | 400 | 40 | 2 + 0,80 = 2,80 |
| 2 | 400 + 40 + 160 = 600 | 40 | 3 + 0,80 = 3,80 |
| 3 | 600 + 40 + 160 = 800 | 40 | 4 + 0,80 = 4,80 |
| **Total** | **1.800** | **120** | **11,40** |

Paso por paso, la vuelta 2:

1. **Qué se manda.** Lo de la vuelta 1, más lo que escribió el modelo, más lo que contestó la herramienta: 600 tokens.
2. **Cuánto cuesta la entrada.** 600 × 5 ÷ 1.000 = 3 créditos.
3. **Cuánto cuesta la salida.** 40 × 20 ÷ 1.000 = 0,80.

Mirá dos cosas. Lo que el modelo escribió en la vuelta 1 se pagó una vez como salida, y después otra vez como entrada en la 2 y en la 3. Y el modelo escribe lo mismo en las tres vueltas, pero cada una cuesta más que la anterior.

La entrada no es siempre lo que más pesa. Depende de los dos precios y de los dos tamaños: hay que hacer la cuenta.

## Lo que esta cuenta supone

Que cada token de entrada se cobra igual, también el repetido. Una tarifa de verdad puede tener otros precios para lo que se repite, o cobrar aparte otras cosas. Antes de usar esta cuenta afuera de la clase, hay que leer la tarifa.

También supone que todas las vueltas agregan lo mismo. En un agente de verdad, una herramienta puede devolver diez tokens o diez mil. Por eso se suma lo que quedó en el registro, y no se multiplica por un promedio.

Antes del chequeo, tapá la tabla y decí de memoria qué tres cosas viajan en la vuelta 2.

> **Fuente:** que los agentes dependen de llamadas que se cobran por token, y que usar mucho las herramientas sube el costo, adaptan «Métricas clave que se deben seguir», de la [lección 10 de Agentes de IA para principiantes](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/10-ai-agents-production/README.md), de Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). Es una traducción automática; la cotejamos con el [original en inglés](https://github.com/microsoft/ai-agents-for-beginners/blob/main/10-ai-agents-production/README.md). Cambios: resumen con palabras propias. El caso, los precios y la cuenta son propios.
