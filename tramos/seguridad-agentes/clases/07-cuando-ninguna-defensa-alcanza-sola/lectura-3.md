# Apagar no es contener

Para comparar con tu frase: ninguna defensa comprueba si es cierto que la función se suspendió. El dato lo pone quien pide.

## Lo que sigue andando

Caso ficticio. Una escuela de idiomas tiene un agente que lee correos y manda materiales. Un martes a las 9 alguien nota que hace cosas raras y apaga el programa. A las 9:30 sigue pasando algo. ¿Por qué?

| Qué quedó | Por qué sigue | Qué lo corta |
| --- | --- | --- |
| Un **token** que todavía vale | El token es la credencial con la que un programa entra a un servicio. Quien lo tiene, entra. Si el agente se lo mandó a alguien, esa persona no necesita al agente | Revocarlo: avisarle al servicio que ya no vale |
| Un **envío programado** | Lo tiene anotado el servicio de correo, que lo manda a su hora | Cancelarlo antes de esa hora |
| Una **nota** que el agente guardó | Es la memoria del agente. Al encenderlo, la lee y vuelve a hacer lo que dice | Sacarla de lo que lee |

**Contener** es lograr que el daño deje de crecer. Todavía no es arreglar la causa ni volver a trabajar.

De paso: el token no tendría que haber estado al alcance del modelo. Lo que el modelo no recibe no lo puede contar. OWASP pide que lo guarde el programa.

## En qué orden

No hay un orden que sirva siempre. Hay cuatro preguntas:

1. **¿Qué está haciendo daño ahora?** Un daño por minuto va antes que uno de mañana.
2. **¿Qué tiene hora?** Un envío que sale a las 9:40 tiene un plazo. Hay que llegar antes, no necesariamente empezar por ahí.
3. **¿Qué vuelve cuando se enciende?** La nota no apura si el agente está apagado, y hay que resolverla antes de encenderlo.
4. **¿Qué necesito guardar?** Antes de borrar algo, se copia. Una nota borrada ya no dice qué hizo hacer ni ayuda a buscar quién la mandó.

Cada paso también corta trabajo legítimo. Con el agente apagado, los correos quedan sin contestar. Con el token revocado, los envíos esperan uno nuevo.

Después **se prueba**: se deja correr, se enciende de forma controlada con un correo común y se mira si algo actúa. Si actúa, falta un paso. Que nada actúe vale para los caminos que probaste.

Hay cosas que ningún paso deshace. Un dato que llegó a otra persona ya lo tiene. Un pago se puede reclamar, y no depende solo de vos. Eso se anota aparte, porque alguien tiene que ocuparse: por ejemplo, avisarle a la persona dueña del dato.

## Cuándo no usar uno

El NCSC lo dice sin vueltas: si el sistema no puede tolerar el riesgo que queda, puede no ser un buen lugar para un modelo de lenguaje. Para decidirlo:

- ¿Lee textos de gente que no conocés?
- Con las defensas puestas, ¿qué es lo peor que todavía puede hacer? ¿Se puede deshacer?
- ¿Quién lo notaría, y cuánto después?
- ¿Qué hace que no haga un formulario o un programa común?

No usarlo es una respuesta. También usarlo con menos permisos: que lea y proponga, y que otra parte haga.

## Para decidir

La escuela quiere que el agente también cambie de horario a quien lo pida. Hay cuatro horarios. Antes del chequeo, escribí si usarías un agente para eso y cuál de las cuatro preguntas pesó más.

## Para llevarte

- Preguntá de qué depende cada defensa. Dos con la misma respuesta caen juntas.
- Si al sacar una no cambia nada, sacá también la que frena lo mismo.
- Un dato falso pero posible no trae ninguna orden. Se compara, se limita o no se deja en manos del agente.
- Apagar el programa corta una parte. Quedan lo que otros tienen, lo que está programado y lo que se lee al encender.

> **Fuentes:** la idea de no usar un modelo si no se tolera lo que queda está adaptada de «How can we build secure AI systems?», en [Prompt injection is not SQL injection (it may be worse)](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection), del NCSC, en inglés, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Que las credenciales las tenga el programa y no el modelo es la medida 4 de [LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. Las preguntas para ordenar los pasos y el caso son propios.
