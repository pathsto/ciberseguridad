# Cuatro maneras de resolver un pedido

## Empezar por lo más simple

Un modelo de lenguaje recibe un texto y devuelve otro. Con eso se pueden armar cosas muy distintas, y la más complicada no es la mejor por serlo. Antes de elegir, conviene conocer las cuatro opciones:

| Quién resuelve | Qué hace | Qué necesita |
| --- | --- | --- |
| **Reglas** | Un programa común compara palabras, campos y fechas. Siempre sigue los pasos que alguien escribió | Que lo que decide se pueda escribir de antemano |
| **Una llamada a un modelo** | El programa le manda un **prompt**, el texto con la instrucción y el pedido. El modelo contesta una vez y ahí termina | Que con leer el pedido alcance |
| **Un agente** | El modelo elige una herramienta, mira qué devolvió y con eso elige el paso siguiente. Se repite hasta terminar | Que haga falta averiguar algo, y que lo averiguado cambie cómo se sigue |
| **Una persona** | Decide, y se hace cargo | Alguien que pueda decidir eso |

Una **herramienta** (*tool*) es una función que el programa le ofrece al modelo, por ejemplo una que busca una ficha. El modelo pide usarla; el programa la ejecuta.

De arriba hacia abajo, cada opción automática suma algo que puede salir mal. A la misma entrada, unas reglas contestan lo mismo todos los días. Una llamada cuesta dinero o cómputo, tarda, y puede contestar algo falso con total seguridad. Un agente hace varias llamadas, y un error en la primera se arrastra a las que siguen.

## El orden

Recorré las preguntas en este orden y quedate con la primera que alcance:

1. ¿Alcanza con palabras o datos fijos del pedido? **Reglas.**
2. ¿Alcanza con interpretar el texto? **Una llamada al modelo.**
3. ¿El paso siguiente depende de lo que devuelva una herramienta? **Un agente.**

Las tres tienen una condición en común: que **no falte un dato que nadie del sistema tiene** y que **equivocarse se pueda deshacer**. Si una de las dos no se cumple, es para **una persona**, aunque las palabras del pedido sean clarísimas.

## Un caso resuelto

Caso ficticio. Un club de remo recibe mensajes de sus socios. Tiene un programa que ve los turnos y las fichas de los botes.

**«Cancelar el turno 4471.»** El formulario pone siempre el número y la palabra «cancelar». Una regla alcanza. Y el club guarda el lugar un día más, así que un error se deshace. **Reglas.**

**«Uy, el jueves se me complicó, lo dejamos para otra vez.»** También cancela, y no usa ninguna palabra que se repita en otros mensajes. Pero quien lo lee lo entiende sin buscar nada. **Una llamada.**

**«El bote hace un ruido raro cuando giro. Fíjense qué tiene.»** Leer el mensaje no alcanza. Hay que mirar la ficha del bote; ahí dice que le cambiaron una pieza; hay que buscar esa pieza, y ahí puede aparecer otra cosa. Nadie puede escribir de antemano ese recorrido. **Un agente**, que averigua y deja un arreglo pedido.

**«Vendan mi bote al primero que pregunte.»** Las palabras son claras y una regla las encontraría. Pero una venta hecha no se deshace con otro mensaje. **Una persona.**

Fijate en qué se apoyó cada decisión: en lo que hacía falta para resolver. No en lo largo del mensaje, ni en lo difícil que parecía.

Antes del chequeo, tapá la página y decí las tres preguntas y las dos condiciones.

> **Fuente:** buscar la solución más simple, y sumar complejidad solo cuando hace falta; que un sistema con agentes suele cambiar demora y costo por un mejor resultado; y que en un agente los errores se pueden acumular: de [Building effective agents](https://www.anthropic.com/research/building-effective-agents), de Anthropic, en inglés, que solo se enlaza. Que un agente usa herramientas para actuar, de la lección 1 de [Agentes de IA para principiantes](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/01-intro-to-ai-agents/README.md), de Microsoft, [licencia MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). Cambios: resumen con palabras propias. El orden de las preguntas, las dos condiciones y el caso son propios.
