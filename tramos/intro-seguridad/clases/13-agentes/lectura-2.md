# Tres condiciones juntas

## Cómo salieron las fichas (10 min)

En 2025, Simon Willison le puso nombre a la combinación que permite robar datos con un agente: ***lethal trifecta***, la «tríada letal» del título. Son tres condiciones a la vez:

| Condición | Pregunta | En la óptica Lupa |
|---|---|---|
| **Texto ajeno** | ¿Lee algo que pudo escribir alguien de afuera? | Los correos |
| **Datos reservados** | ¿Puede leer algo que no tiene que salir? | Las fichas y los reclamos de otras personas |
| **Salida** | ¿Puede hacer que algo llegue afuera? | Responder correos |

Es un AND, como los de la clase 12: para que un texto ajeno se lleve datos por medio del agente hacen falta las tres. Si sacás una de verdad, ese camino se corta.

Cada condición puede cumplirse por más de una herramienta, y una herramienta puede cumplir dos. Por eso se revisan de a una.

### La salida que no parece salida

«No manda correos» no quiere decir «no tiene salida». También sale un dato si el agente puede:

- **Escribir en un lugar que otros ven:** una página, una carta, un comentario público.
- **Pedir una dirección de internet que él mismo escribe.** El pedido le llega a quien administra ese sitio, y en la dirección puede ir escrito un dato.
- **Dejar un texto que alguien abre después.** Si la pantalla carga sola una imagen de internet, hace un pedido como el anterior. Un enlace espera a que alguien haga clic.
- **Contestarle a quien escribió.** La respuesta le llega a quien mandó el texto ajeno, o a la dirección que esa persona haya puesto.

### Con dos también puede haber daño

La lethal trifecta describe un daño: que salgan datos. Hay otro que necesita menos: **que algo cambie**. Alcanza con texto ajeno y una herramienta que modifique algo. Si el agente de Lupa pudiera borrar turnos, un correo podría hacer que los borre, sin ver ninguna ficha.

Entonces, para cada agente, hacé dos preguntas:

1. **¿Pueden salir datos?** Buscá las tres condiciones.
2. **¿Puede cambiar algo que importe?** Buscá texto ajeno y una acción. Que el resultado venga torcido también cuenta, si alguien decide con él.

Que estén las condiciones no dice que haya pasado. Dice que, si el modelo le hace caso a un texto, nada más lo frena.

**Completá una razón.** Lupa piensa quitarle al agente la herramienta de responder correos. La lista de pendientes la seguiría viendo solo el personal, en una pantalla que muestra texto y no carga imágenes ni abre enlaces. Terminá esta frase en tu hoja: «Con ese cambio, un correo ya no puede llevarse fichas por medio del agente, pero igual revisaría la lista, porque…».

> **Fuentes:** solo enlace y paráfrasis: Simon Willison, [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) (16 de junio de 2025), en inglés, sin licencia abierta declarada. De ahí salen el nombre, las tres condiciones y varias salidas: un pedido a una dirección, una imagen, un enlace. Que con texto ajeno y una acción también haya que evaluar el riesgo está adaptado de [LLM01:2026](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El caso y las dos preguntas son propios.
