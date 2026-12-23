# Una coincidencia todavía no es una explicación (9 min)

Hay dos papeles que tientan a cerrar rápido: la lista de direcciones sospechosas, que parece decir «culpable», y la de cambios previstos, que parece decir «inocente». Los dos dicen menos.

## Un indicador vence

Un **indicador de compromiso** (*indicator of compromise*, IoC) es un rastro que se relaciona con un ataque: una dirección, un nombre de sitio, un archivo. Se comparten en listas, y cada organización los busca en sus registros.

Una dirección IP no es de quien ataca para siempre. Quien ataca se muda, el servicio que usaba cierra, alguien limpia el equipo. Por eso los indicadores tienen un final. Algunos llevan desde el comienzo una fecha de vencimiento. Después de esa fecha se los saca de la detección, para no avisar por algo que ya cambió.

En el taller de bicicletas, que es un caso ficticio, la lista dice:

| id | dirección | uso | desde | vence | anotado |
| --- | --- | --- | --- | --- | --- |
| L1 | 203.0.113.8 | propia | 2026-04-01 | 2026-05-01 | 2026-04-02 |
| L2 | 192.0.2.60 | compartida | 2026-05-20 | 2026-07-20 | 2026-05-21 |
| L3 | 198.51.100.4 | propia | 2026-06-01 | 2026-07-01 | 2026-06-04 |

Las fechas empiezan a las 00:00 UTC. «Propia» quiere decir que la usa solo quien ataca, y «compartida», que la usan muchos sitios. Tres alertas del 3 de junio:

1. **`caja` se conectó con `203.0.113.8`.** L1 venció un mes antes. Se escribe «nada vigente». No quiere decir que la dirección sea buena: quiere decir que la lista ya no sostiene la sospecha. Si hay otro motivo para mirarla, se mira por ese motivo.
2. **`caja` se conectó con `192.0.2.60`.** L2 está vigente, y su uso es «compartida»: en esa dirección hay muchos sitios, y uno hizo algo malo. Se escribe «señalada, pero compartida». Una visita a cualquiera de los otros sitios se ve igual. Para separar hace falta otro dato, como el nombre que se consultó.
3. **`caja` se conectó con `198.51.100.4`.** L3 se anotó el 4, un día **después** de la alerta. ¿Vale? Sí. La fila dice que la dirección se usaba para eso desde el 1, y la alerta es del 3. Lo que cambia es la fecha que se anota al lado: muestra que el 3 todavía nadie lo sabía. Las listas se vuelven a comparar con alertas viejas justamente para esto.

Que una lista no nombre una dirección tampoco la limpia. Solo dice que esa lista, ese día, no la tenía.

## Un cambio previsto explica lo suyo

El taller anotó este cambio:

| id | equipo | qué | cuenta | desde | hasta | anotado |
| --- | --- | --- | --- | --- | --- | --- |
| M1 | servidor | borrar copias viejas | nilda | 2026-06-03T20:00:00Z | 2026-06-03T21:00:00Z | 2026-06-01 |

A las 20:15 hay una alerta: `nilda` borró muchos archivos en `caja`. La cuenta coincide, la hora coincide y hasta la acción coincide. **El equipo, no.** M1 no la explica. Pudo ser que Nilda se equivocara de equipo, y entonces hay algo para arreglar.

La unión compara el equipo y la hora. Que encuentre un cambio quiere decir «ahí había algo previsto». Para decir que **esta** alerta es **ese** cambio, falta mirar dos cosas más: la **cuenta** y **lo que se hizo**.

La fecha de anotación pesa distinto que en la lista de direcciones. Un cambio anotado al día siguiente puede ser cierto, pero no estaba previsto: es una explicación que alguien dio después. Se escribe así y se comprueba.

## Para completar

Otras cuatro alertas del taller, con las tablas de esta lectura. La primera está resuelta. Completá las demás en papel:

| Alerta, del 3 de junio | Qué fila vale | Qué se puede escribir |
| --- | --- | --- |
| 20:30, `nilda` borró 60 archivos en `servidor` | M1 | Había un cambio previsto ahí, con esa cuenta y esa acción. Falta ver que fueran copias viejas |
| 20:40, `omar` creó una cuenta en `servidor` | … | … |
| 21:00:00, `nilda` borró 5 archivos en `servidor` | … | … |
| 22:10, `caja` se conectó con `192.0.2.60` | … | … |

Vas a poder comparar al empezar la próxima lectura.

> **Fuente:** por qué termina la vida útil de un indicador, que algunos llevan un vencimiento fijado desde el comienzo y que al final se los saca de la detección, del §3.2.7 del [RFC 9424](https://www.rfc-editor.org/rfc/rfc9424.html#section-3.2.7); que una dirección compartida con usos legítimos señala con menos precisión y que el contexto decide, de los [§§5.2.2 y 5.2.3](https://www.rfc-editor.org/rfc/rfc9424.html#section-5.2.2); que un indicador recién recibido se compara con registros viejos, del [§4.1.6](https://www.rfc-editor.org/rfc/rfc9424.html#section-4.1.6). El RFC solo se enlaza: lo de acá es un resumen propio. El taller, su lista y el modo de leer los cambios previstos son de esta clase.
