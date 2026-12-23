# Un dato nuevo y los casos de borde

## Corregir solo lo que cambia

Una tabla de personas afectadas vale para un caso tal como está descripto. Si cambia un dato, hay que volver a mirarla. No hace falta rehacerla: se busca qué filas toca. En esta clase usamos una regla:

> **Una fila se corrige si alguna celda dejó de ser cierta o quedó incompleta. Si algo solo podría pasar más seguido o menos seguido, la fila queda igual.**

La frecuencia importa, y mucho, para decidir si el sistema conviene. Pero acá la pregunta es a quién le cambia qué. Si creés que algo va a pasar más seguido, anotalo aparte, como supuesto.

También puede aparecer una **fila nueva**, de alguien que antes no estaba en el caso.

## Un caso para que decidas

Caso ficticio. Un agente de una cooperativa de agua le corta el agua a una casa cuando el consumo parece una pérdida.

1. El agente cierra el paso en el momento.
2. Para volver a abrirlo, al día siguiente pasa una cuadrilla de la cooperativa.
3. Antes, quien leía los medidores una vez por mes avisaba si veía una pérdida. Ahora solo anota el número.

La tabla tiene tres filas:

| Quién | Qué le cambia | Líneas |
| --- | --- | --- |
| Lidia, que vive en una de las casas | Puede quedarse sin agua hasta el día siguiente | 1 y 2 |
| La cuadrilla | Tiene que ir a la casa a abrir el paso | 2 |
| Quien lee los medidores | Ya no avisa de las pérdidas | 3 |

Ahora cambia **solo la línea 2**: «El paso se vuelve a abrir a distancia, diez minutos después de que alguien llama». Antes de seguir, anotá qué filas corregirías y por qué. Lo vas a contestar en el chequeo.

## Los casos de borde

Hay personas de las que se puede dudar. Dos dudas vuelven seguido:

- **Quien ataca.** Un sistema de defensa le cambia algo: lo frena. ¿Va en la lista? El Informe Menlo lo incluye entre los grupos a considerar, y aclara para qué: entender el daño que puede causar, y evitarlo o achicarlo. No es para defender lo que busca. También se puede dejar afuera, si explicás qué cuenta como «cambiarle algo» a alguien.
- **Quien todavía no llegó.** Hoy no le cambia nada, pero si entra le va a tocar un sistema sobre el que no pudo opinar.

No hay una respuesta única. Lo que se puede examinar es cómo se llegó a ella. Escribí tu regla en una frase, aplicala y mirá si también deja en su lugar a las filas que ya tenías. Si tu regla deja afuera a alguien que querías adentro, cambiá una de las dos cosas.

Dejar afuera a quien ataca no borra a quien **parece** atacar y no lo hizo. Son dos personas distintas.

## Para llevarte

- Afectada es la persona a la que algo concreto le cambia, para bien o para mal, use o no el sistema.
- Cada respuesta cita una línea, dice «la ficha no lo dice» o dice «lo supongo».
- Con un dato nuevo se corrigen las filas que dejaron de ser ciertas o quedaron incompletas, y se busca si falta alguien.
- En un caso de borde, la regla se escribe, para que otra persona la pueda discutir.

> **Fuente:** el lugar que el Informe Menlo les da a quienes atacan, de «Malicious Actors», en el §C.1 de [The Menlo Report](https://www.dhs.gov/sites/default/files/publications/CSD-MenloPrinciplesCORE-20120803_1.pdf), página 9, en inglés. Habla de investigaciones; aplicarlo a un agente es decisión de esta clase. Solo enlace, resumen propio. La regla para corregir filas y el caso son propios.
