# Cuándo un caso deja de ser solo tuyo (9 min)

**Escalar** es sumar a alguien a un caso. Se hace por dos motivos, y conviene no mezclarlos:

- **Falta gente o conocimiento.** Llevás un rato y no avanzás, o el problema es de un sistema que maneja otra persona.
- **Falta autoridad.** Ya sabés qué hace falta, pero es una decisión que no te toca: cortar un servicio, avisar a quienes compran, hablar con otra organización.

La guía del NIST, el instituto de estándares de Estados Unidos, usa dos palabras: *escalate* para sumar recursos o tiempo, y *elevate* para subirlo a la dirección. En español se dice «escalar» en los dos casos. Por eso, al hacerlo, decí cuál es: «necesito que me ayudes a mirar» o «necesito que decidas esto».

## Los criterios van antes que el caso

Con el caso adelante, cuesta decidir bien si llamar. Es tarde, da vergüenza molestar, parece que falta poco. Otra persona, con los mismos datos, llamaría a los diez minutos.

Por eso los **criterios** se escriben antes, en frío. Un criterio dice qué tiene que pasar para llamar, y a quién. Contesta una de estas cuatro preguntas:

| Pregunta | Un criterio que no sirve | Uno que se puede comprobar |
| --- | --- | --- |
| **¿Qué daño?** | «Si es grave» | «Si se leyeron o cambiaron pagos y ningún trabajo anotado lo explica» |
| **¿Qué cuentas?** | «Si es una cuenta importante» | «Si `jefa` o `servidor` hicieron algo fuera de su tarea» |
| **¿Cuánto tiempo sin respuesta?** | «Si se hace largo» | «Si pasó una hora y no sé qué ocurrió» |
| **¿Qué decisión no me toca?** | «Si dudo» | «Si hay que cerrar la tienda en línea o escribirle a alguien de afuera» |

La prueba es simple: dos personas con los mismos datos tienen que contestar lo mismo.

**Alcanza con que se cumpla uno.** No se suman puntos ni se espera a tener todos. Un caso sin daño a la vista, que lleva una hora y media sin respuesta, se escala por el tiempo.

Hoy vas a leer un ejemplo conocido: el equipo de Google que escribió el capítulo usa tres condiciones, y una es que el problema siga sin resolverse después de una hora de análisis concentrado. Son las suyas, para servicios que se caen. Los números de tu organización pueden ser otros.

## Un caso resuelto

**Caso ficticio.** Un taller de relojes vende por internet. Trabajan Olga, que lo dirige, y Hugo, que mantiene los equipos. Sus criterios son los cuatro de la tercera columna: por daño o por una decisión se llama a Olga; por cuentas o por tiempo, a Hugo.

| | Qué se sabe | ¿Se escala? |
| --- | --- | --- |
| 1 | La cuenta `servidor` cambió su propia contraseña a las 2 de la mañana. No se tocó ningún pago. Llevás cinco minutos. | **Sí, a Hugo.** Cuentas: `servidor` hizo algo que no es su tarea. Que no haya daño a la vista no importa: el criterio no lo pide |
| 2 | Hubo 300 visitas a la página de un reloj en una hora. Llevás diez minutos: vinieron de una nota en una revista, y la tienda anda bien. | **No.** Ninguno se cumple. Se anota y se cierra |
| 3 | Alguien cambió el precio de un reloj. Llevás 70 minutos y no sabés quién ni por qué. | **Sí, a Hugo.** Tiempo: pasó la hora |

El 2 asusta por el número y el 3 parece poca cosa. Lo que decide es el criterio.

## No escalar también es una decisión

Llamar por todo tiene un costo: quien recibe diez avisos sin motivo empieza a mirar el siguiente por arriba. Si ningún criterio se cumple, el caso sigue con vos y anotás **a qué hora lo volvés a mirar**. Con el criterio del tiempo, esa hora ya tiene un tope.

**¿Y si dudás de que se cumpla?** PagerDuty, una empresa que hace programas para guardias, recomienda tratar el incidente como si fuera del nivel más alto entre los que dudás y discutirlo después. Sirve para la duda sobre un criterio: «no sé si esos archivos eran pagos». No sirve para inventar uno que no está.

**¿Y si un criterio da un resultado absurdo?** Si te parece que hay que llamar y ninguno lo pide, llamá igual y decí por qué. Después se corrige el criterio, con fecha, para el caso que viene.

Antes del chequeo, tapá la tabla y decí qué criterio decidió cada caso.

> **Fuente:** la diferencia entre sumar recursos y subir el caso a la dirección, y que un incidente se declara al aplicar criterios definidos a lo que se sabe, de RS.MA-04 y DE.AE-08 en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST, dominio público en Estados Unidos. Ante la duda, tomar el nivel más alto, de [Severity Levels](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/before/severity_levels.md), de PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: paráfrasis en español; las cuatro preguntas, la tabla y el taller son propios. **Solo enlace:** las condiciones de una hora y otras dos, de [Managing Incidents](https://sre.google/sre-book/managing-incidents/), de Andrew Stribblehill.
