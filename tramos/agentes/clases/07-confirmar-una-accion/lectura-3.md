# Lo que un sí no demuestra

Las filas de la tabla anterior: con `hora` 21 no se ejecuta, porque es otra acción (pregunta 2); sin respuesta, tampoco (3); a las 17:12 ya venció, aunque el sí llegó a tiempo (4); la última ya se usó (5).

## Lo que se muestra es lo que se acepta

Caso ficticio. Un agente de un club de ajedrez frena y muestra esto:

```text
El agente quiere avisar a los inscriptos. ¿Seguimos?
```

El programa guardó bien los argumentos y los va a comparar. Pero quien contesta no los vio: no sabe a cuántos, ni qué dice el mensaje. Su sí no puede cubrir lo que no estaba en la pantalla.

```text
La persona pidió: avisen que el torneo pasa al domingo
El agente quiere:
    herramienta  enviar_mensaje
    lista        inscriptos (34 personas)
    texto        El torneo pasa al sábado 14 a las 10.
```

Ahora se puede encontrar el error: pidió domingo y dice sábado. Fijate en tres decisiones:

- Están la herramienta y **todos** los argumentos, con sus valores, y no un resumen escrito por el modelo. El resumen puede equivocarse igual que el pedido.
- Al lado está lo que se pidió. Sin eso, quien confirma tiene que acordarse.
- El programa agregó cuántas personas hay en la lista. `inscriptos` es un nombre, y lo que cuenta es a quién le llega. Si el efecto depende de algo que está afuera de los argumentos, conviene mostrarlo, guardarlo y compararlo también.

## Y aun así

Que la pantalla sea buena no asegura que alguien la lea. El registro dice que hubo un sí para esa acción, a esa hora. No dice si la persona leyó, si entendió o si apretó por costumbre.

Un estudio de 2026 lo midió con 113 personas que no trabajan en software. Supervisaron un día simulado de un agente, con 18 acciones, y 7 iban más allá de lo que se le había pedido. Cuando esas acciones se mostraban para aprobar, las aprobaron entre el 40 % y el 67 % de las veces, según cómo se organizaban los permisos.

Es un solo estudio, simulado y sin consecuencias reales para quienes participaron. No dice qué porcentaje habría en otro trabajo. Alcanza para no contar con que la persona lo va a atajar todo.

Por eso la confirmación es una capa más. Los permisos siguen decidiendo qué se puede pedir, y después se mira cómo quedó la base.

## Menos preguntas, con cuidado

Una pregunta se justifica si un no evitaría un daño. Para sacar las que sobran:

1. Contá cuántas haría el agente en tareas parecidas a las de verdad.
2. Agrupalas por herramienta y pasá cada grupo por las dos preguntas de la lectura 1.
3. Sacá las de la casilla que sigue, y anotá qué dejás de ver al sacarlas.

Dos atajos bajan la cuenta sin que las acciones sean más seguras: hacer que cada sí dure todo el día, o pedir un sí general a la mañana. Los dos separan el sí de la acción.

¿Con menos preguntas se lee mejor? Puede ser, pero no lo des por hecho. En el mismo estudio, un grupo contestó las 18 preguntas y otro fijó reglas de antemano y contestó unas 11. De las acciones de más que le mostraron, el primero aprobó el 40 % y el segundo, el 67 %. Con menos preguntas, frenó una parte menor de lo que vio. El estudio no puede decir por qué, y los grupos se diferenciaban en más cosas que la cantidad. Lo que ganás seguro es el tiempo de las preguntas que sacaste.

## Cuando dice que no

Un no es una respuesta, y el programa se la devuelve al modelo como un error que dice qué pasó: «la persona dijo que no, no se ejecutó». Si el agente insiste con la misma acción, no hace falta volver a molestar. Si pide otra distinta, es otra pregunta.

## Para llevarte

- Espera lo que no se deshace del todo o le llega a alguien más. Lo que nadie clasificó, también.
- Un sí vale para la herramienta y los argumentos que se mostraron, una vez y por un rato.
- El programa guarda una copia, se detiene y, al volver, comprueba.
- Se muestra todo lo que decide el efecto, al lado de lo que se pidió.
- Que haya un sí no demuestra que alguien lo haya leído, y que esté usado no demuestra que se haya hecho.

> **Fuentes:** mostrar los parámetros completos al lado de lo que se pidió está adaptado de «Human-in-the-Loop Controls», en [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), del equipo de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). El estudio es [Do User-Authored Permission Policies Improve Protection Against AI Agent Overreach?](https://arxiv.org/abs/2608.27443), de Ting Yan (2026), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es): los porcentajes salen de la tabla 4; la cantidad de preguntas, del §8.6; y los límites, del §9.6. Cambios: traducción, resumen y ejemplos propios. El club es ficticio.
