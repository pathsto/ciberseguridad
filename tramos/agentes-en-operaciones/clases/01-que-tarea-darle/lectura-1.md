# Tres preguntas antes de dar el trabajo

## Que esté bien escrito no dice nada

Un **agente** es un programa donde un modelo de lenguaje elige los pasos: pide leer algo, mira qué volvió y con eso decide qué pedir después. Contesta con frases ordenadas y seguras. Las escribe igual cuando acierta y cuando se equivoca, así que el tono no sirve para saber cuál de las dos pasó.

Por eso, antes de darle una tarea, conviene mirar la tarea y no la respuesta. Tres preguntas:

| Pregunta | Qué se anota | Qué no vale |
| --- | --- | --- |
| **¿Cuánto cuesta comprobarla?** | Los minutos de hacerla a mano y los de comprobar que quedó bien | «Se ve enseguida» |
| **¿Quién notaría un error?** | Alguien que se daría cuenta **aunque nadie se siente a comprobar**, y por qué | «Quien lo revise» |
| **¿Se puede deshacer?** | Cómo se vuelve atrás, y si queda un daño en el medio | «Casi nunca falla» |

La segunda es la que más se saltea. Un error puede ser de dos clases: algo que está y está mal, o algo que **falta**. Lo que está mal se puede mirar. Lo que falta no aparece en el resultado, y hay que buscarlo en otro lado.

## Un caso resuelto

Caso ficticio. Un teatro de títeres tiene dos tareas de seguridad y quiere dárselas a un modelo.

**A. Decir en qué computadora se abrió un archivo sospechoso.** Buscarlo a mano en los registros lleva 30 minutos.

- *Comprobar:* 2 minutos. La respuesta cita un renglón del registro; se abre y se lee.
- *Quién lo notaría:* quien usa esa computadora. Le piden que la deje, dice que ese día no estuvo, y se busca de nuevo.
- *Deshacer:* se corrige el nombre en la nota del caso. Nadie tocó nada.

**B. Revisar 500 correos y decir cuáles eran un engaño.** A mano lleva cuatro horas.

- *Comprobar los que marcó:* 5 minutos. Se abren y se ven.
- *Quién lo notaría:* si marcó uno de más, la persona que esperaba ese correo. Si se le pasó uno, **nadie**: la lista no dice qué dejó afuera.
- *Deshacer:* agregar un renglón es fácil. Primero alguien tiene que saber que falta.

Mirando solo los minutos, B parece mejor: cinco contra cuatro horas. Pero esos cinco minutos comprueban lo que está en la lista. Para saber si falta algo habría que leer los 500, y ahí ya no se ahorró nada.

La tarea A es buena para un modelo. La B, así como está, no. No porque el modelo sea malo para eso, que el caso no lo dice, sino porque nadie se enteraría.

Antes del chequeo, tapá la página y decí las tres preguntas, con lo que no vale en cada una.

> **Fuente:** pensar qué puede salir mal, y cómo afectaría al trabajo, antes de poner un agente, adaptado de «Approach adoption very carefully» en [Thinking carefully before adopting agentic AI](https://www.ncsc.gov.uk/sites/default/files/2026-06/Thinking-carefully-before-adopting-agentic-AI.pdf), del National Cyber Security Centre del Reino Unido, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: traducción y resumen. Las tres preguntas, la tabla y el caso son propios.
