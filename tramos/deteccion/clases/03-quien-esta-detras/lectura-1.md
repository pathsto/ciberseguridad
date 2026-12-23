# Un nombre vale en una fuente y entre dos fechas (8 min)

**Caso ficticio.** En un taller de encuadernación trabajan Elsa y Ramiro. El 3 de junio, tres sistemas anotaron algo:

```text
fuente    hora                  nombre     qué pasó
ingresos  2026-06-03T14:20:00Z  prensa     entró a pc-corte
pedidos   2026-06-03T14:22:10Z  ramiro.s   cambió el pedido 88
red       2026-06-03T14:25:00Z  10.8.3.15  se conectó con el servidor
```

¿Es la misma persona? Los nombres no alcanzan para saberlo: cada sistema nombra a su manera. Hay que ir a los papeles que dicen a quién se le dio cada nombre y desde cuándo.

## La tabla de identidades

Una **identidad** es alguien o algo que se puede reconocer en más de un registro: una persona, un servicio, un agente de IA o un equipo. La tabla `identidades` guarda qué nombre tuvo cada una, en qué fuente y entre qué horas:

| identidad | fuente | nombre | desde | hasta |
| --- | --- | --- | --- | --- |
| elsa | ingresos | prensa | 2026-02-01T12:00:00Z | 2026-06-03T14:00:00Z |
| ramiro | ingresos | prensa | 2026-06-03T14:00:00Z | |
| ramiro | pedidos | ramiro.s | 2026-04-10T12:00:00Z | |
| pc-corte | red | 10.8.3.15 | 2026-06-03T11:00:00Z | 2026-06-03T20:00:00Z |

Se lee con cuatro reglas:

1. **Un nombre vale dentro de su fuente.** `prensa` en los ingresos no dice nada de una cuenta `prensa` en los pedidos.
2. **«Desde» entra y «hasta» no.** A las 14:00:00 en punto, `prensa` ya es de Ramiro. Si entraran las dos puntas, ese segundo tendría dos dueños.
3. **Un «hasta» vacío quiere decir que sigue vigente.** No es un dato perdido.
4. **Todas las horas van en UTC y con la misma forma.** Si un papel está en hora local, primero se convierte.

## El caso, resuelto

1. **`prensa`, en los ingresos, a las 14:20.** Hay dos filas con ese nombre. La de Elsa termina a las 14:00, así que vale la segunda: Ramiro. A las 13:59 habría sido Elsa.
2. **`ramiro.s`, en los pedidos.** Hay una sola fila, vigente: Ramiro.
3. **`10.8.3.15`, en la red.** La dirección era de `pc-corte`. Es un equipo, no una persona.

Dos eventos quedan unidos por la misma identidad. El tercero llega hasta el equipo y ahí se detiene. Es tentador seguir: Ramiro había entrado a `pc-corte` cinco minutos antes. Pero esa conexión pudo hacerla un programa u otra persona. Que dos cosas pasen cerca es otra clase de unión, por tiempo, con sus propios errores.

## Qué afirma una fila

Afirma **a quién se le había dado ese nombre**, no quién estaba frente al teclado. Elsa pudo prestar su contraseña, o dejar una sesión abierta de antes del cambio. Por eso se escribe «la cuenta que tenía Ramiro cambió el pedido 88».

Con una dirección pasa algo parecido. El servidor que las presta (DHCP) puede anotar qué dirección dio, a qué placa de red y a qué hora. Eso ayuda a saber qué equipo la usaba. No es infalible: alguien dentro de la red puede falsificar su dirección o la de su placa.

Volver a usar el nombre de una cuenta para otra persona trae estos problemas. El NIST, el instituto de estándares de Estados Unidos, pide impedirlo durante un plazo que fija cada organización. Cuando ya pasó, lo único que separa a una persona de la otra son las fechas.

Antes del chequeo, tapá la tabla y decí de memoria las cuatro reglas.

> **Fuente:** lo que anota un servidor de DHCP y su límite, de «DHCP Servers», §6.4.2.1 de la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf); no reutilizar un nombre durante un plazo, del control IA-4 de la [SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf). Las dos son del NIST, dominio público en Estados Unidos. Que cada sistema identifica a las personas a su manera, de [User fields usage and examples](https://www.elastic.co/docs/reference/ecs/ecs-user-usage), de Elastic, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: resumen en español. El taller y sus datos son inventados.
