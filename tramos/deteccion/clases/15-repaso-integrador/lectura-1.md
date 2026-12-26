# Lo que cada paso le deja al siguiente (8 min)

Un caso no llega con un cartel que diga «ahora toca unir por identidad». Hay que saber qué se necesita para el paso que viene, y notar cuándo falta.

| Paso | Qué deja listo | Si se saltea |
| --- | --- | --- |
| **Fuentes** | La lista de huecos: qué fuente, qué equipo, qué horas | Al final se escribe «no pasó nada» donde no había datos |
| **Unión** | Cada evento con su identidad, o marcado sin ella | Una persona con dos cuentas parece dos personas |
| **Reglas** | Las alertas | Se mira lo que llama la atención, no lo que importa |
| **Cola** | Las alertas juntas en casos, en un orden con criterio escrito | Se atiende lo primero que llegó |
| **Investigación** | Qué explicación queda en pie, y qué evento descarta a las otras | Se juntan pruebas a favor de la primera idea |
| **Línea de tiempo** | El orden de los hechos, y qué pares no se pueden ordenar | Se cuenta una causa donde solo hay cercanía |
| **Nota** | Una decisión, y lo que falta saber | Quien sigue empieza de cero |

Tres ideas para recordar antes de usarlas:

- **Un caso** junta las alertas que cuentan lo mismo: comparten identidad o dirección, y pasan cerca. Tres alertas de una regla no pesan más que una.
- **El criterio para ordenar** se escribe antes de ver la cola: qué está en juego, qué tan firme es la evidencia y si esperar empeora las cosas. Un dato que falta se anota como falta: no baja el lugar del caso.
- **Una explicación cae** por un evento que la contradice, o por una búsqueda sin resultados en una fuente completa.

## Un caso resuelto

**Caso ficticio.** Una escuela de buceo tiene dos computadoras, `recepcion` y `taller`, y una regla: avisa si alguien cambia la fecha de revisión de un tanque de aire. El martes avisa por la cuenta `boya`, a las 10:12, en `recepcion`.

1. **Fuentes.** El registro de ingresos de `recepcion` está completo. Al de `taller` le faltan tres señales: las de las 11, las 12 y las 13. La de las 14 llegó, así que el hueco va de 11 a 14.
2. **Unión.** `boya` es la cuenta de Lautaro desde marzo. Antes fue de otra persona.
3. **Investigación.** Dos explicaciones: Lautaro corrigió un error de carga, o alguien usó su cuenta. El cambio está en la lista de trabajos del martes, con su nombre, ese tanque y esa hora. Nada contradice la primera.
4. **Nota.** «Cambio autorizado, trabajo 31. **No se sabe** si `boya` entró a `taller` entre las 11 y las 14: faltan los registros.»

La última frase sale del **primer** paso. Quien no miró las fuentes habría escrito «no entró a `taller`», después de una búsqueda sin resultados que parecía buena. El error se comete al principio y se lee al final.

## Un nombre para cada paso

La guía del NIST para responder a incidentes llama **DE.AE** (*Adverse Event Analysis*, análisis de eventos adversos) a este recorrido. Pide, entre otras cosas, unir información de varias fuentes, estimar el alcance, sumar contexto y declarar un incidente cuando se cumplen criterios ya definidos. En la práctica vas a releerla y a marcar en qué paso hacés cada parte.

> **Fuente:** DE.AE, de la tabla 3 de la guía [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), de Alex Nelson, Sanjay Rekhi, Murugiah Souppaya y Karen Scarfone, NIST, dominio público en Estados Unidos. Cambios: paráfrasis en español. Los siete pasos, la tabla y el caso son propios.
