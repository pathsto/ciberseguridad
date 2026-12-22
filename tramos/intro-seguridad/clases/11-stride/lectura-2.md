# Dónde hacer cada pregunta

## Rayo, pieza por pieza (9 min)

Con seis categorías y un diagrama ya tenés un recorrido: vas pieza por pieza y flecha por flecha. No todas las preguntas sirven en todos lados. Esta tabla sale de un artículo de Microsoft de 2006:

| En el diagrama | S | T | R | I | D | E | Preguntas |
|---|---|---|---|---|---|---|---|
| Entidad externa (E) | ✓ | | ✓ | | | | 2 |
| Proceso (P) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | 6 |
| Data store (D) | | ✓ | | ✓ | ✓ | | 3 |
| Flujo de datos (F) | | ✓ | | ✓ | ✓ | | 3 |

Cuidado con las letras. En las columnas, E es Elevation of privilege y D es Denial of service. En el diagrama, E es una entidad y D, un data store. Por eso en tus filas conviene escribir la categoría completa.

**Por qué tiene esa forma.** Un archivo no se hace pasar por nadie ni tiene permisos para ampliar: guarda. Una persona sí puede ser imitada, o negar lo que hizo. Un programa recibe, decide y actúa: le caben las seis.

La tabla es una guía, no una ley. Otra página de Microsoft suma Repudiation a los data stores. Tiene sentido cuando guardan el registro de quién hizo qué: si alguien puede editarlo, ya no sirve para mostrarlo. En esta clase usá la tabla y agregá esa pregunta solo ante un registro así. La pregunta se hace en el data store; la fila se anota en quien podría negar. Por ejemplo: si la mecánica puede editar el historial de precios, la fila va en E2. Que alguien sin permiso cambie ese historial es otra fila, de Tampering en el data store.

**Caso ficticio: la bicicletería Rayo.** Su diagrama tiene cuatro piezas y seis flujos:

- **Piezas:** E1 Cliente, E2 Mecánica, P1 Reparaciones, D1 Fichas.
- **Flujos:** F1 y F2, ida y vuelta entre E1 y P1. F3 y F4, entre P1 y D1. F5 y F6, entre E2 y P1.

Son 2 + 2 por las entidades, 6 por el proceso, 3 por el data store y 18 por los flujos: **31 preguntas**. No son 31 amenazas. Algunas no tendrán sentido y otras darán la misma fila.

### Dónde anotar cada una

Un mismo problema se puede ver desde varias piezas. Para que dos personas armen la misma lista:

- **Spoofing** va en la pieza **imitada**. Si alguien dice ser la clienta, va en E1, aunque hable con la mecánica.
- **Repudiation** va en quien podría **negar** la acción.
- **Elevation of privilege** va en el proceso que **deja hacer** de más.
- **Tampering**, **Information disclosure** y **Denial of service** van donde está el dato o el servicio: en la flecha si viaja, en el data store si está guardado, en el proceso si es el programa.

**Completá una razón.** Alguien podría usar la clave de la mecánica para entrar a P1. Terminá en tu hoja: «La fila de Spoofing va en ___, y no en P1, porque…».

### Un control vale para su lugar

F1 viaja por internet con TLS. Eso responde dos de sus tres preguntas: en el camino, nadie puede leer los datos ni cambiarlos sin que se note. No responde la tercera: la conexión se puede cortar. Tampoco dice nada de D1, donde los datos quedan guardados.

TLS también permite comprobar con qué servidor hablás. Comprobar quién está del otro lado, el cliente, es opcional: si nadie dijo que se hace, se pregunta.

> **Fuentes:** adaptado de [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), sección «Threat Identification», de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), sobre recorrer componentes, flujos y límites con las seis categorías. Cambios: traducción, síntesis, caso y reglas para anotar propias. Solo enlace: S. Hernan, S. Lambert, T. Ostwald y A. Shostack, [Uncover Security Design Flaws Using The STRIDE Approach](https://learn.microsoft.com/en-us/archive/msdn-magazine/2006/november/uncover-security-design-flaws-using-the-stride-approach) (2006), en inglés, figura 5, de donde sale la tabla; Microsoft Learn, [Rechazo](https://learn.microsoft.com/es-es/training/modules/tm-use-a-framework-to-identify-threats-and-find-ways-to-reduce-or-eliminate-risk/4-repudiation-not-claiming-responsibility-for-an-action-taken), sobre los registros; E. Rescorla, [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446.html), §1, en inglés, sobre qué ofrece TLS 1.3.
