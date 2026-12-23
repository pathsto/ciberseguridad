# Una resolución de referencia

Lo que muestra `dhcp.py` se corrió. **El laboratorio de la parte 4 no se corrió en una máquina virtual:** lo que se dice de él sale de la documentación. Si tu salida dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Los cuatro mensajes en la fuente

| Mensaje | Lo manda | ¿Dice que va a todos? |
| --- | --- | --- |
| DHCPDISCOVER | el cliente | Sí (paso 1) |
| DHCPOFFER | cada servidor que contesta | No: el paso 2 dice que se lo transmite al cliente |
| DHCPREQUEST | el cliente | Sí (paso 3) |
| DHCPACK | el servidor elegido | No: el paso 4 dice que le responde |

Los servidores no elegidos lo toman como aviso de que el cliente rechazó su oferta. Antes de usar la dirección, el cliente tendría que preguntar por ella, por ejemplo con ARP. Si alguien ya la tiene, manda un DHCPDECLINE y empieza de nuevo.

En la respuesta a un DHCPREQUEST dicen `MUST` la duración y el servidor. El tipo de mensaje va siempre: su renglón dice cuál es. La máscara y el router entran en «All others», con `MAY`: pueden estar o no. **Un ACK sin router es un mensaje válido.** El protocolo no avisa que falta, y el cliente queda con dirección y sin salida.

## 2. Un ACK, byte por byte

| Bytes | Opción | Valor |
| --- | --- | --- |
| `35 01 05` | 53, tipo | ACK |
| `36 04 0a 28 00 02` | 54, servidor | `10.40.0.2` |
| `33 04 00 00 70 80` | 51, duración | 28800 s, 8 horas |
| `3a 04 00 00 38 40` | 58, T1 | 14400 s, 4 horas |
| `3b 04 00 00 62 70` | 59, T2 | 25200 s, 7 horas |
| `01 04 ff ff ff 00` | 1, máscara | `255.255.255.0`, `/24` |
| `03 04 0a 28 00 02` | 3, router | `10.40.0.2` |
| `06 04 0a 28 00 02` | 6, DNS | `10.40.0.2` |
| `ff` | fin | |

`yiaddr` es `0a 28 00 72`: `10.40.0.114`.

**El dato que no corresponde es el router.** Dice `10.40.0.2`, el propio servidor, y el de esta red es `10.40.0.1`. Una explicación posible es que nadie escribió esa opción: `dnsmasq` entrega entonces su propia dirección. El mensaje solo no lo prueba, porque alguien pudo haberla escrito mal. Se confirma mirando la configuración del servidor. Nada en el ACK se ve raro: hace falta el plano para notarlo.

El origen `0.0.0.0` está en el DISCOVER y en el REQUEST. Los cuatro tienen el mismo `xid` y la misma dirección física del cliente. El REQUEST agrega la opción 54, a qué servidor eligió, y la 50, qué dirección pide.

La ronda es distinta cada vez. Si `check.sh` dice «revisala», volvé a contar desde el largo de la opción anterior. Si dice «no se entiende», mirá cómo escribiste el dato: acepta `/24` o `255.255.255.0`, y `8h` o `28800`.

## 3. Un dato por vez

| Variante | Impresora | Turnos, por número | Sitio, por número | Turnos, por nombre |
| --- | --- | --- | --- | --- |
| a, router que no reenvía | llega | no | no | no |
| b, sin router | llega | no | no | no |
| c, máscara `/16` | llega | no | **llega** | no |
| d, DNS que no contesta | llega | llega | llega | no |
| e, sin servidor | no | no | no | no |

- **a y b** tienen la misma fila. En a, el servidor recibe los paquetes y no los reenvía: suele verse como una espera. En b no hay ruta y el error aparece enseguida. Sin probar nada, las separa el router que muestra la configuración: uno equivocado o ninguno.
- **En a y en b el nombre sí se resuelve.** El servidor DNS es un vecino y contesta `10.40.7.20`. Lo que falla es llegar a esa dirección. Quien diga «es el DNS» se equivoca de dato.
- **En c** el equipo cree que `10.40.7.20` está en su cable y lo busca por ARP. Para `203.0.113.50` usa el router, que está bien.

**Un orden corto:** mirar si tiene una dirección de esta red separa la e. Después, el sitio de afuera por número: si no llega, es a o b, y las separa el router recibido. Si llega, turnos por número: si no llega, es c; si llega, es d. Hay otros órdenes igual de buenos. Lo que no sirve es empezar por el nombre, porque falla en las cinco.

## 4. Corregir y esperar

**La renovación.** T1 es a las 12 horas, T2 a las 21 y el vencimiento a las 24. A las 12 el servidor calla. Faltan 9 horas para T2, así que vuelve a intentar 4 horas y media después, a las 16 h 30 min, y ahí contesta. El plazo nuevo se cuenta desde ese pedido: hasta las 40 h 30 min. Nunca se quedó sin red.

**Con máquina virtual**, esto es lo esperable:

- **El intercambio:** cuatro mensajes distintos. El DISCOVER puede repetirse: antes de entregar una dirección, `dnsmasq` prueba con un `ping` si alguien la usa. El ACK trae `Default-Gateway` con `10.40.0.2`, y la ruta por defecto del cliente apunta ahí.
- **Los `ping`:** `10.40.0.1` contesta, porque es un vecino. `10.40.7.20` no: el paquete va a `10.40.0.2`, que no reenvía.
- **Después de corregir el servidor:** la ruta sigue mal hasta que el cliente renueva, alrededor de un minuto después del último ACK. En la captura aparecen un REQUEST y un ACK, sin DISCOVER ni OFFER, y el REQUEST sale de `10.40.0.114` hacia `10.40.0.2`. Que cambie sola es el punto: el dato nuevo viaja en la renovación.
- **Con el servidor apagado:** conserva la dirección hasta que vence, dos minutos después del último ACK. Cerca del final, el REQUEST va a todos. Después vuelve a los DISCOVER.
- **Al borrar,** `diff` no tendría que mostrar nada.

