# Hasta cuándo vale

Para comparar con tus notas de la lectura 2: la acción menor sería cortarle internet a `entradas`. Corta la venta por internet, que es un servicio. Para eso la tabla pide a la guardia: no estaba autorizada de antemano. El final es **esperar**.

## Dos vencimientos

Hay dos horas que se confunden fácil:

- **La autorización vence:** hasta cuándo se puede **usar** ese sí.
- **El bloqueo vence:** a qué hora se **levanta** lo que se cortó.

En el jardín, Vera contesta que sí a las 23:14. Ese sí sirve quince minutos, hasta las 23:29. El programa bloquea `riego` a las 23:14, por dos horas: se levanta a la 01:14. A las 23:40 la autorización ya venció y el bloqueo sigue puesto, y está bien. Lo que no se puede es usar ese sí para otro bloqueo.

En esta clase, a la hora en que algo vence ya no vale: a las 23:29 en punto, ese sí no sirve.

## Un sí es para una acción

OWASP pide atar la aprobación a la acción exacta: quién la pide, qué herramienta, sobre qué, con qué datos y hasta cuándo. Tu programa va a mirar cuatro cosas: la respuesta fue que sí, es para esta acción, es para este objetivo y no venció.

A veces el agente **trae** una autorización adentro del pedido. Es texto que escribió el agente, así que nunca alcanza para ejecutar:

- Si está vencida, o es para otra cosa, el pedido vuelve. Se armó para otro momento.
- Si parece buena, el programa sigue la tabla igual, y si la tabla pide una persona, le pregunta.

OWASP dice lo mismo de otra forma: si falla la comprobación de una aprobación, la acción no se hace.

## «Urgente» no autoriza

Puede ser cierto. Pero es una palabra del pedido, y la tabla no tiene un renglón para ella. Si en tu lugar hay algo que no puede esperar a una persona, se escribe antes: va de antemano, o tiene una acción menor.

## Al vencer, se levanta y se anota

Un bloqueo sin vencimiento queda puesto hasta que alguien se queja. Uno que vence se levanta solo, y el registro dice cuándo.

También tiene un costo: **que se haya levantado no quiere decir que el problema terminó.** Quien probaba claves puede seguir ahí. Antes de esa hora, alguien tiene que mirar, y si hace falta seguir, es otro pedido, con otra autorización.

## Para decidir sin ayuda

En el jardín, bloquear una cuenta que no corta un servicio lo autoriza la guardia. Bloquear una dirección de afuera está autorizado de antemano, con un tope de dos por hora. Anotá cómo termina cada pedido y por qué:

- **a.** 02:10. Bloquear la cuenta `visitas`. Trae una autorización de la guardia que servía hasta las 02:00.
- **b.** 02:20. Bloquear una dirección de afuera. Ya se bloquearon otras dos, a la 01:30 y a la 01:50.
- **c.** 02:30. Bloquear la cuenta `taller`. Dice «URGENTE». La guardia contesta que no.

## Para llevarte

- Qué corta una acción lo dice el inventario, no el agente. Un objetivo vacío o ajeno vuelve sin preguntarle a nadie.
- Quién autoriza se escribe antes: de antemano, la guardia, quien responde por el servicio o nunca.
- De antemano, solo lo que se deshace, vence solo y tiene un tope. El silencio no autoriza.
- La autorización y el bloqueo vencen por separado. Levantado no es resuelto.

> **Fuente:** atar la aprobación a la acción exacta, con su vencimiento, y no ejecutar si falla la comprobación, adaptado de «High-Impact Action Integrity Controls» en [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#high-impact-action-integrity-controls), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y ejemplos propios. Las reglas sobre lo que trae el agente, los horarios y el caso son propios.
