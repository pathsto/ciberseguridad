# Lo que se sabía a esa hora (8 min)

Al revisar un incidente ya sabés cómo terminó. Quien decidió en el medio no lo sabía. Esa diferencia engaña: cuando se conoce el final, parece que las señales estaban a la vista. Se llama **sesgo retrospectivo** (*hindsight bias*).

La guía de PagerDuty propone contar los hechos hacia adelante, desde antes del incidente, y no hacia atrás desde el final.

## Dos horas para cada renglón

Para poder hacerlo, cada renglón de la línea lleva dos horas:

- **`hora_hecho`**: cuándo pasó.
- **`hora_se_supo`**: cuándo alguien de la organización lo supo.

Una decisión se mira solo con los renglones cuya **segunda** hora es anterior a ella. Un correo que llegó a las 9:00 y nadie leyó hasta las 15:00 no se sabía a las 11:00, aunque estuviera ahí.

## Un caso resuelto

**Caso ficticio.** En una pista de patinaje, a las 22:10, Nadia devolvió el dinero de 30 entradas. El aviso de cancelación era falso.

| | Pasó | Se supo | Qué |
| --- | --- | --- | --- |
| 1 | 21:50 | 23:30 | Alguien entra con la cuenta de Bruno, que organiza las funciones, desde un equipo que nunca se había usado |
| 2 | 22:00 | 22:00 | En la pantalla de la caja aparece «Función cancelada. Devolver las entradas» |
| 3 | 22:10 | 22:10 | Nadia devuelve el dinero |
| 4 | 22:15 | 22:40 | Bruno, que está en su casa, dice que no canceló nada |

**Se sabía a las 22:10:** que la pantalla decía «Función cancelada». Las cancelaciones llegan siempre por ahí.
**No se sabía:** que alguien había usado la cuenta de Bruno. Se supo a las 23:30.

## Describir, no explicar

La guía de Etsy da una regla para preguntar: cambiar «por qué» por «cómo» o «qué». «¿Por qué no llamaste a Bruno?» pide una defensa. «¿Qué mostraba la pantalla?» pide un dato.

| Explica o juzga | Describe |
| --- | --- |
| Nadia no verificó | La pantalla no mostraba quién había cargado el aviso ni desde dónde |
| Se apuró | Había 30 personas en la caja y el aviso decía «devolver» |
| Tendría que haber llamado | … |

La columna de la derecha sirve para algo más que para ser amable: **ahí están las cosas que se pueden cambiar.** De «se apuró» sale «que tenga más cuidado». De «la pantalla no mostraba quién» sale una pantalla que lo muestre.

Describir tampoco es esconder lo que pasó. Nadia devolvió el dinero y el aviso era falso: las dos cosas quedan escritas.

## Para completar

En la última fila, escribí en tu hoja una descripción que ocupe el lugar de «Tendría que haber llamado». Pensá qué haría falta saber sobre el teléfono, la regla o la costumbre de esa caja. El caso no lo dice: escribila como pregunta. Hay una respuesta posible al final de la solución de la práctica.

> **Fuente:** el sesgo retrospectivo, contar hacia adelante y preguntar «qué» y «cómo», de [Blameless](https://github.com/PagerDuty/postmortem-docs/blob/master/docs/culture/blameless.md), de PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: paráfrasis en español. Buscar descripciones y no explicaciones, y preguntar qué se veía, adaptado de [The Art of Asking Questions](https://github.com/etsy/DebriefingFacilitationGuide/blob/master/guide/05-the-art-of-asking-questions.md), de Etsy, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, recorte y ejemplos propios. Las dos horas por renglón y la pista de patinaje son propias.
