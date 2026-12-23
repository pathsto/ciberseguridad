# Volver a abrir un encargo a medias

## Un solo lugar para saber por dónde iba

El programa se puede cerrar en cualquier momento: un corte de luz, una actualización, alguien que cierra la ventana. Lo que estaba en variables de Python se pierde. Lo que quedó guardado en la base sigue ahí.

Se podría guardar un número, «voy por el paso 3». Pero el número y los pasos son dos cosas que hay que mantener de acuerdo. Es más simple guardar **qué pasó**, y sacar de ahí por dónde seguir. Nuestra tabla `pasos` tiene una fila por paso:

| id | encargo | pedido | resultado |
| --- | --- | --- | --- |
| 1 | 1 | `buscar_equipo`, con `E-2` | área Administración |
| 2 | 1 | `crear_tarea`, con `E-2` y «actualizar» | tarea 1 |

No dice en ningún lado «falta avisar». Se sabe porque el aviso no está.

## De la tabla a los mensajes

El modelo se llama con `modelo(mensajes, herramientas)`. `mensajes` es la lista de lo que pasó, y cada mensaje lleva un **rol** que dice de quién es: `persona`, `modelo` o `herramienta`.

Mientras el programa corre, agrega dos mensajes por paso: lo que pidió el modelo y lo que contestó la herramienta. Si se cierra, esa lista se pierde. Para retomar hay que **rearmarla** desde la base: el encargo primero y, después, dos mensajes por cada fila de `pasos`.

Con las dos filas de arriba, la lista rearmada queda así. Completá en papel los tres huecos:

| # | Rol | De dónde sale |
| --- | --- | --- |
| 1 | `persona` | El texto del encargo |
| 2 | `modelo` | El pedido de la fila 1 |
| 3 | ______ | El resultado de la fila 1 |
| 4 | ______ | ______ |
| 5 | `herramienta` | El resultado de la fila 2 |

El modelo recibe esos cinco mensajes. Son los mismos que habría recibido si nadie hubiera cerrado nada, así que para él no hubo corte.

## Cuándo se anota

El orden importa. En nuestro programa, cada vuelta hace esto:

1. El modelo pide una herramienta.
2. El programa la ejecuta.
3. El programa anota el paso y lo deja guardado, con `COMMIT`.
4. Recién ahí vuelve a llamar al modelo.

Si se corta **después del 3**, al volver sigue por el paso que faltaba.

Si se corta **entre el 2 y el 3**, el paso se hizo y no quedó anotado. Al volver, el programa solo mira `pasos`: no se entera, y el paso se puede repetir. Anotar no arregla ese hueco: lo hace chico. En este laboratorio la tarea y el paso están en la misma base, y se podrían guardar en una sola transacción. Con un aviso que ya salió hacia otro sistema, eso no alcanza. Resolverlo es otro tema; acá importa que sepas que el hueco existe y dónde está.

## Lo que un paso anotado no dice

Una fila en `pasos` dice que se pidió algo y qué contestó la herramienta. Si contestó un error, la fila también está. Que haya tres pasos anotados no quiere decir que hayan salido bien tres cosas.

Antes del chequeo, escribí en qué momento exacto cortarías un programa para saber si de verdad retoma.

> **Fuente:** que el estado de la ejecución se puede deducir de lo que ya pasó, que conviene tener un solo lugar para saberlo y que así se retoma cargando el historial adaptan el [factor 5 de 12-Factor Agents, «Unify execution state and business state»](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-05-unify-execution-state.md), de HumanLayer, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias, aplicado a una tabla de SQLite. El caso, los huecos y lo que pasa entre hacer y anotar son propios.
