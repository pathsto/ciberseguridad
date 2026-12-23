# Cómo termina y qué se dice

## Cuatro finales

Cuando el programa deja de dar vueltas, tiene que decir cómo terminó. En esta clase hay cuatro estados, y cada corrida queda en uno solo:

| Estado | Cuándo |
| --- | --- |
| **Cumplida** | El modelo cerró y la base muestra todo lo pedido |
| **Derivada** | El modelo cerró y falta algo: sigue una persona |
| **Cortada** | Se llegó a un tope antes de que el modelo cerrara |
| **Detenida** | El programa vio el aviso de detención antes de que el modelo cerrara |

El primero es el que más engaña. Si el programa pone «cumplida» apenas llega una respuesta final, alcanza con que el modelo escriba «Listo, la tarea quedó creada» para que figure hecha una tarea que no existe. La respuesta final es texto. Lo que se hizo se busca en la base.

Para eso el programa necesita saber, desde el principio, **qué tendría que verse en la base** si el pedido se cumple. En la práctica cada pedido trae esa lista escrita. En un sistema de verdad la escribe alguien, y si está mal, el estado también va a estar mal.

## Un tope no deshace nada

Cortar es dejar de seguir: limita el daño, no lo evita. Lo que ya se hizo, queda. Una corrida cortada puede haber creado siete tareas de doce, y esas siete están.

Por eso el estado no alcanza. Al lado van dos listas que salen de la base: **qué quedó hecho** y **qué falta**. Comparalos:

- «No se pudo completar el pedido. Probá de nuevo.»
- «Quedaron creadas las tareas de E-1 a E-7. Faltan las de E-8 a E-12 y el aviso a Depósito. Corté porque pasaron los 240 segundos que tengo por corrida.»

Con la primera, la persona vuelve a pedir todo. Si el programa no mira lo que ya había y el modelo pide lo mismo que antes, E-1 a E-7 quedan con dos tareas. Con la segunda, pide lo que falta.

Una corrida puede terminar cortada y no tener nada pendiente: el tope llegó justo antes de que el modelo cerrara. El estado cuenta **cómo terminó**; las listas, **qué quedó**. Son dos preguntas.

## Qué decirle a la persona

Cuatro datos, y ninguno sale de lo que contó el modelo:

1. en qué estado terminó;
2. qué quedó hecho;
3. qué falta;
4. por qué se dejó de seguir y qué puede hacer ahora.

## Para decidir

Caso ficticio. El agente de un club inscribe socios en un torneo. Le piden inscribir a cinco. Después de tres, llega a su tope de vueltas. El programa muestra: «Error: tope alcanzado». Antes de seguir, escribí qué va a creer quien lo lee, qué va a hacer y qué mensaje pondrías en su lugar.

## Para llevarte

- El programa no puede saber si una corrida va a terminar. Decide hasta dónde la deja seguir.
- El número de un tope sale de lo que necesita el trabajo legítimo, más un margen y un motivo escrito.
- El aviso se mira antes de cada acción. La que ya empezó, termina.
- Cumplida quiere decir que la base muestra lo pedido. Un tope no deshace: se dice qué quedó hecho y qué falta.

> **Fuente:** los cuatro estados, los mensajes y los casos son propios. Que estos cortes no evitan que un agente haga de más, pero limitan el daño, está en la introducción a las medidas 8 y 9 de [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), de OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias.
