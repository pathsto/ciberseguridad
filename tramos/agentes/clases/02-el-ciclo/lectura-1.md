# Quién hace cada cosa

## El modelo escribe y nada más

Un modelo de lenguaje recibe texto y devuelve texto. No abre archivos, no consulta bases ni manda correos. Entonces, ¿cómo hace un asistente para crear una tarea?

Hay un programa alrededor. Ese programa llama al modelo, lee lo que contestó y, si pidió algo, lo hace. En el oficio se lo llama **harness**: el código que rodea al modelo y lo conecta con el mundo. El modelo y el harness juntos forman el **agente**.

Lo que el modelo puede pedir son **herramientas** (*tools*): funciones comunes, escritas por una persona, que el programa sabe ejecutar.

## Tres herramientas

Caso ficticio, el mismo en toda la clase. Una cooperativa tiene una mesa de ayuda. Su agente cuenta con tres herramientas:

| Herramienta | Qué hace | ¿Cambia algo? |
| --- | --- | --- |
| `buscar_equipo` | Dice el área y el estado de un equipo | No, solo lee |
| `crear_tarea` | Agrega una tarea en la base | Sí |
| `enviar_aviso` | Envía un aviso a un área | Sí, y no se puede deshacer |

Al modelo le llegan el nombre y la descripción de cada una: texto. Las funciones quedan del lado del programa.

## Un caso resuelto

Alguien pregunta: «¿De qué área es E-1?». Las respuestas del modelo en esta clase están inventadas.

1. **El programa** llama al modelo. Le manda la pregunta y la lista de herramientas.
2. **El modelo** contesta con un pedido:

   ```python
   {"tipo": "herramienta", "id": "1", "nombre": "buscar_equipo", "argumentos": {"equipo": "E-1"}}
   ```

   Esto todavía no buscó nada. Es un texto que dice qué función quiere y con qué datos.
3. **El programa** lee el pedido y ejecuta `buscar_equipo("E-1")`.
4. **La herramienta** consulta la base y le devuelve al programa `{"equipo": "E-1", "area": "Depósito", "estado": "al día"}`.
5. **El programa** vuelve a llamar al modelo. Esta vez le manda la pregunta, el pedido y el resultado.
6. **El modelo** contesta con una respuesta final:

   ```python
   {"tipo": "respuesta", "texto": "E-1 es de Depósito."}
   ```
7. **El programa** ve que no hay nada más para ejecutar, muestra el texto y termina.

Cada llamada al modelo, con lo que el programa hace después, es una **vuelta**. Acá hubo dos: una terminó en un pedido y la otra, en la respuesta final.

## El reparto

De los siete pasos, el modelo aparece en dos, y en los dos escribe. El que lee la base o la cambia es siempre el programa, con una función que ejecuta. El modelo puede escribir que terminó; el que deja de llamarlo es el programa.

Esto da un lugar donde poner control: entre el paso 2 y el paso 3, el pedido es solo un dato. El programa puede ejecutarlo, rechazarlo o preguntarle a alguien.

Antes del chequeo, tapá la lista y decí de memoria quién hace cada uno de los siete pasos.

> **Fuente:** que un modelo solo recibe y genera texto, que no puede llamar herramientas por su cuenta y que el código de la aplicación lo hace por él adaptan «¿Cómo funcionan las herramientas?», de [¿Qué son las Herramientas?](https://huggingface.co/learn/agents-course/es/unit1/tools), del curso de agentes de Hugging Face, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: resumen con palabras propias. Esa página llama «Agente» a lo que acá llamamos harness. El caso, la tabla y los siete pasos son propios.
