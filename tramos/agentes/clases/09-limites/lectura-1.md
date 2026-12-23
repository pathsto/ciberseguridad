# Un bucle que no se corta solo

## Quién decide que ya está

Un agente es un bucle: el modelo pide una herramienta, el programa la ejecuta y le devuelve el resultado, y así hasta que el modelo contesta con una respuesta final. Las herramientas (*tools*) son las funciones que el programa sabe ejecutar.

Si esa respuesta final no llega, el bucle sigue. Cada vuelta tarda, cuesta y puede cambiar algo. Por eso el programa necesita sus propias condiciones para parar. Se las llama **topes**.

## Cinco corridas de la mesa de ayuda

Caso ficticio, el mismo en toda la clase. Una cooperativa tiene una mesa de ayuda, y su agente cuenta con tres herramientas: `buscar_equipo`, que solo lee; `crear_tarea`, que agrega una tarea, y `enviar_aviso`, que no se puede deshacer. Las respuestas del modelo están inventadas para la clase.

| Corrida | Qué pide el modelo | ¿Termina? |
| --- | --- | --- |
| Repite | Buscar E-2, buscar E-2, buscar E-2… | No |
| Alterna | Buscar E-1, buscar E-2, buscar E-1, buscar E-2… | No |
| Avanza | Crea una tarea y después busca un equipo distinto cada vez, sin cerrar | No |
| Larga | Crea doce tareas, una por equipo, avisa y cierra | Sí |
| Espera | Busca E-4 varias veces, hasta que deja de figurar «actualizando»; avisa y cierra | Sí |

Mirá la primera y la última. En las dos, el modelo pide varias veces lo mismo. Una está trabada y la otra hace lo que le pidieron. Con la tercera y la cuarta pasa algo parecido: las dos piden siempre algo nuevo.

Si solo contás pedidos, en la vuelta 4 no se distinguen. El programa no tiene cómo saber de antemano si una corrida va a terminar. Lo que puede hacer es decidir **hasta dónde la deja seguir**.

## Cuatro cosas para contar

| Tope | Qué cuenta el programa | Qué ve primero |
| --- | --- | --- |
| De vueltas | Cuántas veces llamó al modelo | Cualquier corrida que no cierra |
| De llamadas iguales | Cuántas veces ejecutó la misma herramienta con los mismos argumentos | La que repite y la que alterna, mucho antes que el de vueltas |
| De tiempo | Cuánto pasó desde que empezó | Pocas vueltas, pero lentas |
| De costo | Cuánto lleva gastado | Vueltas cada vez más caras |

El costo crece más rápido que las vueltas, porque en cada llamada el programa vuelve a mandar toda la conversación. Lo que recibe un modelo se mide en **tokens**, pedacitos de texto. Acá usamos una cuenta más simple y ficticia: una unidad por cada mensaje que recibe el modelo.

## Un caso resuelto: la que alterna

Queremos cortar la segunda corrida con el tope de llamadas iguales, puesto en 3.

1. Primera idea: contar las repeticiones **seguidas**. El modelo pide E-1, E-2, E-1, E-2. Nunca hay dos iguales seguidas, así que la cuenta no pasa de 1. No corta nunca.
2. Segunda idea: contar el **total** de cada llamada en toda la corrida. Tras seis vueltas, E-1 lleva 3 y E-2 lleva 3.
3. En la séptima, el modelo pide E-1 otra vez. Ya se ejecutó 3 veces: el programa no la ejecuta y corta.

La razón: lo que delata a esta corrida es cuánto se repite cada pedido, no el orden en que llega. Con la tercera corrida este tope no sirve, porque ahí cada pedido es distinto. A esa la frena otro.

Antes del chequeo, tapá las tablas y decí qué tope frena pronto a la que repite y a la que alterna, por qué no sirve para la que avanza y cuáles sí la frenan.

> **Fuente:** que una tarea suele terminar cuando se completa, pero también es común sumar condiciones para parar, como un máximo de vueltas, y que la autonomía trae más costo y errores que se acumulan, de «Agents», en [Building effective agents](https://www.anthropic.com/research/building-effective-agents), de Anthropic, en inglés, sin licencia abierta: solo enlace y paráfrasis. El caso, las tablas y las cuentas son propios.
