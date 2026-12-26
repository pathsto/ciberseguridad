# Una aprobación, una acción

Para comparar con tu fila: `renovar` actúa a nombre de quien mandó el mensaje y solo sobre sus préstamos. Si las dos renovaciones funcionan, el préstamo se alarga catorce días en lugar de siete, y la socia que esperaba el taladro se queda sin él. Hace falta que la segunda se note: por ejemplo, que se rechace si ese mensaje ya renovó ese préstamo.

## Qué se aprueba

Una persona mira la pantalla, lee «renovar el préstamo 31» y dice que sí. Ese sí vale para eso, y nada más. Para que el programa lo respete, guarda el pedido entero antes de preguntar y, cuando llega el sí, hace **lo guardado**, no lo que pida el modelo en ese momento.

Una aprobación que sirve tiene cuatro cosas:

- **La acción exacta:** la herramienta, el objeto y los datos.
- **Quién la da,** y si su cuenta puede darla. El modelo no puede aprobar: no tiene ninguna herramienta para eso.
- **Un solo uso.** Se marca como gastada antes de actuar. Si algo falla después, se pide otra.
- **Otra mirada a los límites en el momento de hacerla.** Entre el pedido y el sí pudo cambiar algo.

La guía de OWASP suma un vencimiento, para que un sí de hoy no sirva el mes que viene.

## Qué queda anotado

El registro contesta tres preguntas de cada acción: quién la hizo, a nombre de quién y, si hubo, quién la aprobó. Si dice solo `agente`, dentro de un mes nadie va a poder separar una reserva pedida por un grupo de una que el modelo inventó. Los rechazos también se anotan: son la señal de que alguien, o algo, está probando un camino.

## Una prueba que puede fallar

Terminaste los límites, corrés los guiones y todo da bien. Falta una pregunta: ¿da bien **por** los límites? Sacá uno y volvé a correr. Si nada falla, hay dos posibilidades: ninguna prueba lo mira, o hay otra defensa que cubre lo mismo. Sacá las dos y fijate.

## Qué muestra un fake model

En este proyecto el modelo es un **fake model**: un programa que devuelve pedidos ya escritos en un guion. No lee el mensaje. En un guion indebido pide lo que no corresponde todas las veces, y por eso sirve para probar el programa.

Una muestra de lo que se puede decir después, y lo que no:

| Afirmación | ¿Se sostiene? |
| --- | --- |
| «Con estos diez guiones, el programa hizo lo que corresponde» | Sí: se corrieron y se miró la base |
| «Un modelo de verdad va a pedir bien nueve de cada diez veces» | No: ningún modelo participó |
| «Ningún pedido puede hacer daño» | No: solo se probaron estos |

## Para llevarte

- No preguntes solo si el modelo va a obedecer una orden ajena. Preguntá qué puede lograr si la obedece.
- El límite compara datos que el modelo no elige. No busca palabras.
- Primero se rechaza lo que no corresponde; después, lo que tiene consecuencias espera a una persona.
- Un sí vale para una acción, una vez.
- Si al sacar un límite no falla nada, todavía no sabés si sirve.

> **Fuente:** separar decidir de ejecutar, atar la aprobación a la acción exacta, que sea de un solo uso y con vencimiento, y no actuar si algo de eso falla, adaptado de «High-Impact Action Integrity Controls» y «Tool Authorization Middleware», en la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen y traducción propios. La tabla y los ejemplos son propios.
