# ¿Una llamada o un agente?

Para comparar con tus notas de la lectura 2: el paso 2 no la frena porque la lista se reordena y quien instala nota el error; 10 de 40 es 25 %, contra 50 %. No la hace solo porque hay que mirar tres páginas, no un dato. Entonces el modelo propone.

## Un dato más: el recorrido

Que un modelo haga o proponga una tarea no quiere decir que haga falta un agente. Hay algo más simple: el programa junta lo que hay que leer, se lo manda al modelo **una sola vez** y recibe una respuesta. Eso es **una llamada** (*a call*).

Para elegir, mirá el **recorrido**: qué hay que leer para hacer la tarea.

- **Fijo:** se sabe antes de empezar. Puede ser un archivo o cinco. **Una llamada.**
- **Depende:** lo que se lee primero dice qué leer después, y no siempre es lo mismo. **Un agente.**

El agente tiene más vueltas: cuesta más, y un error del principio se arrastra. Se usa cuando el recorrido lo pide.

Quedan cuatro maneras de resolver un trabajo, cada una con el dato que la justifica:

| Quién | El dato que lo justifica |
| --- | --- |
| **Una regla** | Lo que decide está en campos fijos |
| **Una llamada** | Hay que interpretar un texto, y se sabe de antemano cuál |
| **Un agente** | Qué leer después depende de lo que se encontró |
| **Una persona** | No se deshace, nadie lo notaría, o comprobar cuesta casi lo mismo |

No justifican nada: que la tarea sea larga, que tenga muchos pasos, que el texto sea difícil o que el modelo sea nuevo.

## Quién mira, y cuándo

El centro de ciberseguridad británico, el NCSC, nombra tres grados de control sobre un agente. En inglés se llaman *in the loop*, *on the loop* y *out of the loop*: una persona aprueba cada acción antes; una persona mira lo que pasa y puede intervenir; o el agente actúa sin que nadie revise. En la práctica vas a compararlos con «propone» y «la hace».

## Para decidir sin ayuda

Caso ficticio. El teatro fijó 50 %. Anotá quién se ocupa de cada una, con qué dato, y si es una llamada o un agente:

- **Averiguar por qué una cuenta quedó bloqueada.** 25 minutos; comprobarlo, 3: se abre el renglón que lo muestra. Según el primer registro, se mira el correo, la puerta o el teléfono. Solo se lee. Si la causa está mal, la persona vuelve a bloquearse y llama.
- **Borrar las cuentas de quienes ya no trabajan.** 10 minutos; comprobarlo, 1. Con la cuenta se borran sus archivos, y no hay copia.
- **Contestar a quién llamar según el sector que figura en el aviso.** Hay una tabla con sector y teléfono.

## Para llevarte

- Mirá la tarea, no lo bien que está escrita la respuesta.
- «¿Quién lo notaría?» incluye lo que falta. Si la respuesta es nadie, le toca a una persona.
- El umbral se fija antes de mirar las tareas.
- Regla, llamada, agente o persona: cada elección lleva un dato del trabajo, y otro que la daría vuelta.

> **Fuente:** los tres grados de control, de «Set the right level of oversight» en [Managing the cyber risk of agentic AI](https://www.ncsc.gov.uk/sites/default/files/2026-08/Managing-the-cyber-risk-of-agentic-AI_0.pdf), del National Cyber Security Centre del Reino Unido, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Que un agente sirve cuando no se puede escribir un recorrido fijo, y que cuesta más y puede acumular errores, de [Building effective agents](https://www.anthropic.com/research/building-effective-agents), de Anthropic, en inglés, que solo se enlaza. Cambios: traducción y resumen con palabras propias. La tabla y los casos son propios.
