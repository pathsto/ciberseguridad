# La atención también se acaba (8 min)

Una organización sabe cuánto espacio le queda en un disco. Es más raro que mida cuánta atención le queda a la persona que está de turno. Es un recurso igual de limitado, y se gasta de a una interrupción por vez.

Una **interrupción** es una alerta que pide mirar ahora: suena el teléfono, se corta una cena o un sueño. El capítulo sobre guardias del libro de Google acerca de operar servicios advierte lo que pasa cuando sobran: las de poca importancia, repetidas a cada hora, cansan, y ese cansancio hace que las serias se miren con menos cuidado.

O sea que una alerta inútil le saca atención a otra.

## Cuánto entra

El mismo capítulo hace una cuenta. Llama *incident* a un conjunto de hechos y alertas con **la misma causa**. En su experiencia, ocuparse de uno lleva 6 horas en promedio, contando el arreglo y lo que se escribe después. En un turno de 12 horas entran, como mucho, dos.

Ese 2 es de una empresa, con sus tiempos y su gente. Lo que sirve para cualquiera es la cuenta: **tiempo que se puede dedicar en el turno, dividido por lo que lleva un caso**. En esta clase, un **caso** junta las alertas que tienen la misma causa. El límite sale en casos, y en esta clase se lo compara con las interrupciones: cada alerta que suena corta el trabajo o el sueño, aunque repita una causa. Es más exigente a propósito. Si cada caso suena una sola vez, las dos cuentas dan lo mismo.

## Un caso resuelto

**Caso ficticio.** Una radio de pueblo tiene una guardia nocturna, de 20:00 a 8:00. Cada caso lleva una hora y acordaron dedicarle hasta tres por noche: el límite es 3. Una semana quedó así:

| Noche que empieza el | Interrupciones | Repetían una causa de esa noche | Se cerraron sin hacer nada |
| --- | --- | --- | --- |
| lunes | 1 | 0 | 1 |
| martes | 0 | 0 | 0 |
| miércoles | 9 | 5 | 8 |
| jueves | 1 | 0 | 1 |
| viernes | 0 | 0 | 0 |
| sábado | 1 | 0 | 0 |
| domingo | 2 | 1 | 2 |

**El promedio.** Son 14 en 7 noches: 2 por noche. Está por debajo del límite, y alguien podría cerrar la planilla ahí.

**Cada noche.** Seis noches fueron tranquilas y una triplicó el límite. Quien atendió el miércoles no recibió 2 interrupciones: recibió 9. El promedio es correcto y contesta otra pregunta, cuántas hubo en total. Para saber si alguien pudo trabajar, se mira **cada turno**: cuál fue el más cargado y cuántos pasaron el límite.

**Las otras dos columnas** dicen por dónde empezar. De las 9 del miércoles, 5 repetían una causa que ya había sonado esa noche: había 4 casos. Y 8 se cerraron sin hacer nada. Todavía no se sabe por qué, y esa pregunta es de la próxima lectura.

## Dos cuentas que salen mal sin avisar

- **Contar por fecha.** El turno del miércoles termina el jueves a las 8:00. Si se agrupa por el día del calendario, las 9 quedan repartidas: por ejemplo, 2 el miércoles y 7 el jueves. Ninguna persona trabajó ese «jueves». Se cuenta entre la hora en que el turno empieza, que entra, y la hora en que termina, que ya es del siguiente.
- **Saltear los turnos vacíos.** El martes y el viernes no aparecen en la lista de alertas. Si se promedia solo lo que aparece, son 14 en 5 noches, 2,8. Se empieza por la lista de turnos, y un turno sin alertas dice 0.

El 0 es una buena noticia. El capítulo de Google espera que por lo menos la mitad de los días no traiga ninguna.

## Lo que el límite no arregla

Un límite cuida a quien atiende, y no reemplaza a la gente que falta. Con dos personas de guardia a la vez, turnos de una semana y cada persona de guardia una semana por mes, el libro calcula que para cubrir día y noche desde un solo lugar hacen falta por lo menos ocho. Un lugar con tres personas puede bajar las interrupciones y seguir necesitando descanso, reemplazos o menos horas cubiertas. Conviene decirlo así, y no presentar el límite como la solución completa.

Antes del chequeo, tapá el texto y decí qué se cuenta de cada turno y por qué no alcanza el promedio.

> **Solo consulta:** [Being On-Call](https://sre.google/sre-book/being-on-call/), de Andrea Spadaccini, en inglés: «Balance in Quantity», «Balance in Quality» y «Operational Overload». De ahí salen la definición de *incident*, las 6 horas, el máximo de dos por turno, la mediana de cero, el mínimo de ocho personas y el efecto del cansancio. Paráfrasis. La radio y sus números son propios.
