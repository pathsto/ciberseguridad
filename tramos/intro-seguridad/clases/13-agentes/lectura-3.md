# Qué permiso se saca

## La cancha de El Rebote (10 min)

Diseñá suponiendo que alguna vez el modelo le va a hacer caso a un texto ajeno. Entonces no preguntes «¿se dará cuenta?». Preguntá «¿con qué se encuentra?».

Hay cuatro cambios posibles. Van del más firme al que más depende de una persona:

1. **Sacar.** La herramienta que la tarea no usa se desconecta.
2. **Achicar.** La herramienta hace o muestra solo lo que la tarea necesita. En vez de la ficha entera, un número y un estado.
3. **Fijar.** Lo que no hace falta que decida el modelo lo pone el programa: el destinatario, el texto, el formato.
4. **Pausar.** Una persona aprueba cada acción y ve lo que se va a hacer: el texto completo y a quién le llega. Un resumen escrito por el agente no alcanza. Y quien aprueba cien por día termina mirando poco.

**La regla tiene que estar fuera del modelo.** «No mandes teléfonos», escrito en el prompt, es un pedido. Un programa que rechaza cualquier otro destinatario es un control. Se comprueba intentando la acción prohibida, en una copia y con datos inventados, y viendo que el programa la rechaza. Que el agente no lo haya intentado en cincuenta pruebas dice otra cosa: que esas veces no lo intentó.

Las líneas en el prompt y los filtros de frases sirven como ayuda. Bajan la probabilidad y no reemplazan a los cuatro cambios.

**Lo que queda guardado vuelve a leerse.** Si el agente guarda notas, o escribe en una lista que lee otro agente, el texto ajeno viaja con ellas. Las condiciones se buscan en el recorrido completo, no en un agente por vez.

**Caso ficticio.** La cancha de pádel El Rebote recibe mensajes de cualquiera. Un agente los lee y contesta qué horarios hay libres. La reserva la anota el encargado. El agente tiene conectado:

- **a.** Leer el mensaje que acaba de llegar. No ve los de otras personas.
- **b.** Leer la agenda completa: horario, nombre y teléfono de quien reservó.
- **c.** Responder en ese mismo chat. El programa no deja elegir otro destinatario.
- **d.** Borrar y mover reservas.
- **e.** Buscar en internet con las palabras que elija.

El encargado dice: «La agenda está a salvo, porque el agente solo le puede contestar a quien escribió».

Sin ayuda: marcá qué condición cumple cada herramienta. Decidí cuál sacás, cuál achicás y cuál dejás, y con qué razón. Contestale al encargado. Por último, escribí qué puede salir mal aun con tus cambios. Guardá la hoja: el chequeo vuelve sobre este caso.

## Para llevarte

- Un agente lee órdenes y datos en el mismo texto. Buscá quién escribió cada parte, no dónde está guardada.
- Texto ajeno, datos reservados y salida: con las tres, los datos se pueden ir. Con texto ajeno y una acción, algo puede cambiar.
- Sacá, achicá, fijá o pausá. La regla va en el programa, no en un pedido al modelo.
- Ningún cambio lo resuelve del todo. Escribí qué queda.

> **Fuentes:** adaptado de [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/) y de [LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), de OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es): dar solo las herramientas, funciones y permisos necesarios, controlar fuera del modelo, aprobar viendo la acción exacta, el cansancio de quien aprueba y las notas que se vuelven a leer. Cambios: traducción, síntesis, el orden de los cuatro cambios y el caso. Diseñar para limitar el daño también es lo que recomienda el [NCSC](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection), [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).
