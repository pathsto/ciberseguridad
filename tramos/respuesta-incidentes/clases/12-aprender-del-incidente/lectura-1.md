# Cinco horas y cuatro esperas (8 min)

El incidente terminó y la línea de tiempo está hecha. Una **revisión posterior** (*post-incident review*) la usa para elegir qué cambiar. Antes de proponer nada, conviene ver dónde se fue el tiempo.

En la línea se buscan cinco momentos. Hay que decir qué es cada uno en **este** caso, porque según cómo se los defina cambian las cuentas:

| Momento | Qué es |
| --- | --- |
| **Comienzo** | La primera hora en que alguien ajeno pudo hacer algo |
| **Detección** | La primera hora en que alguien de la organización supo que algo andaba mal |
| **Declaración** | Cuando se dijo «es un incidente» y alguien lo dirigió |
| **Freno** | Cuando el daño ya no pudo seguir creciendo |
| **Vuelta** | Cuando se volvió a trabajar |

Entre los cinco hay cuatro esperas.

## Un caso resuelto

**Caso ficticio.** Una quesería vende por internet. Alguien cambió la cuenta bancaria que ven los compradores. Las horas están en UTC.

| Momento | Hora | Qué pasó |
| --- | --- | --- |
| Comienzo | 3 de mayo, 8:00 | La página muestra otra cuenta |
| Detección | 5 de mayo, 18:30 | Un comprador pregunta por qué cambió |
| Declaración | 5 de mayo, 19:00 | Berta lo declara y lo dirige |
| Freno | 5 de mayo, 19:10 | Berta apaga los pagos |
| Vuelta | 6 de mayo, 9:10 | Los pagos vuelven, con la cuenta correcta |

La resta se hace por partes. Del 3 a las 8:00 al 5 a las 8:00 hay 2 días. De las 8:00 a las 18:30, 10 horas y media.

| Espera | Cuánto | Qué pasaba mientras tanto |
| --- | --- | --- |
| Del comienzo a la detección | 2 d 10 h 30 min | Cada venta iba a la otra cuenta |
| De la detección a la declaración | 30 min | Lo mismo |
| De la declaración al freno | 10 min | Lo mismo |
| Del freno a la vuelta | 14 h | Nadie podía pagar, y no se perdía más dinero |

## Qué dice una espera, y qué no

**La más larga no siempre es la que más costó.** En la quesería sí: en esos dos días y medio salió casi todo el dinero. La de 14 horas es mucho más larga que la de 10 minutos y es otra clase de costo. Por eso la tabla tiene la tercera columna.

**Una espera dice dónde mirar, no de quién es la culpa.** «Treinta minutos hasta declarar» no explica nada todavía. Pudo faltar un teléfono, una persona o un criterio. Eso se busca en los renglones.

**Si no se sabe cuándo empezó, se dice.** Muchas veces el registro no llega tan atrás. El primer rastro que queda no es el comienzo: es lo más viejo que se conservó. Entonces la primera espera se escribe «**por lo menos** tanto».

Antes del chequeo, tapá la tabla y decí los cinco momentos en orden.

> **Fuente:** que la revisión pregunta si algo hubiera permitido prevenir o detectar antes, y qué información faltó o se perdió, de «Post incident review and close down» en [Plan: Your cyber incident response processes](https://www.ncsc.gov.uk/collection/incident-management/cyber-incident-response-processes), del National Cyber Security Centre del Reino Unido, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: paráfrasis en español. Los cinco momentos como se definen acá, las cuatro esperas y la quesería son propios.
