# Las cinco partes de una regla

## Para qué sirve una política

Una **política** (*policy*) es el conjunto de reglas que una organización se pone para trabajar. La de seguridad dice, por ejemplo, cómo se entra a los sistemas o a quién se le avisa si algo sale mal.

Una política puede leerse muy bien y no servir para nada. «Se cuidarán los datos con el mayor compromiso» no le dice a nadie qué hacer hoy a las 9. Tampoco permite saber, a fin de mes, si se hizo.

El National Cyber Security Centre (NCSC), el organismo público británico de ciberseguridad, describe dos maneras de equivocarse. Si las reglas entran en demasiado detalle, pronto se vuelven pesadas y viejas. Si son vagas, la gente queda sola frente a un riesgo que no sabe manejar. En los dos casos se pueden perder las ganas de ocuparse del tema.

## Un caso resuelto

Caso ficticio. Una veterinaria tiene la agenda de turnos en una computadora. Hace un mes la computadora se rompió y se perdieron dos semanas de turnos. Entonces alguien escribió esta regla:

> «Se harán copias de la agenda en forma regular.»

Suena bien. Para saber si sirve, le hacemos cinco preguntas:

| Pregunta | Qué dice la regla | Qué falta |
| --- | --- | --- |
| **¿Quién?** | «Se harán» | Nadie sabe si le toca. Cada persona puede creer que lo hizo otra |
| **¿Qué hace?** | «Copias de la agenda» | Dónde. Una copia en la misma computadora se rompe con ella |
| **¿Cuándo?** | «En forma regular» | Una vez por año también es regular |
| **¿Qué dato lo muestra?** | Nada | A fin de mes no hay cómo saber si se hizo |
| **¿Qué hace si no puede?** | Nada | Si falta el disco, ese día no hay copia y nadie se entera |

Para contestarlas hay que saber cómo trabaja la veterinaria: abre de lunes a sábado, la última persona en irse cierra la caja, y hay un disco externo que guarda la fecha de cada copia. La regla nueva:

> **Quién:** la persona que cierra la caja.
> **Qué hace:** copia la agenda en el disco externo y lo guarda en el armario.
> **Cuándo:** de lunes a sábado, antes de irse.
> **Qué dato lo muestra:** la fecha de cada copia, que queda en el disco.
> **Si no puede:** le avisa a Marta esa misma noche, por teléfono, y Marta hace la copia al abrir.

Es más larga y es más fácil de cumplir. Quien cierra ya no tiene nada que interpretar.

## Lo que el dato no muestra

La fecha en el disco muestra que ese día se hizo una copia. No muestra que la copia abra ni que esté completa. Para eso habría que probarla, y ya sería otra regla.

Anotá las dos cosas: qué muestra el dato y qué no. Si solo anotás la primera, un registro con todas las fechas hace creer que la agenda está a salvo.

## No todo tiene que ser regla

Antes de escribir una, preguntá qué daño evita. En la veterinaria, perder dos semanas de turnos ya pasó. El NCSC pide probar cada regla y ver tres cosas: que aporte algo a la seguridad, que todas las personas puedan usarla y que vaya en la misma dirección que lo que la organización quiere hacer.

> **Fuente:** las dos maneras de equivocarse y las tres cosas para probar están resumidas de [Principle 6: Provide well-maintained cyber security rules and guidelines](https://www.ncsc.gov.uk/collection/cyber-security-culture-principles/principle-6), del NCSC del Reino Unido, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: traducción y resumen. Las cinco preguntas y el caso son propios.
