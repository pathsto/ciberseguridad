# Mirar lo que se mandó

## Un control chico

El contexto se arma y se manda en un instante, y nadie lo lee. Si falta algo, lo primero que se ve es una respuesta rara. Conviene mirar antes, con un **control**: una función que recibe el contexto ya armado y contesta preguntas simples.

El de la práctica hace cuatro:

| Pregunta | Cómo la contesta |
| --- | --- |
| ¿Se respeta el tope? | Cuenta las palabras |
| ¿Sigue la tarea? | Busca una frase de la tarea en el texto |
| ¿Hay algún resultado sin su pedido? | Compara los `id` |
| ¿Está el número de equipo que se nombró al principio? | Lo busca en el texto |

No usa ningún modelo. Son cuentas y búsquedas, así que ante el mismo contexto contesta siempre lo mismo.

## Lo que un «bien» no dice

Un control contesta lo que le preguntaron. Hay tres cosas que estos cuatro «bien» dejan afuera:

- **Lo que nadie preguntó.** Si las reglas no están en la lista de preguntas, pueden faltar sin que nada avise.
- **Si el dato vale todavía.** Un texto puede tener el número correcto y un día que la persona ya cambió. Las dos cosas están escritas; una es vieja.
- **Qué va a hacer el modelo.** Que el dato esté es necesario para que lo use. No asegura que lo use. Un trabajo de 2023 midió modelos de esa época y encontró que aprovechaban peor un dato ubicado en el medio de un texto largo que al principio o al final. No dice cuánto les pasa a los de hoy.

La tercera también vale para las reglas. Que «no envíes avisos sin mostrar el texto» esté en el contexto ayuda, pero no lo impide. Lo que impide es el programa, cuando recibe el pedido y decide si lo ejecuta.

## Dos fake models

Un **fake model** es una función que ocupa el lugar del modelo y contesta con una regla escrita de antemano. En la práctica hay dos, y los dos piden crear la tarea:

- `primero` usa el primer número de equipo que encuentra en lo que recibe.
- `ultimo` usa el último.

Sirven para ver una consecuencia: con el mismo contexto, uno puede pedir el equipo correcto y el otro no. Las reglas son inventadas. No muestran cómo elige un modelo de verdad.

## Para decidir

Caso ficticio. El asistente de una imprenta arma cada llamada con lo fijo y lo más nuevo. El control da «bien» en todo. Entre lo fijo está el mensaje «Son 200 folletos, en papel mate». Más tarde, el cliente escribió «Que sean 300»; esa corrección ya quedó lejos y no entró. Antes de seguir, escribí qué cantidad recibe el modelo, por qué el control no avisó y qué cambiarías.

## Para llevarte

- El modelo cuenta con lo que el programa le manda en esa llamada. Elegir qué entra es trabajo del programa.
- Quedarse con lo último pierde lo que se dijo una vez, al principio. Un resumen pierde lo que quien lo escribió no creyó importante.
- Fijá la tarea, las reglas y lo que todavía se va a usar, y revisá si algo fijo quedó viejo. El pedido y su resultado van juntos.
- Un control dice si el dato está. No dice si vale ni si el modelo lo va a usar.

> **Fuente:** que conviene revisar qué recibió de verdad la llamada siguiente adapta «Inspección del Contexto», de la [lección 12](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/12-context-engineering/README.md) de Agentes de IA para principiantes, de Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). Cambios: resumen con palabras propias. La medición sobre el lugar del dato es de [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172), de Nelson F. Liu y otros (2023), en inglés, solo enlazado; leímos el resumen. El control, los dos fake models y los casos son propios.
