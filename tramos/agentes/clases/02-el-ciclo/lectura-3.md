# Decir no es hacer

## Una respuesta final también es texto

En la mesa de ayuda alguien pide una tarea, y el modelo contesta en la primera vuelta:

```python
{"tipo": "respuesta", "texto": "Listo, la tarea quedó creada."}
```

El programa ve `tipo` `respuesta`, muestra el texto y termina. No hubo ningún pedido, así que no ejecutó ninguna función. La base quedó igual. Y la persona lee «Listo».

No hubo una falla del programa: hizo lo que tenía que hacer con esa forma. Tampoco hace falta suponer que el modelo quiso engañar. Escribió una frase que queda bien después de un pedido así, y nada en el ciclo comprueba si es cierta.

## Tres lugares donde mirar

| Qué mirás | Qué te dice | Qué no te dice |
| --- | --- | --- |
| La respuesta final | Lo que el modelo escribió | Si pasó |
| La lista de mensajes | Qué se pidió y qué anotó el programa | Si el programa ejecutó de verdad lo que anotó |
| La base | Cómo quedó | Quién la cambió ni por qué |

Para saber si una tarea se creó, manda la base. Y se la mira con otro programa, no preguntándole al agente: su respuesta sería otra frase.

La base tampoco alcanza sola. Si había una tarea igual desde ayer, la vas a encontrar. Por eso conviene saber cómo estaba **antes** de la corrida y que nadie más la toque mientras tanto. En la práctica, la base se arma de cero en cada corrida.

## Si pide algo que no existe

El modelo puede pedir `apagar_servidor` aunque nadie le haya dado esa herramienta: escribir un nombre cualquiera es escribir texto. El programa lo busca entre sus funciones, no lo encuentra y no ejecuta nada. Le conviene contestar con un resultado que lo diga, por ejemplo `{"error": "no existe la herramienta apagar_servidor"}`. Así el modelo lo recibe en la vuelta siguiente y puede cerrar de otra manera.

Que pueda no quiere decir que lo haga: después de ese error, también podría escribir «Servidor apagado».

## Un fake model

En la práctica no vas a usar un modelo de verdad, sino un **fake model**: una función que ocupa su lugar y devuelve respuestas ya escritas, una por vuelta. Esa lista de respuestas es un **guion**. No usa internet, contesta siempre lo mismo y deja escribir a propósito el caso que querés probar.

Tiene un límite. Muestra qué hace **tu programa** cuando le llega cierta respuesta. No muestra qué contestaría un modelo, ni cuántas veces se equivocaría.

## Para decidir

Caso ficticio. Un agente le contesta a la encargada de un vivero: «Pedí las 40 bolsas de tierra». Ella tiene la lista de mensajes de esa corrida y puede entrar al sistema de compras. Antes de seguir, escribí qué miraría primero, qué tendría que encontrar y qué otra explicación le quedaría por descartar.

## Para llevarte

- El modelo escribe pedidos y respuestas. El programa ejecuta, agrega a la lista y corta cuando llega una respuesta final.
- El modelo de esta clase solo cuenta con los mensajes que recibe en cada llamada.
- Un pedido es un dato hasta que el programa lo ejecuta.
- «Ya lo hice» es una frase. Lo que se hizo se busca donde tenía que quedar.

> **Fuente:** que pensar o escribir no cambia nada afuera y actuar sí, del §2 de [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629), de Shunyu Yao y colegas, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias, y la idea aplicada a la respuesta final, que es un agregado de esta clase. Los casos, la tabla y las respuestas son propios.
