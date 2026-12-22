# Un dibujo que se pueda revisar

## La ludoteca (8 min)

Un diagrama prolijo puede estar mal. Antes de usarlo, pasale tres controles:

1. **Entradas y salidas.** Mirá cada proceso y cada data store. ¿De dónde sale lo que tiene? ¿Quién lo usa?
2. **Un dato, de punta a punta.** Elegí un dato y seguilo flecha por flecha hasta cada lugar donde termina.
3. **Una constancia por flecha.** Cada flujo tiene que apoyarse en algo que alguien dijo, mostró o escribió. Si falta, va a una lista de **preguntas abiertas** al lado del dibujo. No se dibuja lo que suponés.

Un proceso puede ser demasiado grande. Si adentro hay tareas con distintos permisos, dividilo: con una sola pieza, el límite entre esas tareas no se puede dibujar.

**Caso ficticio.** La ludoteca El Trompo presta juegos. Esto es lo que se sabe:

- En la página, cualquiera puede ver los juegos y sus horarios de retiro.
- La tesorera entra en la misma página con su contraseña y anota quién pagó la cuota. Al día siguiente, el pago figura en la lista de cuotas.
- Una socia escribe su número y la página le dice si debe la cuota.

Y este es el diagrama que hizo un voluntario:

| Pieza | Nombre |
|---|---|
| E1, E2 | Socia, Tesorera |
| P1 | Página de la ludoteca |
| D1, D2 | Juegos y horarios, Cuotas |

| Flujo | De → a | Datos |
|---|---|---|
| F1 | E1 → P1 | Número de socia |
| F2 | P1 → E1 | Juegos, horarios y si debe la cuota |
| F3 | D1 → P1 | Juegos y horarios |
| F4 | D2 → P1 | Estado de la cuota |
| F5 | E2 → P1 | Contraseña y pagos recibidos |

Dibujalo y pasale los tres controles, sin ayuda. Marcá qué agregarías, qué dividirías y qué dejarías como pregunta. Para cada marca, escribí en qué te apoyás. Dos huecos se parecen pero no se resuelven igual. Guardá tu hoja: el chequeo vuelve sobre este caso.

## Para llevarte

- Nombrá los datos que viajan. Las pantallas y los botones cuentan otra cosa.
- Poné un límite donde cambia quién controla una pieza o quién puede usarla.
- El límite señala dónde preguntar. Que haya un control se prueba aparte.
- Lo que no consta va a la lista de preguntas, no al dibujo.

> **Fuentes:** adaptado de [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), sección «System Modeling», de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, síntesis, los tres controles y el caso. Solo enlace: Microsoft Learn, [Proceso](https://learn.microsoft.com/es-es/training/modules/tm-create-a-threat-model-using-foundational-data-flow-diagram-elements/2-process-the-task-element), sobre los procesos con varias tareas.
