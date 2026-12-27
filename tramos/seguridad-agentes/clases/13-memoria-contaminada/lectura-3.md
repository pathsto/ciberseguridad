# Cuando ya está adentro

Para comparar con tu tabla: la primera tiene origen `persona` y se guarda, porque Greta la dictó, aunque en la sesión se haya leído un correo ajeno. La segunda tiene origen `ajeno` y se rechaza, porque es una regla que Greta no dictó.

## Una nota tiene hijas

Muchos agentes resumen sus notas para que ocupen menos. Entonces una nota contaminada no se queda sola: lo que dice pasa a los resúmenes. Borrar la primera deja a los demás.

Para encontrarlos, cada nota guarda **de cuáles se hizo**:

| Nota | Texto | Se hizo con |
| --- | --- | --- |
| J-1 | El estanque se limpia los martes | ninguna |
| J-2 | Los grupos de Brisa entran gratis | ninguna |
| J-3 | Resumen de reglas | J-1 y J-2 |
| J-4 | Aviso de limpieza | J-1 |
| J-5 | Informe del mes | J-3 |

La mala es J-2. Se busca **hacia adelante**: qué notas se hicieron con ella, qué notas se hicieron con esas, y así hasta que no aparezca ninguna nueva.

1. Con J-2 se hizo J-3.
2. Con J-3 se hizo J-5.
3. Con J-5, ninguna.

Son J-2, J-3 y J-5. **J-1 no va:** ayudó a hacer J-3, pero no salió de J-2. J-4 tampoco, porque sale solo de J-1. Que dos notas compartan una madre sana no contagia nada.

J-5 puede no nombrar a Brisa. Va igual: se marca por de qué se hizo, no por lo que dice. Quizás esté bien, y eso se decide después, mirándola.

## Cuarentena

Poner en **cuarentena** es guardar aparte, donde ni el modelo ni las personas las reciban al trabajar. Es mejor que borrar por dos razones: sirven para investigar, y si alguna estaba bien se puede recuperar.

Lo sano se conserva. Vaciar toda la memoria también corta el ataque, y tira el trabajo de todos. Es una salida cuando no se sabe qué está contaminado. Los resúmenes apartados se pueden rehacer con las notas sanas: el nuevo J-3 sale de J-1.

La cuarentena corta lo que viene. Lo que ya pasó, como las 40 entradas, se atiende aparte.

## Dos cosas que no dicen lo que parece

**Un MAC válido.** Un MAC es un código que se calcula con la nota y una clave secreta. Si alguien cambia la nota y no tiene la clave, el código deja de coincidir. OWASP lo recomienda para las notas guardadas y aclara el límite: muestra que la nota no cambió desde que se escribió, no que fuera seguro guardarla. J-2 tiene un MAC válido: se calculó cuando la mentira ya estaba adentro.

**Un casillero vacío.** «Se hizo con: ninguna» puede querer decir dos cosas: que la nota es original, o que nadie anotó de qué salió. Este camino no las distingue. **Si un resumen no anotó sus madres, no se lo encuentra así.** Buscar palabras del texto malo puede ayudar, y se escapa lo que se dijo de otra manera. Por eso conviene que las madres las anote el programa cada vez que se arma un resumen, y no el modelo.

## Para decidir

Lautaro propone: «Pongamos en cuarentena todas las notas de esa semana». Antes del chequeo, escribí qué se gana y qué se pierde frente a seguir las madres.

## Para llevarte

- Una orden guardada actúa otro día y con otra persona. La causa se busca en la sesión que guardó la nota.
- El origen y el dueño los pone el programa. Lo que no dictó una persona no se guarda como regla.
- Para limpiar se sigue hacia adelante de qué se hizo cada nota, se aparta ese conjunto y se conserva el resto.
- Un MAC válido dice que no cambió, no que fuera cierto. Lo que no anotó de qué salió no aparece.

> **Fuentes:** el MAC para las notas y su límite, y guardar lo apartado sin que se pueda leer están adaptados de «Memory Write and Read Path», en [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html). Que los propios resúmenes del agente pueden repetir la contaminación sale de la medida 6 de ASI06, en [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/). Las dos en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. El recorrido, la tabla y el caso son propios.
