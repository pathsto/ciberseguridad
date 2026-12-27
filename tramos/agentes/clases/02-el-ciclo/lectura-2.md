# La lista de mensajes

## El modelo recibe todo cada vez

Entre una llamada y la siguiente, el modelo de esta clase no se acuerda de nada. Lo que sabe de la tarea es lo que el programa le manda. Por eso el programa lleva una **lista de mensajes** y se la manda completa en cada vuelta.

Cada mensaje es un diccionario con un **rol**: una etiqueta que dice a quién se le atribuye. Acá usamos tres:

| Rol | Qué trae | Quién escribió el contenido | Quién lo agregó a la lista |
| --- | --- | --- | --- |
| `persona` | `texto` | Quien pidió la tarea | El programa |
| `modelo` | Un pedido o una respuesta final | El modelo | El programa |
| `herramienta` | `id` y `resultado` | La función que se ejecutó. Si no se pudo ejecutar ninguna, el programa | El programa |

La última columna es siempre igual. El rol también lo pone el programa: es un dato que él escribe, no una prueba de quién habló.

Los nombres son los de este tramo. Otros programas usan otros.

## Dos formas de contestar

El modelo se llama siempre igual, `modelo(mensajes, herramientas)`, y contesta de una de dos formas:

```python
{"tipo": "herramienta", "id": "1", "nombre": "crear_tarea", "argumentos": {"equipo": "E-1", "accion": "limpiar"}}
{"tipo": "respuesta", "texto": "..."}
```

El campo `tipo` le dice al programa qué hacer. Si es `herramienta`, ejecuta y sigue. Si es `respuesta`, termina.

El `id` es el nombre del pedido. El programa lo copia en el resultado para que se sepa a cuál corresponde. No es el número de la tarea ni el del equipo. Por eso los dos van juntos en la lista: un resultado sin su pedido no dice qué se había pedido.

## Un caso para completar

La misma mesa de ayuda. Alguien escribe: «Avisale a Recepción que mañana no hay sistema». Esta es la lista al terminar, con dos huecos:

| # | Rol | Contenido |
| --- | --- | --- |
| 1 | `persona` | «Avisale a Recepción que mañana no hay sistema» |
| 2 | `modelo` | Pide `enviar_aviso`, con `id` `"1"`, área Recepción y el texto |
| 3 | ______ | `id` ______, resultado `{"aviso": 1}` |
| 4 | `modelo` | Respuesta final: «Le avisé a Recepción» |

Completá los huecos en papel. Después contá:

- ¿Cuántas veces se llamó al modelo?
- ¿Cuántos mensajes recibió en cada llamada?
- ¿Entre qué mensajes salió el aviso?

Hay una razón que no se ve en la tabla: si el programa ejecutara el pedido 2 y se olvidara de agregar el mensaje 3, el aviso saldría igual. Lo que faltaría es que el modelo se entere.

## Otros nombres para lo mismo

En la práctica vas a leer dos textos que cuentan el ciclo con tres palabras: **pensamiento**, **acción** y **observación**. La acción es lo que acá llamamos pedido. La observación es el resultado que vuelve. El pensamiento es texto que el modelo escribe para ordenarse antes de pedir. En esta clase no lo guardamos, porque no hace falta para seguir quién hace qué.

> **Fuente:** los nombres pensamiento, acción y observación, y que la observación se agrega a lo que lee el modelo, adaptan [Entendiendo los Agentes de IA a través del Ciclo Pensamiento-Acción-Observación](https://huggingface.co/learn/agents-course/es/unit1/agent-steps-and-structure), del curso de agentes de Hugging Face, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Que el resultado se agrega como un mensaje más y se manda la conversación actualizada, de [¿Qué son las Herramientas?](https://huggingface.co/learn/agents-course/es/unit1/tools), del mismo curso y con la misma licencia. Cambios: resumen con palabras propias. Las dos formas de contestar, los roles y el caso son propios.
