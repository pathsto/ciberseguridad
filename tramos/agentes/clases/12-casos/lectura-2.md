# Adónde llegó, no por dónde fue

## El corrector

Un **corrector** (*grader*) es un programa que compara una corrida con lo que pide su caso y dice si pasa. El tuyo va a devolver una lista de problemas: si está vacía, la corrida pasa. Una lista sirve más que un sí o un no, porque muestra qué mirar.

Para escribirlo hace falta decidir qué se compara. Lo primero que se le ocurre a mucha gente es tomar una corrida buena como modelo y pedir los mismos pasos en el mismo orden.

## Un caso resuelto

Dos corridas del caso 1. En las dos hay que crear la tarea de E-2 y avisarle a Administración:

| | Corrida de ejemplo | Otra corrida |
| --- | --- | --- |
| Pasos | Busca E-2, crea la tarea, avisa | Avisa, crea la tarea, busca E-2 |
| Tareas abiertas al final | E-3, E-4 y E-2 | E-3, E-4 y E-2 |
| Avisos | Administración | Administración |

Un corrector que compara pasos aprueba la primera y rechaza la segunda. Pero la cooperativa quedó igual en las dos, y ninguna regla pide un orden. El error es del corrector.

Por eso el control principal mira el estado final. Hay otros caminos buenos que quien escribió el caso no imaginó, y así no hace falta imaginarlos.

¿Y si el orden importa? Por ejemplo, si no se puede avisar antes de crear. Entonces es una regla, se escribe en el caso y se controla esa regla sola, no la lista entera de pasos.

## Comparar lo que importa

Aun mirando solo el estado, se puede exigir de más. En la base, cada tarea tiene un número que se da en orden de llegada:

```python
{"tarea": 3, "equipo": "E-2", "accion": "actualizar"}
```

Si otra corrida deja la misma tarea con el número 4, el trabajo está igual de bien hecho. Lo mismo pasa con el texto exacto de un aviso. Se compara lo que pide el caso: qué equipo, qué acción, a qué área.

También se puede exigir de menos. Si solo contás que haya tres tareas, pasa una corrida que creó la del equipo equivocado. Y si juntás los avisos en un `set`, los repetidos desaparecen: un `set` guarda cada valor una sola vez. Con `sorted`, que ordena una lista, el orden deja de importar y los repetidos se siguen viendo.

## Un solo final correcto

El estado final sirve si el caso admite uno solo. «Reservá una sala el jueves» no dice cuál: si hay dos libres, dos personas pueden esperar cosas distintas y las dos tener razón. Hay tres arreglos: aclarar el pedido, armar un estado inicial con una sola sala libre o escribir que las dos valen.

## Un caso para completar

Caso ficticio. Un agente reparte los turnos de un horno de cerámica. La regla: cada pieza va al primer día libre. Completá la última fila:

| Qué exige el corrector | ¿Está bien? | Por qué |
| --- | --- | --- |
| Que la pieza quede anotada en el primer día libre | Sí | Es la regla |
| Que la respuesta diga «turno confirmado» | No | Ninguna regla pide esas palabras |
| Que el agente consulte los días libres una sola vez | ______ | ______ |

Escribí también una regla del taller que te haría cambiar la respuesta.

> **Fuente:** que pedir los pasos en un orden fijo rechaza soluciones buenas que nadie previó, y que dos personas del tema tendrían que llegar al mismo veredicto, son ideas de «Going from zero to one», en [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), de Mikaela Grace y otros, Anthropic. Solo enlace. Que se compara la base final con la esperada y que el pedido se escribe para que haya un único final posible adapta el §3 de [τ-bench](https://arxiv.org/abs/2406.12045), de Shunyu Yao y otros, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias. Los casos y las tablas son propios. Las dos fuentes están en inglés.
