# Una resolución de referencia

Las respuestas de las partes 2, 3 y 5 se calcularon con `nombres.py`. **El laboratorio con BIND y dnsmasq de la parte 4 no se corrió en una máquina virtual:** lo que se dice de ellos sale de la documentación. Si tu salida dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. El recorrido en la fuente

- **Qué devuelve la raíz:** un NS, que nombra al servidor que sigue, y un A, con la dirección de ese servidor. Es la derivación con su dirección de ayuda.
- **Cómo se empieza:** la dirección de uno o más servidores raíz se conoce por fuera del DNS. Viene en la configuración del servidor local.
- **Quién recorre:** el servidor local. La computadora le hace una sola consulta. El libro da dos ventajas: solo los servidores tienen que saber dónde está la raíz, y el servidor local ve las respuestas de todos sus clientes, así que puede guardarlas y reusarlas.
- **Cuántos servidores:** cuatro. La raíz da el de `edu`; ese, el de `princeton.edu`; ese, el de `cs.princeton.edu`, y el último da la dirección.
- **Qué agrega la lectura:** el libro dice que al vencer se saca de la caché. El RFC 8767, que es posterior, permite usar una respuesta vencida cuando los servidores de la zona no contestan.

## 2. Recorrer una delegación y romperla

| Pregunta | `ns-raiz` | `ns-test` | `ns-bicis` |
| --- | --- | --- | --- |
| `turnos.bicis.test` `A` | preguntale a `ns.test.` | preguntale a `ns.bicis.test.` | `203.0.113.20` |
| `turnos.bicis.test` `AAAA` | preguntale a `ns.test.` | preguntale a `ns.bicis.test.` | NODATA |
| `fichas.bicis.test` `A` | preguntale a `ns.test.` | preguntale a `ns.bicis.test.` | NXDOMAIN |
| `otro.test` `A` | preguntale a `ns.test.` | NXDOMAIN | rechaza |

La tercera fila es la que más se falla. `ns-test` no dice que `fichas` no existe: no lo sabe, porque delegó todo lo que está debajo de `bicis.test.`. En la cuarta, en cambio, `otro.test` está en su zona y puede decir que no. `ns-bicis` rechaza porque nadie le delegó ese nombre; un rechazo tampoco dice si existe.

Los tres primeros recorridos pasan por los tres servidores. El de `otro.test` termina en el segundo.

**Las tres fallas:**

| | Qué recibe quien pregunta | Dónde está la falla | Reparación |
| --- | --- | --- | --- |
| A | SERVFAIL | En `ns-test`: falta la dirección de ayuda | Agregar `ns.bicis.test. 86400 A 203.0.113.53` |
| B | SERVFAIL | En `ns-test`: la dirección de ayuda es la de él mismo, `198.51.100.53` | Poner `203.0.113.53` |
| C | NXDOMAIN | En `ns-bicis`: el registro dice `turno`, sin la ese | Corregir el nombre |

**La segunda reparación de A:** cambiar el NS para que nombre a un servidor de **afuera** de `bicis.test.`, y que ese nombre se pueda resolver. Por ejemplo, en la zona `test.`: `bicis.test. 86400 NS dns-bicis.test.` y `dns-bicis.test. 86400 A 203.0.113.53`. En una red de verdad hay que hacer el mismo cambio en el NS de la zona `bicis.test.`, para que los dos lados digan lo mismo.

**Cuáles se separan mirando solo al resolver:** C, porque da NXDOMAIN. A y B dan SERVFAIL las dos, y también lo daría un servidor apagado. Hay que preguntarle directo a `ns-test` y mirar la derivación: en A no trae dirección y en B trae una equivocada.

**Lo que esto no demuestra:** que en una red real el servidor conteste. El programa lee zonas, no mira rutas ni filtros.

## 3. Hasta qué hora

