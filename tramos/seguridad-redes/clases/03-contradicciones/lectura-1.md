# Nadie comprueba quién contesta

## Una dirección, dos equipos

Caso ficticio. Un taller de mimbre tiene un servidor, `pedidos`. En `caja` hay un programa que guarda una captura de lo que llega. La lista de equipos, que alguien escribió antes, dice esto:

| Equipo | Dirección IP | Dirección MAC |
| --- | --- | --- |
| `pedidos` | `192.168.44.5` | `00:00:5e:00:53:05` |
| `caja` | `192.168.44.20` | `00:00:5e:00:53:20` |

La **MAC** es la dirección de la placa de red. En la red local, las tramas se entregan por MAC. Para averiguar la de un vecino se usa **ARP**: se pregunta a todos quién tiene una IP, y alguien contesta. De acá en adelante, una MAC se nombra por sus dos últimos dígitos.

La captura de `caja` trae cuatro paquetes:

| N.º | Hora | Qué dice |
| --- | --- | --- |
| 1 | 09:10 | `caja` pregunta quién tiene la `.5` |
| 2 | 09:10 | Respuesta: la `.5` está en `:05` |
| 3 | 09:40 | Aviso para todos: la `.5` está en `:5c` |
| 4 | 09:41 | `caja` manda algo a la `.5`, en una trama dirigida a `:5c` |

El 3 llegó sin que nadie preguntara. Es normal: un equipo que recién toma una dirección lo anuncia así. Y el 4 muestra que `caja` lo aceptó.

## Tres protocolos que creen

ARP no tiene cómo comprobar quién contesta. Tampoco lo hacen, tal como se usan casi siempre, los otros dos protocolos con los que un equipo se ubica en la red:

| | ARP | DHCP | Anuncio de router de IPv6 |
| --- | --- | --- | --- |
| Qué averigua un equipo | Qué MAC tiene una IP | Qué dirección, qué router y qué servidor de nombres (DNS) usar | Qué router hay y con qué prefijo armar su dirección |
| Quién tendría que contestar | El equipo que tiene esa IP | El servidor DHCP | El router |
| Quién puede contestar | Cualquiera de la red local | Cualquiera de la red local | Cualquiera de la red local |
| Qué cambia si contesta otro | A quién se le entrega lo que va a esa IP | Por dónde sale y a quién le pregunta los nombres | Suma un router y una dirección |

Hay versiones que sí comprueban, con claves. El RFC 6104, de 2011, dice que se usan muy poco.

Las reglas del router tampoco ayudan. Estos mensajes van de un equipo a otro por el switch, sin cruzar el router.

## El caso resuelto

Cuando un mensaje no coincide con la lista hay una **contradicción**. Es una pregunta abierta, no un ataque. Se trabaja en cuatro pasos.

**1. Comparar con la lista.** Dice `:05`. El paquete 3 dice `:5c`.

**2. Escribir qué está probado**, con el número de paquete:

- Llegó un mensaje que une la `.5` con `:5c` (paquete 3).
- `caja` mandó a `:5c` algo que era para `pedidos` (paquete 4).

No está probado qué equipo es `:5c`, si alguien leyó lo que recibió ni por qué pasó.

**3. Escribir dos explicaciones que sigan en pie:**

- A `pedidos` le cambiaron la placa, y nadie corrigió la lista.
- Otro equipo usa la dirección de `pedidos`, por error o a propósito.

**4. Buscar el dato que las separa.** En `pedidos`, con su teclado, el comando `ip link` muestra las MAC de sus placas. Si aparece `:5c`, es la primera. Si solo tiene `:05`, es la segunda.

El dato no puede salir de otro mensaje de ARP. Quien contesta escribe la MAC y la IP que quiere, así que preguntar de nuevo por la red es volver a creerle a la misma fuente.

Antes del chequeo, tapá los cuatro pasos y repetilos en papel.

> **Fuente:** que quien recibe un ARP actualiza la pareja que ya tenía, sin ningún control, de «Packet Reception» del [RFC 826](https://www.rfc-editor.org/rfc/rfc826.html); un sistema puede ser más cuidadoso. El aviso al tomar una dirección, del §2.3 del [RFC 5227](https://www.rfc-editor.org/rfc/rfc5227.html). Que cualquiera puede montar un servidor DHCP con datos falsos, del §7 del [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html). Que un equipo cualquiera puede anunciarse como router, del §11.1 del [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861.html). El poco uso de las versiones con claves, de los §§3.4 y 5.2 del [RFC 6104](https://www.rfc-editor.org/rfc/rfc6104.html). Todos se enlazan, sin copiarlos. El caso, las tablas y los cuatro pasos son propios.