**Sin máquina virtual:**

1. El dato malo viaja en el OFFER y en el ACK.
2. Con la línea `tiene`, `recepcion` sigue sin salida aunque el servidor ya esté bien. Al borrarla, llega a todo. El servidor no le avisa a nadie: hay que volver a pedir.
3. `recepcion` recibe `10.40.0.114`, y `consultorio`, nada. Desde `consultorio` se ve lo mismo que en la variante e: un DISCOVER sin respuesta. Los separa el servidor: si está encendido, si el pedido llegó y si le quedan direcciones.
4. Insiste desde las 4 horas, a las 7 les pide a todos y a las 8 deja de usar la dirección. El servidor vuelve a las 9: hubo cerca de una hora sin red.
5. Por ejemplo: cuánto tarda cada mensaje, si el cliente repite un pedido y qué otras opciones manda un servidor de verdad.

## 5. El informe del centro de jubilados

**Punto por punto.**

1. **No se sigue.** Es la misma frase para tres síntomas distintos: `mesa` no sale, `aula1` sale y falla solo con nombres, y `aula2` no tiene una dirección de la red.
2. **Falso.** `169.254.x.x` se la puso la propia computadora. El registro lo confirma: el servidor recibió el pedido y no contestó.
3. **No se sigue.** Imprimir usa la dirección y la máscara, y va directo. No prueba nada del router. Su router es `172.22.8.254`, que ya no está. Y `aula1` llega a un sitio de afuera, así que el proveedor anda.
4. **No se sigue.** `mesa` recibió sus datos a las 08:00 y los conserva. El cambio de las 10:30 le sirvió a `aula1`. Volver atrás rompería lo que anda.
5. **Sostenido.** Para llegar a `198.51.100.20` usó ese router.

**De dónde salió cada dato.**

| Equipo | Qué falla | Causa |
| --- | --- | --- |
| `mesa` | router y DNS viejos | Los recibió a las 08:00, antes de los cambios |
| `aula1` | DNS viejo | El servidor todavía entrega `172.22.8.254` |
| `aula2` | no recibió nada | El rango tiene dos direcciones y ya están prestadas |

**Los cambios, en orden.**

| Cambio | Qué miro después | Qué espero |
| --- | --- | --- |
| 1. Rango `172.22.8.120` a `172.22.8.220` | `aula2`, que sigue preguntando | Recibe una dirección de la red y llega a `198.51.100.20` |
| 2. DNS `172.22.8.5` | La configuración que entrega el servidor | **En las computadoras no cambia nada todavía** |
| 3. Hacer que `mesa` y `aula1` vuelvan a pedir. También `aula2`, si ya había recibido el DNS viejo | El router y el DNS de cada una, y después el archivo por su nombre | Router `172.22.8.1`, DNS `172.22.8.5`, y el archivo abre |

Conviene hacer juntos los cambios 1 y 2: así nadie más recibe el DNS viejo. El orden entre ellos no importa. Lo que no puede ir primero es el 3: volverían a recibir los datos malos. En `trabajo/centro.txt`, el 3 es borrar las dos líneas `tiene`. Si queda la de `aula1`, el comprobador la rechaza: sigue con el DNS viejo.

Valen otras reparaciones. El rango puede ser otro, si alcanza y queda entre `172.22.8.100` y `172.22.8.240`. Fuera de ahí no se sabe qué hay. Dejar además el `172.22.8.254`, como segundo router o como otro DNS, pasa el comprobador con un aviso: ese aparato ya no está, y un equipo que lo use va a esperar una respuesta que no llega. Acortar el préstamo no arregla nada hoy, y ayuda la próxima vez que se cambie un dato.

**`mesa` sola.** Recibió 24 horas a las 08:00: T1 es a las 20:00. Ahí habría renovado y recibido los datos nuevos.

**Qué me haría cambiar de idea.** Que `mesa`, después de volver a pedir, muestre el router `172.22.8.1` y siga sin salir. O que en la lista del servidor haya direcciones libres: entonces el silencio con `aula2` tiene otra causa.

**Lo que no se puede saber con estos datos.** Si hay otros equipos con el router viejo, conectados antes de las 10:00. Si el archivo está encendido: `aula1` no llegó a probarlo por su número. Y si, además del rango, `aula2` tiene otro problema.

> **Fuente:** los mensajes, las opciones obligatorias y la renovación, de los §§3.1, 4.3.1, 4.3.2 y 4.4.5 de [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html). Los códigos, de [RFC 2132](https://www.rfc-editor.org/rfc/rfc2132.html). El router que se entrega por defecto y el `ping` previo, de `--dhcp-option` y `--no-ping` en [dnsmasq(8)](https://manpages.debian.org/trixie/dnsmasq-base/dnsmasq.8.en.html). Que el cliente aplica los datos nuevos al renovar, de [dhcpcd(8)](https://manpages.debian.org/trixie/dhcpcd-base/dhcpcd.8.en.html). `169.254.0.0/16`, de [RFC 3927](https://www.rfc-editor.org/rfc/rfc3927.html). Todo eso solo se enlaza. El resto es propio.
