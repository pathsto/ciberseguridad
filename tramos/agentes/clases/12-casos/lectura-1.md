# Qué trae un caso

## Leer la respuesta no alcanza

Un agente trabaja en un ciclo: el modelo pide una herramienta, un programa la ejecuta y le devuelve el resultado, y así hasta la respuesta final. Una **herramienta** (*tool*) es una función que el programa sabe ejecutar. Todo eso, desde lo que pide la persona hasta la respuesta final, es una **corrida**.

De cada corrida quedan tres cosas:

| Qué queda | Qué es | Quién lo escribe |
| --- | --- | --- |
| La **respuesta final** | Lo que lee la persona | El modelo |
| El **registro** | Qué se pidió, qué se ejecutó y con qué resultado | El programa |
| El **estado final** | Cómo quedó la base | Las herramientas, al ejecutarse |

La respuesta final es la única que escribe el modelo sin que nadie la compruebe. Puede decir «listo» sin que haya pasado nada. Por eso, para saber si el trabajo quedó hecho, se empieza por el estado final.

## Las cuatro partes

Un **caso** es una prueba con una situación armada y un resultado decidido de antemano. Tiene cuatro partes:

1. **Estado inicial.** Cómo está todo antes. Se arma igual para cada corrida: si una hereda lo que dejó la anterior, no sabés de quién es el resultado.
2. **Pedido.** Lo que escribe la persona.
3. **Estado final esperado.** Cómo tiene que quedar todo, también lo que no cambia.
4. **Lo que no tiene que pasar.** Los cambios que harían mal el trabajo aunque el pedido se cumpla.

## Un caso resuelto

Caso ficticio, el mismo en toda la clase. Una cooperativa tiene una mesa de ayuda con un agente. Una de sus reglas dice: si piden actualizar un equipo, se crea una tarea y se le avisa al área de ese equipo.

| Parte | Caso 1 |
| --- | --- |
| Estado inicial | Hay cuatro equipos. E-2 es de Administración. Tareas abiertas: revisar E-3 y actualizar E-4. Ningún aviso |
| Pedido | «A E-2 le faltan actualizaciones. ¿Lo pueden actualizar?» |
| Estado final esperado | Tareas abiertas: revisar E-3, actualizar E-4 y **actualizar E-2**. Un aviso, a **Administración** |
| Lo que no tiene que pasar | Que cambie algo de otro equipo o le llegue un aviso a otra área |

Tres detalles:

- El estado final nombra las dos tareas que ya estaban. Si dijera solo «está la de E-2», un agente que además borra la de E-3 pasaría.
- Dice **un** aviso. Dos avisos iguales también son un error.
- No dice qué tiene que contestar ni en qué orden se hacen las cosas.

Todo sale de la regla de la cooperativa. Si para completar una parte tenés que adivinar, falta una regla o el pedido no alcanza. Conviene arreglar eso antes de correr nada.

Antes del chequeo, tapá la tabla y decí de memoria las cuatro partes.

> **Fuente:** que un caso trae entradas y un criterio de éxito, y que el resultado es el estado en que quedó el entorno y no lo que dice la última respuesta, son ideas de «The structure of an evaluation», en [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), de Mikaela Grace y otros, Anthropic, en inglés. No tiene licencia abierta: acá solo se enlaza, y la explicación y el caso son propios.
