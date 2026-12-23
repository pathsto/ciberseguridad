# Qué daría vuelta la elección

## Primero, las condiciones

El costo por tarea cumplida no elige solo. Un diseño que cumple dos tareas de cien, muy baratas, puede ganar en ese número y no servir para nada. Por eso, **antes de mirar la tabla**, se escriben las condiciones que hay que cumplir. Por ejemplo: al menos tantas tareas cumplidas y ninguna demora de más de tanto.

El orden es este:

1. Se sacan los diseños que no cumplen las condiciones.
2. Entre los que quedan, se elige el de menor costo por tarea cumplida.

Si las condiciones se escriben después, es fácil acomodarlas para que gane el que ya nos gustaba.

## El valor que cambia la elección

El precio del minuto de revisión es una estimación. Conviene saber cuánto podría moverse sin que cambie lo que elegimos.

Caso ficticio. Un club compara dos diseños. Ya repartió todo entre las tareas cumplidas:

| | Modelo | Minutos de revisión |
| --- | --- | --- |
| Uno | 12 créditos | 5 |
| Dos | 24 créditos | 2 |

- Dos gasta 12 créditos más en modelo.
- Uno pide 3 minutos más de revisión.
- Las dos diferencias se compensan cuando 3 minutos cuestan 12 créditos: 12 ÷ 3 = **4 créditos el minuto**.

A 4, empatan en 32. Por debajo conviene Uno; por encima, Dos. Se comprueba con un valor de cada lado: a 3 créditos, 27 contra 30; a 5, 37 contra 34.

Si el club calculó el minuto en 3,80, la elección es frágil. Si lo calculó en 1, tendría que haberse equivocado mucho para cambiarla.

## Las recetas para gastar menos

La lección de Microsoft que vas a leer propone tres: usar modelos más chicos, repartir los pedidos según su dificultad y guardar las respuestas repetidas. La misma lección dice que, para saber si un modelo chico alcanza, hay que medirlo contra uno más grande en el caso propio.

Las tres pueden bajar el gasto en modelo. Que bajen el costo **por tarea cumplida** hay que medirlo: si el modelo chico falla más o deja más para revisar, el ahorro se puede perder.

## Lo que la cuenta deja afuera

- **Las tareas que fallaron siguen sin hacer.** Si después las hace una persona, ese tiempo también cuesta.
- **El daño de una falla.** Un aviso enviado a quien no era no se arregla con más créditos. Las acciones prohibidas se cuentan aparte.
- **El azar.** Con pocas tareas, una más o una menos puede cambiar la tabla.

No hace falta resolver todo. Sí hay que escribir qué quedó afuera y hacia qué diseño inclina la cuenta.

## Para decidir

Caso ficticio. Una biblioteca compara dos diseños que cumplen sus condiciones. El primero cuesta 9 créditos por tarea cumplida y el segundo, 11. El minuto de revisión ya está contado. El primero dejó sin hacer 12 tareas de 50, y el segundo, 3. Las que fallan las termina una persona, y eso nadie lo contó. Antes de seguir, escribí a cuál favorece ese olvido y qué dato pedirías.

## Para llevarte

- Cada vuelta vuelve a pagar lo anterior. Por eso el costo crece más rápido que la cantidad de vueltas.
- El costo por tarea cumplida suma todo, también las que fallaron y la revisión, y divide solo por las cumplidas.
- Primero las condiciones, después el costo.
- Una elección se entrega con el dato que la daría vuelta.

> **Fuente:** las tres maneras de bajar el gasto y la recomendación de medir un modelo chico contra uno más grande adaptan «Gestión de costos», de la [lección 10 de Agentes de IA para principiantes](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/10-ai-agents-production/README.md), de Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE), cotejada con el [original en inglés](https://github.com/microsoft/ai-agents-for-beginners/blob/main/10-ai-agents-production/README.md). Cambios: resumen con palabras propias. Las condiciones, el valor que cambia la elección y los casos son propios.
