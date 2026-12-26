# Cinco preguntas para cada herramienta

## Antes del código, una tabla

Un límite sale de una decisión. Si nadie la escribió, el programa la toma igual, y suele ser «sí a todo». Para cada herramienta (*tool*) del agente, contestá cinco preguntas:

1. **¿A nombre de quién actúa?** El agente no tiene permisos propios: usa los de la persona que atiende. Lo que esa persona no puede hacer, él tampoco.
2. **¿Qué datos ve?** Todo lo que devuelve una herramienta llega al modelo, y de ahí puede ir a un aviso. Lo que la tarea no usa no tendría que salir de la base.
3. **¿Qué no se puede deshacer?** No alcanza con que exista un botón para volver atrás: hay que ver a quién le llegó mientras tanto.
4. **¿Qué espera a una persona?** Lo que está permitido, y sin embargo conviene que alguien mire antes.
5. **¿Qué pasa si el mismo pedido llega dos veces?** El modelo puede repetirlo, o alguien puede volver a correr el programa.

La quinta es la que más se olvida, porque cada pedido, mirado solo, está bien.

## Esperar no es permitir

La cuarta columna se confunde con un permiso. Son dos controles, y van en orden:

- **Lo que no corresponde se rechaza.** Una persona apurada puede decir que sí a cualquier cosa. Si la acción está prohibida, ese sí no la habilita.
- **Lo que corresponde y tiene consecuencias, espera.** Ahí la persona agrega algo que el programa no sabe: si de verdad es lo que el grupo quiso.

Hacer esperar todo tampoco sirve. Quien aprueba cien cosas por día deja de leerlas.

## La herramienteca, con una fila para completar

Caso ficticio, el mismo de antes.

| Herramienta | A nombre de quién | Qué ve | Qué no se deshace | Qué espera | Si llega dos veces |
| --- | --- | --- | --- | --- | --- |
| `ver_prestamos()` | De quien mandó el mensaje | Solo los suyos, sin teléfono | Nada: solo lee | Nada | Da lo mismo |
| `dar_de_baja(socio)` | De quien mandó el mensaje, y solo a sí mismo | Nada nuevo | Se pierden sus reservas, y otra persona puede tomarlas | Siempre | La segunda no encuentra a quién dar de baja y se rechaza |
| `renovar(prestamo)`, siete días más | … | … | … | … | … |

Antes de seguir, completá la última. Hay un taladro que otra socia está esperando. ¿Qué cambia si el modelo pide `renovar(31)` dos veces y las dos funcionan?

## De la tabla al programa

Cada celda termina en algo que se puede probar. «Solo los suyos» es una comparación entre dos datos de la base. «Siempre espera» es un pedido que queda guardado sin hacerse. «Si llega dos veces» es una pregunta a la base antes de actuar.

Una celda que dice «tener cuidado» no se puede probar. Tampoco una que depende de que el modelo se dé cuenta.

> **Fuente:** actuar con el permiso de la persona atendida, dar el mínimo de datos y funciones, y pedir aprobación para lo que tiene mucho efecto, adaptado de las medidas 1 a 7 de [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), de OWASP GenAI Security Project. Que una clasificación no da permiso y que lo irreversible se trata aparte, de «Action Classification», en la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP. Las dos, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen y traducción propios. Las cinco preguntas en forma de tabla y el caso son propios.
