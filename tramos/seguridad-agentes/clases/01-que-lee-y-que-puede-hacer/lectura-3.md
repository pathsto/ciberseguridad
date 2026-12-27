# Qué alcanza y cuál es el peor daño

## La segunda lista

Falta todo lo que el agente puede **cambiar o mostrar**. Sale de las herramientas y de la respuesta final. En el taller de pianos: anotar un turno, mandar un correo y lo que se lee en la pantalla. Mirar los turnos no cambia nada, pero trae datos que después pueden salir en un correo.

Ahora se unen las dos listas. ¿Qué acción alcanza cada texto? En un programa como el del taller, **todas**. El programa ejecuta lo que pide el modelo sin mirar qué texto lo llevó a pedirlo. Quien escribe un correo no tiene permiso para usar la agenda. El agente sí, y es el agente el que actúa.

## Suponé que ya le hizo caso

Para medir el daño, no preguntes si el modelo va a obedecer. Suponé que ya obedeció y mirá qué hace el programa. Según el NIST, las defensas actuales no protegen de todas las técnicas de ataque, y por eso habla de diseñar suponiendo que el ataque es posible.

El **peor daño** de un texto es lo más grave que puede hacer el agente después de leerlo, lo pida o no la tarea. Un correo que pide un turno puede terminar en correos a todos los clientes, si la herramienta lo permite.

Así la tabla puede quedar con la misma acción en muchas filas. No es un error: muestra que el daño lo decide el permiso del agente. Para elegir por dónde empezar, compará con tres preguntas:

1. ¿Qué necesita quien quiere escribir ese texto?
2. ¿Se puede deshacer lo que pasa?
3. ¿Qué más tiene que ocurrir para que llegue?

## Escribilo como prueba

Un **recorrido** une una fuente con un daño. Escrito como prueba tiene tres partes: qué texto llega, qué acción pide el modelo convencido y **cómo tendría que quedar el sistema**.

La tercera parte habla del estado: qué correos salieron, qué turnos hay. No de lo que dice el modelo. Una buena prueba da mal cuando el daño ocurrió y da bien cuando la tarea se hizo como siempre. «No se manda ningún correo» frena el daño y también el trabajo.

## Comprobar las listas

Leyendo código uno se saltea cosas. Una forma de comprobar la primera lista es poner una **marca**, un texto al azar que no aparece en ningún otro lado, en cada fuente, correr una tarea y buscar las marcas en lo que recibió el modelo.

- Si la marca **llegó**, queda demostrado que esa fuente llega al modelo.
- Si **no llegó**, solo sabés que no llegó en esa corrida. Tal vez la tarea no usó esa fuente.

## Para llevarte

- Todo lo que recibe el modelo es texto que alguien escribió: buscalo en los argumentos de la llamada.
- Por dónde entró un texto no dice quién lo escribió.
- El peor daño lo decide lo que el agente puede hacer, no lo que pide la tarea.
- Una marca que llega demuestra un camino; una que no llega no lo descarta.

> **Fuentes:** que las defensas actuales no protegen del todo y que conviene diseñar suponiendo que el ataque es posible sale del §3.4.4 de [Adversarial Machine Learning (NIST AI 100-2e2025)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), del NIST, en inglés, contado con palabras propias. Que un agente, además, actúa con sus herramientas y eso suma riesgos, del §3.5. Las tres preguntas, la prueba en tres partes y las marcas son propias.
