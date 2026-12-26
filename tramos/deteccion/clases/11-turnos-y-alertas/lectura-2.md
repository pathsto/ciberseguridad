# Cinco destinos para una regla (9 min)

Para bajar la carga se decide **por regla**, no por alerta: la regla es la que va a volver a sonar mañana. Cada una tiene cinco destinos posibles.

| Decisión | Cuándo | Qué cuesta |
| --- | --- | --- |
| **Interrumpir** | Hay algo para hacer ya, y esperar lo empeora | Atención, a cualquier hora |
| **Mirar en horario** | Hay algo para hacer, y puede esperar hasta que alguien trabaje | Demora, que un fin de semana estira |
| **Agrupar** | Una misma causa suena varias veces en el turno | Las siguientes no suenan: si el problema empeora, no te enterás por ahí |
| **Corregir** | La regla mide mal: un umbral viejo, algo permitido que no conoce | Lo que quede del lado callado |
| **Retirar** | No hay nada para hacer, u otra regla ya lo ve | Todo lo que solo ella veía |

Son los de esta clase. En otros lugares se combinan: corregir una regla y, además, agrupar lo que queda.

## Un caso resuelto

**Caso ficticio.** Estas son dos reglas de la radio, con todo lo que sonaron en el mes:

| Regla | Alertas | Casos | Cerradas sin hacer nada | Qué eran |
| --- | --- | --- | --- | --- |
| Transmisor sin respuesta | 24 | 3 | 21 | Tres cortes de luz. Suena cada 10 minutos hasta que vuelve |
| Copia de la noche lenta | 26 | 2 | 25 | Tarda 40 minutos y el umbral es 30. Una noche tardó 170, porque el disco fallaba |

**Transmisor sin respuesta.** Hay que levantarse: sin transmisor no hay radio. La primera alerta de cada corte sirve y las otras 21 dicen lo mismo. **Agrupar:** quedan 3 interrupciones, una por corte.

**Copia lenta.** Agrupar no saca nada, porque suena una vez por noche. El problema es el umbral, que se fijó cuando había menos grabaciones. **Corregir**, y subirlo a 90 minutos: quedan callados los 40 de siempre y suena la de 170. ¿Por qué no retirarla? Porque se cerró 25 veces sin hacer nada, y la otra vez era un disco roto.

## «Sin hacer nada» no quiere decir «no servía»

Una alerta se puede cerrar sin hacer nada por motivos muy distintos:

- no había nada para hacer;
- había, y alguien lo hizo antes;
- había, y quien atendía no llegó a mirarla.

La planilla guarda lo mismo en los tres. Por eso, antes de callar una regla se busca **qué terminó siendo** cada caso, no solo cómo se cerró.

Tampoco alcanza con que una regla no suene nunca. La guía del centro de ciberseguridad británico (NCSC) lo dice expresamente: que una detección no haya avisado no la vuelve inválida. Quizás espera algo raro y grave.

## Cada decisión se firma y vence

La misma guía recomienda revisar cada tanto las reglas que más suenan, y estar dispuestos a quitar algunas, con cautela. También pide que las excepciones estén bien acotadas en alcance y en tiempo, porque una que nadie revisa se queda para siempre.

De ahí salen los tres datos que lleva cada decisión:

1. **Motivo.** Qué se vio y qué se deja de ver. «Molestaba» no sirve: no le dice a nadie cuándo dejaría de valer.
2. **Responsable.** Una persona con nombre, que hace el cambio y lo revisa.
3. **Fecha de revisión.** Un día concreto.

Otro capítulo del libro de Google da un buen uso para esa fecha. Si se encontró la causa y se puede arreglar en un tiempo razonable, propone callar el aviso **hasta el día en que tendría que estar arreglada**. Quien atiende descansa, y quien arregla tiene un plazo.

## Para completar

Otras tres reglas de la radio. La primera está resuelta. Completá las demás en papel:

| Regla y qué pasó en el mes | Decisión | Motivo |
| --- | --- | --- |
| «Certificado por vencer»: sonó 20 noches seguidas por el mismo certificado, y faltan 15 días | Mirar en horario | Hay que renovarlo, y a las 3 de la mañana no cambia nada |
| «Entró una cuenta dada de baja»: no sonó nunca, y ninguna otra regla mira eso | … | … |
| «Contraseña equivocada una vez»: 60 alertas en el mes, todas de gente apurada. Otra regla avisa si alguien falla diez veces seguidas | … | … |

Vas a poder comparar al empezar la próxima lectura.

> **Fuente:** revisar las reglas que más suenan, quitar con cautela, acotar las excepciones y que una detección que no avisó no por eso es inválida, adaptado de [Detection practices](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/detection/detection-practices), del National Cyber Security Centre, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: resumen en español.
>
> **Solo consulta:** agrupar las alertas de una misma causa, en [Being On-Call](https://sre.google/sre-book/being-on-call/); callar un aviso hasta la fecha del arreglo, en [Dealing with Interrupts](https://sre.google/sre-book/dealing-with-interrupts/), «Actually analyze tickets». En inglés, paráfrasis. La tabla de las cinco decisiones y la radio son propias.