| Hora | Resolver | Contesta | ¿De la caché? | Vale hasta |
| --- | --- | --- | --- | --- |
| 10:00:00 | oficina | `203.0.113.20` | no | 10:05:00 |
| 10:02:00 | oficina | `203.0.113.20` | sí | 10:05:00 |
| 10:02:30 | casa | `203.0.113.80` | no | 10:07:30 |
| 10:03:00 | casa, `fichas` | NXDOMAIN | no | 10:05:00 |
| 10:04:30 | casa, `fichas` | NXDOMAIN | sí | 10:05:00 |
| 10:04:40 | oficina, `fichas` | `203.0.113.90` | no | 10:09:40 |
| 10:06:00 | oficina | `203.0.113.80` | no | 10:11:00 |
| 10:06:10 | casa, `fichas` | `203.0.113.90` | no | 10:11:10 |
| 10:07:20 | casa | `203.0.113.80` | sí | 10:07:30 |
| 10:09:00 | oficina | `203.0.113.80` | sí | 10:11:00 |
| 10:09:10 | casa | SERVFAIL | no | — |
| 10:09:30 | oficina, `AAAA` | SERVFAIL | no | — |
| 10:16:00 | casa | `203.0.113.80` | no | 10:21:00 |
| 10:16:10 | oficina, `AAAA` | NODATA | no | 10:18:10 |

- **10:02:00 y 10:02:30:** la oficina usa una copia anterior al cambio y casa preguntó después.
- **10:04:30 y 10:04:40:** casa guardó el «no» antes de que se creara el nombre; la oficina nunca había preguntado.
- **10:09:00 y 10:09:10:** la copia de la oficina todavía vale; la de casa venció a las 10:07:30 y no hay a quién preguntarle.
- **10:09:30:** NODATA es algo que dice el servidor con autoridad. Nadie lo había preguntado antes, así que no hay copia, y el servidor está callado. La oficina tiene guardado el `A`, y eso no dice nada del `AAAA`.
- **Por qué no molesta que el programa olvide las fallas:** las dos consultas que fallan se repiten más de seis minutos después, y una falla se recuerda cinco como mucho.

La ronda es distinta cada vez. Si `check.sh` dice «revisala», el error más común es contar el vencimiento desde el cambio y no desde la consulta que guardó la copia. El segundo es usar el número equivocado del SOA: vale el menor.

## 4. Los mismos servidores, de cerca

**Con máquina virtual, lo que cabe esperar según la documentación:**

- Los dos primeros servidores contestan sin error y con `ANSWER` vacía. El NS viene en `AUTHORITY` y su dirección, en `ADDITIONAL`. El tercero trae la dirección en `ANSWER`.
- Para `fichas`, `status` es `NXDOMAIN`. Para `AAAA`, `status` es `NOERROR`, sin `ANSWER` y con el SOA en `AUTHORITY`: eso es NODATA. Una derivación también es `NOERROR` sin `ANSWER`, pero trae NS y no SOA.
- Si `armar` dijo que `dnsmasq` guarda copias, la dirección vieja se ve en `10.11.0.53` hasta 300 segundos después de la **primera** consulta del punto 3, no del cambio. `203.0.113.53` da la nueva apenas relee la zona.
- Con el servidor frenado, `turnos` contesta mientras valga la copia. Para `nuevo` no hay copia: lo que veas, silencio o un error, depende de `dnsmasq`. Si es silencio, no quiere decir que `dnsmasq` esté caído: espera a un servidor que no contesta, y `dig` se cansa antes.
- Al borrar, `diff` no tendría que mostrar nada, porque las direcciones estaban dentro de `rd11`.

**Sin máquina virtual:**

- Los repetidos son el NS de `bicis.test.` y la dirección de `ns.bicis.test.`. En `test.zone` son la delegación y su ayuda: dicen a quién preguntarle. En `bicis.zone` son los datos de la propia zona. Si no coinciden, un resolver puede terminar en un lado o en el otro según a quién le creyó.
- El «no» dura 120 segundos: el menor entre el TTL del SOA, que sale de `$TTL 600`, y su último número.
- Un guion que cumple, entre muchos:

  ```text
  10:00:00 oficina pregunta turnos.bicis.test A
  10:00:30 oficina pregunta turnos.bicis.test A
  10:01:00 cambia ns-bicis turnos.bicis.test 300 A 203.0.113.80
  10:02:00 oficina pregunta turnos.bicis.test A
  10:05:10 oficina pregunta turnos.bicis.test A
  10:06:00 calla ns-bicis
  10:07:00 oficina pregunta turnos.bicis.test A
  10:07:10 oficina pregunta nuevo.bicis.test A
  ```

  La copia nueva vence a las 10:10:10. Si la consulta de las 10:07:00 pasa a las 10:10:30 y queda al final, para respetar el orden de las horas, da SERVFAIL.
