# Una observación que se pueda usar

## Leer el modelo de otra persona (10 min)

Tu proyecto del tramo es el modelo de amenazas de un sistema cotidiano. Lo validás vos. Para encontrar lo que falta, conviene leerlo como si fuera de otra persona. Se practica primero con modelos ajenos y después con el propio.

Se lee en dos revisiones. Cada una mira una mitad, para no buscar todo a la vez:

| | Qué mira | Preguntas |
|---|---|---|
| **Revisión 1** | El diagrama y las filas de amenazas | ¿El dibujo coincide con cómo funciona el sistema? ¿Cada fila habla de algo que está en el dibujo? ¿Lo que dice de los controles coincide con las constancias? |
| **Revisión 2** | El árbol, los controles y el informe de verificación | ¿Cada estado tiene una constancia? ¿Cada control se puede comprobar? ¿El informe dice qué no se sabe? |

### Cuatro partes

Una observación sirve si quien la recibe puede hacer algo sin preguntarte nada:

1. **Dónde.** El código: F3, fila 5, rama 2.1.
2. **Qué vi.** El hecho, sin adjetivos.
3. **Por qué importa.** La constancia o la regla, y qué decisión cambia.
4. **Qué pido**, con una etiqueta: **Hay que corregir**, **Falta aclarar** o **Sugerencia**.

«La parte de los controles está floja» no dice nada de eso. Esta sí: «*Fila 6.* Dice que hay control porque se les pidió a todos que cierren la sesión. Ninguna constancia muestra que se cumpla, y así la fila parece resuelta. *Hay que corregir:* pasarla a "No consta"».

Hablá del texto, no de quien lo escribió. No lo reescribas vos: señalá y dejá que decida. Y anotá al menos una cosa que esté bien, con su razón, para que no la cambien sin querer.

### Si las dos revisiones no coinciden

1. **Mirá si hablan de lo mismo.** A veces una mira el dibujo y otra, el árbol.
2. **Si una constancia lo decide, manda la constancia.** No se vota y no gana quien tiene más experiencia.
3. **Si falta el dato, queda como pregunta abierta**, y se anota a quién habría que preguntarle.
4. **Si las dos se sostienen, decide quien escribió el modelo** y anota por qué.

### Sin datos de nadie

- Para revisar un modelo **no hacen falta** contraseñas, capturas, listas verdaderas ni entrar al sistema. Si dudás de qué muestra una pantalla, preguntá qué columnas tiene.
- Si encontrás el dato de una persona, **no lo copies** en tu observación. Decí en qué lugar está y pedí que lo saquen antes de seguir.
- Leer un modelo no da permiso para probar nada (clase 4).
- El proyecto se publica. Si el sistema existe, sacá lo que permita ubicarlo, o usá uno inventado.

**Caso ficticio.** Un taller de cerámica anota las clases en una planilla. Consta: **a.** la profesora y una ayudante la abren con su cuenta; **b.** tiene nombre, correo y horario; **c.** no consta quién puede borrar filas; **d.** se copia los viernes y nadie recuperó nada desde ese backup. El modelo de amenazas recibió estas observaciones:

1. «El diagrama no se entiende bien.»
2. «Fila 3: dice que alguien puede leer el teléfono de un alumno. La planilla no tiene teléfonos (b). Hay que corregir: cambiarla por el correo o sacarla.»
3. «Hay que corregir: yo usaría otro programa para la planilla.»
4. «¿Me pasás una captura de la planilla llena, así veo qué muestra?»
5. Una revisión pide sacar la fila «la planilla se pierde», porque hay backup. La otra pide dejarla.

Sin ayuda: decidí cuáles se pueden usar como están y reescribí las que no. Resolvé la 5. Guardá la hoja: el chequeo vuelve sobre este caso.

## Para llevarte

- Un rol se reconoce por sus tareas. Un puesto puede juntar varios, y un marco se cita con su versión.
- NICE y ECSF no se corresponden uno a uno: decí en qué se parecen y qué queda afuera.
- Una observación dice dónde, qué, por qué y qué pide.
- Entre dos revisiones no se vota: se mira la constancia.

> **Fuentes:** qué mirar está adaptado de [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), sección «Review and Validation», de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Explicar el porqué, hablar del texto y no de la persona, y poner etiquetas, de [How to write code review comments](https://google.github.io/eng-practices/review/reviewer/comments.html); que los hechos pesen más que las opiniones y que el acuerdo quede anotado, de [The Standard of Code Review](https://google.github.io/eng-practices/review/reviewer/standard.html). Las dos son de Google, en inglés, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es), y hablan de revisar código. Cambios: traducción, adaptación a modelos de amenazas, reparto en dos revisiones, reglas sobre datos y caso propios.
