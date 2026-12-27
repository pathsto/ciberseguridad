# Qué se rompe, qué se descarta y quién lo arregla

## Tres cosas que se pueden romper

| Se rompe | Pregunta | Ejemplo |
| --- | --- | --- |
| **Que funcione** | ¿Contesta a tiempo a quien lo necesita? | Una foto enorme deja a la página pensando media hora |
| **Que acierte** | ¿Contesta lo que tendría que contestar? | Una estampilla común sale «rara» |
| **Que guarde lo privado** | ¿Se le puede sacar algo que no debía salir? | Preguntando mucho, alguien deduce qué foto subió un socio |

Son la disponibilidad, la integridad y la confidencialidad que ya conocés. En los modelos, lo privado son dos cosas: sus **datos** y, si no está publicado, el **propio modelo**, que se puede copiar a fuerza de preguntas.

Elegí lo que se rompe **primero**. Si el modelo contesta enseguida pero mal, se rompió el acierto, aunque después haya que apagarlo.

En los modelos que generan texto, el NIST suma un cuarto objetivo: saltarse las restricciones que puso el dueño. En el caso de hoy no aparece, porque ningún modelo tiene restricciones de ese tipo.

## El modelo y lo que lo rodea

El daño casi nunca lo hace el modelo solo. El modelo dice «rara»; la **aplicación**, el programa que lo rodea, reserva la cita. Por eso, para cada amenaza se buscan dos arreglos:

- **En el modelo:** revisar o sacar datos, entrenar de nuevo, medir con casos difíciles.
- **Alrededor:** quién puede escribir en la carpeta, cuánto puede medir una foto, comprobar que el archivo sea el que se entrenó, qué se hace con la respuesta.

Los dos sirven y no hacen lo mismo. Entrenar con fotos retocadas puede bajar los errores; no asegura que no quede ninguno. Si una persona mira la foto antes de reservar, un error del modelo ya no cuesta una cita, salvo que esa persona también se equivoque. Y hay cosas que alrededor solo se tapan: si el modelo aprendió un teléfono, esconderlo en la página no lo saca de los pesos.

## Descartar también es trabajo

Una tabla con todo lo que alguien leyó sobre ataques no ayuda a decidir. Una amenaza se queda si se cumplen las dos:

1. Alguien puede controlar lo que hace falta.
2. Hay algo que perder.

Si la ficha muestra que una falla, se descarta, y se escriben dos renglones: **qué dato la descarta** y **qué cambio la haría volver**. Si la descartan dos datos, puede hacer falta cambiar los dos. «Es poco probable» no descarta: eso ordena, no borra.

Probalo sin ayuda con esta: «Alguien pregunta miles de veces en la página del club para copiar el modelo». Anotá si se queda o se descarta, con el dato de la ficha del club. La vas a comparar en el chequeo.

## Para llevarte

- Un modelo se puede tocar al entrenarlo, mientras está guardado y cuando se usa.
- Controlar y saber son dos columnas distintas.
- Se puede romper que funcione, que acierte o que guarde lo privado.
- Se descarta con un dato, y ese dato puede cambiar.

> **Fuentes:** los tres objetivos salen del §2.1.2 de [Adversarial Machine Learning (NIST AI 100-2 E2025)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), del NIST, en inglés, y el cuarto, del §3.1.2. Contado con palabras propias. Las dos condiciones para que una amenaza se quede, el caso y los ejemplos son propios.
