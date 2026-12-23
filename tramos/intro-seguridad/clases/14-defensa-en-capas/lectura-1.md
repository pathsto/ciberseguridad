# Tres momentos

## La planilla de La Cadena (10 min)

Para cada amenaza conviene hacer tres preguntas. Cada una mira un momento distinto:

| Momento | Pregunta | Qué hace |
|---|---|---|
| **Prevenir** (*prevent*) | ¿Qué la frena? | Evita que pase, o la hace más difícil |
| **Detectar** (*detect*) | ¿Cómo nos enteramos? | Muestra que pasó o que está pasando |
| **Responder** (*respond*) | ¿Qué hacemos? | Limita el daño y permite volver a trabajar |

Tener una defensa en cada momento, y no una sola, es **defensa en capas** (*defense in depth*). Si la primera falla, puede quedar otra.

**Ejemplo resuelto · caso ficticio.** La Cadena es un taller de bicicletas. Guarda los encargos en una planilla compartida. La amenaza es: *alguien borra un encargo sin permiso*. En el taller te cuentan cinco cosas:

| | Lo que cuentan | Momento | ¿Cuenta hoy? |
|---|---|---|---|
| a | Solo la cuenta de Marta puede borrar. El lunes se intentó con la del aprendiz y no dejó. | Prevenir | Sí |
| b | A la tarde, Marta compara la planilla con los papeles que están atados a cada bicicleta, y firma. Están las hojas del mes. | Detectar | Sí |
| c | Cada noche se hace una copia. El viernes se recuperó desde ahí un encargo borrado a propósito. | Responder | Sí |
| d | En el grupo del taller, Marta escribió: «No borren nada». | Prevenir | **No** |
| e | La planilla guarda quién cambió cada fila. Nadie lo mira. | Detectar | **Todavía no** |

1. **Pregunto en qué momento actúa.** La copia no frena a nadie ni avisa. Sirve después.
2. **Pregunto si cuenta.** Un control cuenta si **consta que hoy funciona** y si **se puede volver a comprobar**: hay una prueba, una hoja firmada, un uso real. La d es un pedido. Puede ayudar, pero nada muestra que se cumpla.
3. **Pregunto para qué hecho cuenta.** La a frena al aprendiz. No frena a quien use la cuenta de Marta.

La e parece un control porque la lista existe. Pero una lista que nadie abre no avisa. Pasa a contar cuando alguien la mira y queda constancia. Mientras tanto sirve para otra cosa: averiguar después qué pasó.

### Lo que todavía no cuenta

Tres frases que suenan a control:

- **«Les pedimos que no lo hagan.»** Es un pedido.
- **«Ya lo compramos.»** Es una decisión. Va a contar cuando esté puesto y probado.
- **«Tenemos copias.»** Falta saber si alguien recuperó algo desde ahí.

No las borres de tu tabla. Anotalas como «todavía no» y escribí qué falta para que cuenten.

### Un casillero vacío

Si no hay nada para detectar, no quiere decir que el sistema esté mal. Quiere decir que, si pasa, nadie se va a enterar por ese lado. A veces se acepta. Lo que no conviene es no saberlo.

Tapá la última columna de la tabla y volvé a decidirla de memoria. Después seguí con el chequeo.

> **Fuentes:** adaptado de [The NIST Cybersecurity Framework (CSF) 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), del NIST (2024), en inglés, sin copyright en EE. UU.; hay una [edición oficial en español](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.spa.pdf). De ahí salen las funciones Proteger, Detectar y Responder, y que las copias también se comprueban (PR.DS-11). El marco tiene seis funciones: suma Gobernar, Identificar y Recuperar. Acá «responder» junta Responder y Recuperar. Que toda organización tenga en cuenta la respuesta a incidentes sale de [SP 800-61 Rev. 3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) (abril de 2025), en inglés, también del NIST. Cambios: síntesis, la regla para decidir si un control cuenta y el caso, que son propios.
