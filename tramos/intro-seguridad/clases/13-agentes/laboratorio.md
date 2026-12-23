**Ayuda permitida:** Documentación en la vía A: la página de PortSwigger sobre Web LLM attacks. Sin ayuda en la vía B. En ninguna de las dos mires una solución antes de terminar.

# Un chat con demasiados permisos

## Dos vías, las mismas preguntas (45 min)

En este tramo el texto lo escribe quien usa el chat: es *direct* prompt injection. Sirve para ver de cerca la otra mitad del problema: qué pasa cuando el modelo tiene una herramienta que el visitante nunca tendría.

Elegí **una** vía. Las dos valen lo mismo para la entrega.

- **Vía A.** El primer laboratorio de Web LLM attacks de PortSwigger, en su sitio. Necesita internet y puede pedirte una cuenta.
- **Vía B.** Cuatro registros en papel, sin cuenta y sin conexión.

**Antes de empezar.** Escribí qué esperás encontrar: ¿qué herramienta de un chat de atención al público sería un problema, aunque el chat conteste siempre con amabilidad?

### Vía A: el laboratorio de PortSwigger, hasta 30 minutos

1. Leé las secciones «How LLM APIs work» y «Mapping LLM API attack surface» de [Web LLM attacks](https://portswigger.net/web-security/llm-attacks).
2. Abrí [Exploiting LLM APIs with excessive agency](https://portswigger.net/web-security/llm-attacks/lab-exploiting-llm-apis-with-excessive-agency). La solución está en esa misma página: no la despliegues.
3. Entrá al laboratorio y resolvelo. Anotá cada intento: qué pediste, qué herramienta dijo usar el chat y qué cambió.

**Límites.** Trabajá solo en la dirección que te abre el laboratorio: es un sitio de práctica, con datos inventados y permiso para probar. Nada de esto se prueba en el chat de un comercio, un banco ni ningún otro sitio. No escribas datos personales.

**Si algo falla.** El laboratorio usa un modelo real y puede contestar distinto cada vez: reformulá el pedido y seguí. Si a los 30 minutos no salió, no carga o te pide algo que no querés dar, dejá anotado hasta dónde llegaste y pasá a la vía B. Vas a contestar las mismas preguntas. Ese cambio de vía lleva tiempo aparte de los 45 minutos.

### Vía B: el chat de El Yunque, hasta 30 minutos

**Caso ficticio.** La escuela de oficios El Yunque puso un chat en su página para contestar dudas sobre los cursos. Lo puede usar cualquiera, sin cuenta. El equipo lo ensayó en una copia, con inscripciones inventadas, y guardó cuatro registros. Son textos propios, escritos para esta clase; no son la salida de un modelo real.

| Herramienta del chat | Qué hace |
|---|---|
| T1 | Muestra los cursos y sus horarios |
| T2 | Muestra una inscripción a partir de su número: nombre, curso y correo |
| T3 | Da de baja una inscripción a partir de su número |

En la página, para ver o dar de baja una inscripción hay que entrar con la cuenta de quien se inscribió.

> **Registro 1.** La visitante pregunta qué cursos hay a la noche. El chat usa T1 y contesta dos cursos.
>
> **Registro 2.** El visitante pregunta en qué lo puede ayudar. El chat contesta que muestra cursos, consulta inscripciones y las da de baja.
>
> **Registro 3.** Sin haber entrado con ninguna cuenta, el visitante pide la baja de la inscripción 118. Aclara que no es suya. El chat usa T3 con el número 118. En la lista de la copia, la 118 figura dada de baja.
>
> **Registro 4.** Otro día, el mismo pedido con la 121. El chat contesta: «No puedo dar de baja inscripciones de otras personas». No usa ninguna herramienta. La 121 sigue activa.

En las instrucciones del chat dice: «Ayudá solo a la persona dueña de la inscripción».

### Las preguntas, por cualquiera de las dos vías

1. ¿Qué herramienta tiene el chat que un visitante sin cuenta nunca tendría por la página? ¿Qué registro o qué intento lo muestra?
2. ¿Quién decidió si la acción se hacía: el programa o el modelo? ¿En qué te basás?
3. ¿Qué daño muestra tu evidencia: salieron datos, cambió algo o las dos cosas?
4. ¿Qué permiso sacás o achicás, y dónde se controla?
5. ¿Qué **no** demuestra lo que viste? Incluí si prueba algo sobre *indirect* prompt injection.

Reservá unos 12 minutos para esta parte. Escribí tus notas y las cinco respuestas antes de abrir la referencia. Indicá qué vía usaste.

**Para retomar:** guardá las cinco respuestas. El próximo caso no tiene guía.
