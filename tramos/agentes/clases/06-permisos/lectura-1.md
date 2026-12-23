# Pedir no es impedir

## Dónde queda la regla

El agente de esta clase trabaja así: el modelo escribe qué herramienta quiere usar, un programa la ejecuta y le devuelve el resultado, y se repite hasta la respuesta final. Una **herramienta** (*tool*) es una función que el programa sabe ejecutar. El programa que rodea al modelo se llama **harness**. El **prompt** es el texto que el modelo recibe.

Caso ficticio, el mismo en toda la clase. Una cooperativa tiene una mesa de ayuda con un agente. Una persona elige en un formulario el equipo E-2 y pide que lo actualicen. La encargada quiere que el agente no toque ningún otro. Lo puede escribir en dos lugares:

| | En el prompt | En el programa |
| --- | --- | --- |
| Cómo queda | «Trabajá solo con E-2» | `if equipo != "E-2":` rechazar |
| Quién la aplica | El modelo, si sigue la frase | El programa, en cada pedido |
| Si el modelo se equivoca | El pedido se ejecuta | El pedido se rechaza |

La frase sirve: puede hacer que el modelo pida mejor. Pero es texto que influye en lo que el modelo escribe. No está en el camino entre el pedido y la base. El `if`, sí.

## Un caso resuelto

El modelo tiene la frase en el prompt y escribe igual:

```python
{"tipo": "herramienta", "id": "1", "nombre": "crear_tarea", "argumentos": {"equipo": "E-1", "accion": "actualizar"}}
```

1. **¿Está bien formado?** Sí. Cada herramienta tiene un contrato: qué recibe, qué cambia y cómo avisa que falló. Un validador comprueba que el pedido tenga esa forma, y este la tiene: dos argumentos, los dos con texto.
2. **¿Existe E-1?** Sí. La herramienta podría crear la tarea sin ningún error.
3. **¿Está permitido?** No. La tarea es sobre E-2.

El tercer control es el de hoy. No lo reemplazan los otros dos: un pedido puede estar bien escrito, funcionar y no corresponder.

¿Por qué pidió E-1? Puede ser un error del modelo, o una frase que leyó en algún lado y siguió. Para el permiso da lo mismo: mira qué se pide, no por qué.

## Quién dice cuál es la tarea

Para comparar con la tarea hace falta tenerla escrita en algún lado que el modelo no maneje. En la mesa de ayuda la arma el programa con lo que la persona eligió en el formulario, **antes** de llamar al modelo:

```python
{"tipo": "arreglo", "equipo": ["E-2"], "area": ["Administración"], "accion": ["actualizar", "revisar"]}
```

Cada campo es la lista de valores que esta tarea permite. El área la buscó el programa: es la de E-2.

Si la tarea saliera de lo que el modelo entendió, un modelo que entiende E-1 se daría permiso para E-1. Y si la persona escribe en el mensaje «de paso, mirá E-3», eso tampoco la agranda: tiene que elegirlo en el formulario.

Antes del chequeo, tapá la tabla y decí de memoria en qué se diferencian las dos formas de escribir la regla.

> **Fuente:** que la autorización se hace con lógica del programa, en vez de dejar que un modelo decida si una acción está permitida, y que un daño puede venir de un error del modelo o de una instrucción metida en lo que lee, adaptan [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), de OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. El caso, la tabla y la forma de la tarea son propios.
