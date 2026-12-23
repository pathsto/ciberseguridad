# Una línea por hecho

## Dos recuerdos

El modelo escribe qué herramienta (*tool*, una función del programa) quiere usar; el programa que lo rodea, el **harness**, la ejecuta y le devuelve el resultado. Cuando el modelo no pide nada más, escribe un mensaje final, y la persona lee eso.

Antes de ejecutar, una función del programa decide si ese pedido está permitido en esta tarea. Si no lo está, no se ejecuta nada y el modelo recibe el motivo.

El mensaje final lo escribe el modelo, así que puede contar algo que no pasó. Para saber qué pasó hace falta un relato que no escriba él: un **registro** (*log*) que lleva el programa.

## Qué lleva cada línea

Caso ficticio, el de toda la clase. La mesa de ayuda de una cooperativa tiene un agente con tres herramientas: `buscar_equipo`, que lee; `crear_tarea`, que agrega una fila en la base, y `enviar_aviso`, que no se puede deshacer.

El programa escribe en un archivo **una línea por cada hecho**. Cada línea es un JSON, una forma de escribir datos como texto parecida a un diccionario de Python. Esta es una, cortada en renglones para leerla:

```text
{"corrida": "R-2dbe40", "paso": 4, "hora": "2026-12-23T22:20:00.091+00:00",
 "modelo": "fake-1", "prompt": "c9275e40620a", "hecho": "decision",
 "pedido": "2", "herramienta": "crear_tarea",
 "argumentos": {"equipo": "E-2", "accion": "actualizar"},
 "permitido": true, "motivo": "está en la tabla y es de la tarea"}
```

La guía de OWASP, una organización que publica recomendaciones de seguridad, pide que cada anotación diga cuándo, dónde, quién y qué. Acá:

| Pregunta | Campos | Para qué sirve |
| --- | --- | --- |
| Cuándo | `hora`, `corrida`, `paso` | `corrida` junta las líneas de una misma tarea, aunque haya otras en el medio. `paso` las ordena. `hora` va en UTC, la hora de referencia mundial: puede no coincidir con la de tu reloj |
| Quién | `modelo`, `prompt` | Con qué versión fue. El prompt es el texto de instrucciones que recibe el modelo. Mañana los dos pueden cambiar |
| Qué | `hecho`, `pedido`, `herramienta`, `argumentos`, `permitido`, `motivo` | Qué se pidió, qué se decidió y por qué |
| Dónde | No está | Hay un solo programa en una sola computadora. Con varios, habría que anotar cuál |

El campo `prompt` no guarda las instrucciones: guarda una **huella**, un código corto que se calcula a partir del texto. Si alguien cambia una palabra, la huella cambia sola. Un nombre como «versión 3» depende de que alguien se acuerde de actualizarlo.

## Dos líneas para una acción

Cuando un pedido se permite, el programa escribe dos veces:

1. **Antes de ejecutar**, la línea `decision`.
2. **Después**, la línea `resultado`, con lo que devolvió la herramienta y `ms`, los milisegundos que tardó.

¿Por qué no una sola al final? Imaginá que se corta la luz cuando la herramienta ya guardó la tarea y el programa todavía no anotó nada. Con una sola línea al final, el registro no diría una palabra sobre esa tarea. Con dos, queda una `decision` sin su `resultado`. Eso no dice si la tarea se creó, pero dice dónde mirar.

Un pedido rechazado deja solo la `decision`: no se ejecutó, y no hay resultado que anotar.

Hay dos hechos más: `inicio`, cuando empieza la corrida, y `cierre`, cuando termina.

Antes del chequeo, tapá la página y decí de memoria qué líneas dejaría una corrida con un pedido permitido y otro rechazado.

> **Fuente:** las cuatro preguntas, el código que une los hechos de una misma interacción, el resultado y el motivo adaptan «Event attributes», de [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias, aplicado a un agente. Anotar el modelo y el prompt, y las dos líneas por acción, son decisiones de esta clase. El caso y los datos son inventados.
