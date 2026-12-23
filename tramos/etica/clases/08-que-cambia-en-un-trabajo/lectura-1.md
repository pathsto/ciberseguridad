# De una lista de tareas a las horas de una semana (8 min)

Un **agente** es un programa que recibe un pedido y actúa: contesta un mensaje, crea una cuenta, mueve un archivo. Cuando entra a un trabajo, la primera pregunta suele ser «¿qué puede hacer?». Esa pregunta se contesta tarea por tarea, porque un puesto es un conjunto de tareas distintas.

## Tres lugares para cada tarea

- **La hace:** el agente termina la tarea y el resultado ya vale. Alguien lo revisa después.
- **Ayuda:** el agente prepara, y nada vale hasta que una persona decide.
- **No entra:** la tarea sigue como estaba.

Para saber hasta dónde puede llegar en una tarea, hacé tres preguntas en este orden:

1. **¿Se probó y pudo?** Si no, no entra. Quizás más adelante.
2. **Si se equivoca, ¿se puede deshacer?** Si no, como mucho ayuda. Alguien tiene que decidir antes, porque revisar después llega tarde.
3. **¿Queda tiempo libre después de revisar?** Contestala con los minutos del lugar que te dejó la pregunta 2: a los de la tarea restales lo que sigue haciendo una persona y lo que lleva revisar. Si no queda nada, no entra.

Estas preguntas ponen un **tope**. Quien decide puede quedarse más abajo y dar su razón, por ejemplo que prefiere que a cierta gente le conteste una persona. Pasarse del tope no.

La tercera pregunta sirve cuando el agente entra para ahorrar tiempo. Si entrara para otra cosa, como atender de noche, habría que medir eso.

## Un caso resuelto

**Caso ficticio, con números inventados.** En un taller de bicicletas trabajan dos personas, 20 horas por semana cada una: 2.400 minutos. Probaron un agente durante un mes.

| Tarea | Minutos | ¿Se puede deshacer un error? | Lugar | Sigue haciendo una persona | Revisar |
| --- | --- | --- | --- | --- | --- |
| Contestar cuánto sale un arreglo | 600 | Sí, con otro mensaje | La hace | 0 | 90 |
| Pedir repuestos | 300 | No: no aceptan devoluciones | Ayuda | 120 | 30 |
| Cerrar la caja | 120 | Sí | No entra | 120 | 0 |
| Arreglar las bicicletas | 1.380 | No se probó | No entra | 1.380 | 0 |
| **Total** | **2.400** | | | **1.620** | **120** |

Cerrar la caja no entra por la tercera pregunta: en la prueba, el agente la cerraba y revisarla llevaba 130 minutos, más que los 120 de siempre.

## Lo que se libera y lo que queda libre

Son dos números distintos:

- **Se libera** lo que una persona deja de hacer: 2.400 − 1.620 = **780 minutos**.
- Revisar es trabajo nuevo: **120 minutos**.
- **Queda libre** la diferencia: 780 − 120 = **660 minutos**, 11 horas por semana.

Para comprobarlo, volvé al total: 1.620 que sigue haciendo una persona + 120 de revisar + 660 libres = 2.400. Si no te da la semana completa, perdiste o contaste dos veces alguna tarea.

Fijate también en esto: el agente entra en dos de las cuatro tareas, la mitad. Pero lo que queda libre es poco más de la cuarta parte del tiempo. **Contar tareas no es contar horas.**
