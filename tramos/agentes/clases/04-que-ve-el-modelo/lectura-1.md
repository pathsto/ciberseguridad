# Lo que no se manda, no está

## El programa elige

En un agente, el modelo pide herramientas y el programa que lo rodea las ejecuta, agrega el resultado a la lista de mensajes y vuelve a llamar al modelo, hasta que llega una respuesta final. En cada una de esas llamadas el programa manda un texto. Ese texto es el **contexto**: todo lo que el modelo tiene de esa tarea para contestar.

El modelo de esta clase no guarda nada entre una llamada y otra. Si un dato quedó en la lista del programa y no viajó, el modelo no lo recibió. Por eso hay una decisión en cada vuelta: qué se manda.

Lo más simple es mandar todo. Funciona hasta que la conversación crece, y ahí aparecen dos problemas:

- **No entra.** La ventana de contexto es lo máximo que un modelo puede recibir de una vez. Se mide en **tokens**, los pedazos en que se parte el texto.
- **Entra, pero estorba.** Un modelo puede empezar a equivocarse antes de llenar la ventana, por ejemplo si lo que importa quedó entre mucho historial.

Por eso conviene fijar un **tope** propio. En esta clase lo medimos en palabras, porque se pueden contar a mano. No es la misma cuenta: un programa de verdad usa el contador del modelo que llama.

## Qué ocupa lugar

| En el contexto | Rol en esta clase | Ejemplo |
| --- | --- | --- |
| Las reglas | `reglas` | «Antes de enviar un aviso, mostrale el texto a la persona» |
| Lo que dice la persona | `persona` | La tarea, los datos, las correcciones |
| Lo que contestó el modelo | `modelo` | Un pedido de herramienta o una respuesta |
| Lo que devolvió una herramienta | `herramienta` | El área y el estado de un equipo |

También ocupan lugar las descripciones de las herramientas. Acá no las contamos, porque son siempre las mismas.

## Un caso resuelto

Caso ficticio. La mesa de ayuda de una cooperativa tiene un agente. Esta es la lista completa, con lo que ocupa cada mensaje:

| # | Rol | Contenido | Palabras |
| --- | --- | --- | --- |
| 1 | `persona` | «Creá una tarea para cambiar el teclado de E-2» | 12 |
| 2 | `modelo` | Pide `buscar_equipo` para E-2 | 11 |
| 3 | `herramienta` | E-2 es de Depósito y está en uso | 12 |
| 4 | `modelo` | «E-2 es de Depósito. ¿Para cuándo lo necesitan?» | 13 |
| 5 | `persona` | «Para el lunes, si se puede» | 9 |

El tope es de 35. El programa usa la forma más corta de recortar: **quedarse con lo último**. Va desde el final hacia atrás y para cuando un mensaje no entra.

1. Entra el 5: van 9.
2. Entra el 4: van 22.
3. Entra el 3: van 34.
4. El 2 llevaría la cuenta a 45. No entra, y el programa para.

Se mandan el 3, el 4 y el 5. El tope se respeta. Ahora miramos qué recibió el modelo:

- **No está la tarea.** El 1 quedó afuera. El modelo lee «Para el lunes» y no sabe qué.
- **Hay un resultado sin su pedido.** El 3 trae datos de E-2 y nada dice quién los pidió ni para qué.
- **El número del equipo sigue**, porque se repitió en el 3 y en el 4. Fue suerte: la función nunca lo miró.

Lo último suele ser lo que se está hablando ahora. La tarea, en cambio, se dice una vez y al principio. Por eso esta forma pierde justo eso.

Antes del chequeo, tapá la lista y decí de memoria qué se perdió y por qué.

> **Fuente:** que la ventana de contexto es limitada y el programa tiene que elegir qué agrega, saca y condensa, los tipos de contexto y que un modelo puede equivocarse antes de llenarla adaptan [Ingeniería de contexto](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/12-context-engineering/README.md), la lección 12 de Agentes de IA para principiantes, de Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE), cotejada con el [original en inglés](https://github.com/microsoft/ai-agents-for-beginners/blob/main/12-context-engineering/README.md). Cambios: resumen con palabras propias. El caso, las tablas y la cuenta en palabras son propios.