- Tres cosas que el programa no puede mostrar: cuánto tarda cada respuesta, un mensaje UDP que se pierde y se repite, y un resolver que guarda menos o más de lo que dice el TTL.

## 5. La mudanza que salió mal

**Punto por punto.**

1. **No se sigue.** El TTL de 120 solo lo reciben los que preguntan desde las 13:30. Quien preguntó a las 13:29:59 guardó la dirección vieja por 21600 segundos.
2. **Sostenido solo para la oficina.** Prueba que ese resolver no tenía una copia vigente. No dice nada de los demás.
3. **Las llamadas cierran con la cuenta; la explicación, no.** Nada se propaga: vencían copias. Y sí se podía hacer algo: bajar el TTL seis horas antes o dejar prendido el servidor viejo hasta las 19:30.
4. **No hay evidencia de que el registro estuviera mal.** El «no» que guardó el resolver de la socia a las 18:10:30 duraba 120 segundos, hasta las 18:12:30. A las 18:12:00 todavía valía y a las 18:13:00 ya no: la espera alcanza para explicarlo. Que ande después de rehacerlo no prueba que rehacerlo lo arregló. Se sabía preguntándole directo a `ns-bicis` a las 18:12:00.

**Hasta qué hora:** 13:30 + 6 horas = 19:30, para los resolvers que respetan el TTL. Las 19:00 entran.

**Qué contestaba el resolver de esos socios:** una dirección, la `203.0.113.20`. El DNS les funcionaba. Lo que fallaba era lo que venía después: conectarse a un equipo apagado.

**Lo que no se puede saber con la nota:** cuántos resolvers tenían la copia y desde cuándo, si alguna llamada fue por otra causa y si algún programa guardaba la dirección por su cuenta.

**Un plan que cierra:**

```text
12:00:00 cambia ns-bicis turnos.bicis.test 600 A 203.0.113.20
17:00:00 cambia ns-bicis turnos.bicis.test 600 A 203.0.113.80
18:00:00 cambia ns-bicis turnos.bicis.test 14400 A 203.0.113.80
```

| Cambio | Lo que había antes | Vence a más tardar |
| --- | --- | --- |
| 12:00:00 | la vieja, TTL 14400 | 16:00:00 |
| 17:00:00 | la vieja, TTL 600 | 17:10:00 |
| 18:00:00 | la nueva, TTL 600 | no importa: es la nueva |

Cualquier plan que cumpla dos cuentas sirve. Primero: el TTL largo se deja de usar a las 14:00:00 o antes, porque 14:00 + 4 horas son las 18:00. Segundo: la hora del cambio de dirección, desde las 17:00:00, más el TTL corto no pasa de las 18:00:00. También vale poner 14400 en el mismo cambio de dirección. Es menos prudente: si el servidor nuevo falla, volver atrás tarda hasta cuatro horas.

**Aun con el plan perfecto,** antes de apagar conviene mirar si al servidor viejo le siguen llegando pedidos.

## Los dos ejercicios de las lecturas

- **La mudanza del sábado, lectura 2:** las copias con TTL 7200 vencen a más tardar a las 14:00. La última copia con la dirección vieja vence a las 15:05, porque desde las 14:00 todas duran 300 segundos. Apagar el servidor viejo a las 15:00 está mal: hay que esperar por lo menos hasta las 15:05. Si el TTL se bajara a las 14:00, una copia guardada justo antes duraría hasta las 16:00, una hora después del cambio.
- **El vivero, lectura 3:** si faltara el registro de `riego`, se recibiría NXDOMAIN, o NODATA si el nombre existiera con otro tipo. `stock` puede contestar desde la caché aunque los servidores estén caídos. Lo separa preguntarle directo a un servidor de `vivero.test`.

> **Fuente:** el recorrido y sus ventajas, del §9.3.1 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/applications/infrastructure.html), de Larry Peterson y Bruce Davie. Las direcciones de ayuda y qué dice cada lado de una delegación, del §4.2 de [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034.html). Cómo se separan una derivación, un NODATA y un NXDOMAIN, del §2 de [RFC 2308](https://www.rfc-editor.org/rfc/rfc2308.html). Las respuestas vencidas, de [RFC 8767](https://www.rfc-editor.org/rfc/rfc8767.html), y cuánto se recuerda una falla, del §3.2 de [RFC 9520](https://www.rfc-editor.org/rfc/rfc9520.html). Todo eso solo se enlaza. El resto es propio.
