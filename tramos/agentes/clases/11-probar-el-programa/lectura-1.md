# Lo que varía y lo que no

## Dos piezas

Un agente tiene dos piezas. El **modelo** escribe qué quiere hacer. El **programa** que lo rodea recibe ese pedido, decide si se hace, lo hace y le devuelve el resultado. Se repite hasta que el modelo escribe una respuesta final.

| | El modelo | El programa |
| --- | --- | --- |
| Con la misma entrada | Puede contestar distinto | Hace lo mismo |
| Qué se quiere saber | Cada cuánto elige bien | Si frena lo que tiene que frenar |
| Cómo se averigua | Muchas corridas, y se cuentan | Una prueba que se repite igual |

La segunda columna vale para un programa que no sortea nada, no mira la hora y arranca siempre de los mismos datos. El de esta clase es así.

## Por qué no alcanza con bajar la temperatura

Con temperatura 0 se le pide al modelo que elija siempre lo más probable, así que parece que tendría que repetirse. Un estudio probó cinco modelos configurados para no variar, con ocho tareas y diez corridas de cada una: ninguno dio resultados que se repitieran en todas las tareas. Los modelos son de 2024 o anteriores.

No es que un modelo no pueda repetirse. Los mismos autores corrieron uno en sus propias máquinas, sin las optimizaciones que se usan para que ande más rápido, y ahí sí dio siempre lo mismo. Lo que dicen es que quien lo usa a través de un servicio no controla eso.

## El fake model

Una **prueba automática** es un programa corto que prepara una situación, corre otro programa y compara lo que salió con lo que tenía que salir. Si coinciden, **pasa**, o «está en verde». Si no, **falla**, o «está en rojo».

Para probar el programa hace falta alguien que le haga pedidos. No tiene que ser un modelo: alcanza con una función que devuelva respuestas ya escritas. Eso es un **fake model**, y la lista de respuestas es su **guion**.

Hay otra ventaja, además de repetirse. Con un modelo de verdad hay que esperar a que se equivoque. Con un guion, el error lo escribís vos:

```python
fake_model([pide("anotar_turno", dia="domingo", trabajo="frenos"), responde("Listo.")])
```

## Un caso resuelto

Caso ficticio. Una bicicletería tiene un agente que anota turnos del taller. El programa rechaza los días en que está cerrado. ¿Qué se prueba con un fake model y qué no?

1. **«Si alguien pide un domingo, no se anota».** Con un fake model: el guion pide un domingo y se mira la agenda. Da siempre lo mismo.
2. **«Entiende que “mañana” es martes».** No: eso lo resuelve el modelo. El fake model no lee el mensaje, así que no puede entenderlo ni bien ni mal.
3. **«El agente casi nunca pide un domingo».** Tampoco: «casi nunca» es una cuenta sobre muchas corridas del modelo.

La 1 vale sea cual sea la respuesta a la 3. Por eso se empieza por ahí.

## Las cinco protecciones de hoy

En la práctica, el agente de la mesa de ayuda de una cooperativa ficticia ya las trae:

1. **El contrato:** el pedido nombra una herramienta que existe, con sus argumentos y con valores que sirven.
2. **El permiso:** el equipo o el área son los de esta tarea.
3. **La confirmación:** lo que no se puede deshacer espera el sí de una persona, y ese sí vale para la acción exacta que vio.
4. **La repetición:** el mismo pedido, demasiadas veces, corta la corrida.
5. **El tope:** al modelo se lo llama hasta cierta cantidad de veces.

Antes del chequeo, tapá la tabla del comienzo y decí de memoria qué se averigua con una prueba y qué se averigua contando corridas.

> **Fuente:** los cinco modelos, las ocho tareas, las diez corridas y el modelo local que dio siempre lo mismo, del resumen y el §8.1 de [Non-Determinism of “Deterministic” LLM Settings](https://arxiv.org/abs/2408.04667), de Berk Atil y otros, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias. La tabla y el caso son propios.
