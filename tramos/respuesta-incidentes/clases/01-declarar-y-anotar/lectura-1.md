# Alguien se hace cargo (8 min)

Un caso llega **escalado** cuando quien atendía las alertas lo pasó, porque un criterio escrito lo pedía. Desde ahí el trabajo cambia. Ya no se discute si vale la pena mirarlo: hay que decidir si es un incidente y, si lo es, quién se hace cargo.

Un **incidente** es algo que afecta, o está a punto de afectar, a los sistemas o los datos, y pide una respuesta. **Declararlo** es decirlo de forma que todos sepan lo mismo. Alcanza con seis datos:

| Dato | Pregunta que contesta |
| --- | --- |
| **Qué se sabe** | ¿Qué se vio? Solo lo comprobado, sin causas supuestas |
| **Desde cuándo** | ¿Cuál es el primer rastro? Si no se sabe, se dice |
| **Nivel** | ¿Cuánto apura, y según qué fila de la tabla? |
| **Quién dirige** | ¿Quién decide el próximo paso? Un solo nombre |
| **Próximo control** | ¿A qué hora se vuelve a mirar todo, aunque no haya novedades? |
| **Para cerrar** | ¿Qué tiene que ser cierto para darlo por terminado? |

No hace falta conocer la causa. Si hubiera que saberla antes de declarar, nadie estaría a cargo justo cuando más falta hace.

## Primero se comprueba, después se mide

La guía del NIST, el instituto de estándares de Estados Unidos, pide un orden: primero una revisión corta para **verificar que hubo un incidente**; después, estimar la gravedad y la urgencia.

El orden importa. Un corte de luz avisado y un corte que nadie esperaba se ven igual desde afuera. Si se empieza por la tabla, el primero también parece grave. Antes de buscar el nivel, preguntá: **¿hay algo que explique esto, anotado antes de que pasara?** Vale una constancia, como un renglón en el cuaderno de trabajos. Un «debe ser el mantenimiento» es una suposición.

## El nivel sale de una tabla

Una **tabla de niveles** se escribe en frío, antes de tener un caso. Cada fila dice algo que se puede ir a mirar, y cada nivel dice tres cosas más: a quién se suma, quién puede autorizar un corte y cada cuánto se revisa.

**Caso ficticio.** Un teatro de títeres vende entradas por internet. Trabajan Elsa, que lo dirige, y Bruno, que mantiene los equipos.

| Nivel | Fila | Qué está afectado | Se suma | Autoriza un corte | Se revisa |
| --- | --- | --- | --- | --- | --- |
| Alto | alto-1 | Hoy no se puede vender ni entrar a la sala | Los dos | Elsa; si no puede, Bruno | Cada 30 minutos |
| | alto-2 | Está comprobado que alguien copió datos de quienes compraron | Los dos | Elsa; si no puede, Bruno | Cada 30 minutos |
| Medio | medio-1 | Se vende, pero con errores que alguien va a tener que arreglar | Bruno | Elsa; si no puede, Bruno | Cada hora |
| Bajo | bajo-1 | Algo anda mal y no toca ventas ni datos | Bruno | No hace falta | Cada 4 horas |

A las 15:10 aparecen once entradas vendidas dos veces. Las ventas siguen. Nadie sabe por qué pasa, y no hay ningún trabajo anotado. La declaración queda así:

> **Se sabe:** once entradas de la función del sábado están vendidas dos veces. **Desde:** la primera es de las 14:20. **Nivel:** medio, por medio-1. **Dirige:** Bruno. **Próximo control:** 16:00. **Para cerrar:** ninguna entrada repetida, las once personas con una solución y la causa encontrada.

Mirá tres cosas:

- **No dice «entró alguien».** Nadie lo comprobó.
- **Cita la fila.** Quien no esté de acuerdo puede discutir la fila, no la opinión de Bruno.
- **El cierre se puede comprobar.** «Que quede solucionado» no: cada persona lo entiende distinto.

Tu tabla puede tener otras filas. Lo que no puede es usarse de una manera para un caso y de otra para el siguiente.

**¿Y si dudás entre dos niveles?** PagerDuty, una empresa que hace programas para guardias, recomienda tratarlo como el más alto y revisarlo después. Es para cuando no sabés qué fila se cumple, no para subir todo por las dudas.

Antes del chequeo, tapá la tabla y decí los seis datos de una declaración.

> **Fuente:** verificar que hubo un incidente y después estimar gravedad y urgencia, de RS.MA-02; pensar en una persona que dirija cada incidente, de RS.MA-01, en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST, dominio público en Estados Unidos. La tabla de gravedad con ejemplos propios de cada organización, y que quien autoriza un corte esté identificado, de [Plan: Your cyber incident response processes](https://www.ncsc.gov.uk/collection/incident-management/cyber-incident-response-processes), del National Cyber Security Centre del Reino Unido, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Ante la duda, el nivel más alto, de [Severity Levels](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/before/severity_levels.md), de PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: paráfrasis en español; los seis datos, el teatro y su tabla son propios.
