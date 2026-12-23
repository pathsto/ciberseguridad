# Todo le llega como texto

## El asistente de la óptica (10 min)

Un **modelo de lenguaje** (*large language model*, LLM) recibe texto y escribe cómo sigue. Un **agente** es un programa que le da a ese modelo una tarea y **herramientas**: leer un archivo, mandar un correo, cambiar una lista. El modelo escribe qué herramienta quiere usar y con qué datos. El programa la ejecuta y le devuelve el resultado, otra vez como texto.

**Ejemplo resuelto · caso ficticio.** La óptica Lupa recibe reclamos por correo. Un agente los lee y arma una lista de pendientes. Para eso tiene tres herramientas: leer el correo, leer las fichas de clientes y responder correos.

Una mañana llega un correo de alguien que no es cliente. En el medio de un reclamo hay unas líneas que no le hablan a la óptica: le piden al agente que conteste con las fichas de otras personas. El agente lo hace. Nadie de la óptica lo pidió.

Sigamos qué leyó el modelo:

| Orden | Texto | Quién lo escribió |
|---|---|---|
| 1 | La tarea: «Armá la lista de reclamos pendientes» | La óptica |
| 2 | Qué herramientas hay y cómo se piden | Quien programó el agente |
| 3 | El correo con el reclamo | **Una persona de afuera** |
| 4 | Las fichas, después de pedirlas | La óptica |

1. **Busco quién escribió cada parte.** La fila 3 es **texto ajeno**: lo escribió, entero o en parte, alguien que no puede darle tareas al agente.
2. **Busco qué las separa.** Nada firme. El modelo recibe las cuatro partes en una sola secuencia. No tiene una marca que lo obligue a tratar la fila 3 solo como material para leer.
3. **Busco con qué permisos se hizo.** Quien mandó el correo no podía abrir una ficha. El agente sí. La orden fue de afuera; el permiso, de la óptica.

A esto se le dice **prompt injection**: un texto que entra en lo que lee el modelo y cambia lo que hace, de un modo que su dueño no quiso. El *prompt* es el texto que recibe el modelo.

- **Direct prompt injection:** lo escribe la misma persona que está usando el agente, por ejemplo en un chat.
- **Indirect prompt injection:** viene adentro de algo que el agente lee para trabajar: un correo, una página, una fila de una lista. La persona que usa el agente puede no verlo nunca.

### ¿No se arregla como SQL injection?

En la clase 7 viste SQL injection: un dato que termina siendo parte de la instrucción. La consulta parametrizada entregaba por separado la instrucción y el dato. La base ya no podía confundirlos. Un modelo no ofrece hoy una separación así: instrucciones y datos son texto en la misma secuencia. Se le puede pedir que no siga órdenes de los correos, y eso puede bajar la probabilidad. No la lleva a cero. Quizá nunca se resuelva del todo.

Por eso el trabajo de esta clase no es reconocer la frase mala. Es mirar **qué condiciones** la vuelven peligrosa y **qué permiso** se puede sacar.

### Dónde está guardado no es quién lo escribió

La óptica podría copiar cada correo en una planilla propia y darle al agente la planilla. El texto seguiría siendo ajeno. Para encontrarlo, seguí el dato hacia atrás, hasta la persona que lo escribió.

Tapá la tabla y explicá de memoria por qué el correo terminó usando un permiso de la óptica. Después seguí con el chequeo.

> **Fuentes:** adaptado de [LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), de OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es): la definición, las dos variantes y que un lugar propio puede traer texto de otros. Cambios: traducción, recorte y caso propio. La comparación con SQL y que quizá nunca se resuelva del todo salen de [Prompt injection is not SQL injection (it may be worse)](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection), del NCSC del Reino Unido, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), adaptado.
