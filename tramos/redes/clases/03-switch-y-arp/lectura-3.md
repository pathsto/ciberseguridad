# Dos tablas que vencen por separado

## No son la misma tabla

En la red del estudio hay dos clases de tabla, y es fácil mezclarlas:

| | Tabla del switch | Tabla de vecinos |
| --- | --- | --- |
| Quién la tiene | El switch, una sola | Cada equipo, la suya |
| Qué une | Dirección Ethernet con **puerto** | IP con **dirección Ethernet** |
| De dónde aprende | Del origen de cualquier trama | De los mensajes de ARP |
| Si falta una entrada | Manda por todos los puertos | Pregunta con un broadcast |
| En Linux se mira con | `bridge fdb show` | `ip neigh` |

Ninguna de las dos le avisa a la otra cuando cambia.

## Por qué vencen

Las dos son copias de algo que puede cambiar: un equipo se muda de puerto, o le cambian la placa de red. Por eso cada entrada tiene un plazo. El libro de la clase da 120 segundos en su ejemplo de switch y unos 15 minutos para la tabla de vecinos. Son números de ejemplo: cada sistema tiene los suyos.

Linux es más cuidadoso que «vence y se borra». Pasado un rato sin confirmación, marca la entrada como `STALE`, dudosa. La sigue usando y, si hay algo para mandar, la vuelve a confirmar. Primero le pregunta **solo a ese equipo**. Si no contesta, recién ahí manda el broadcast.

Que venzan por separado explica una observación rara. `edicion` le manda una foto a la impresora después de un rato de silencio. Todavía la tiene en su tabla de vecinos, así que no pregunta. Pero el switch ya la olvidó, y esa trama sale por **todos** los puertos. En `notebook` aparece una trama ajena, sola. Nadie configuró nada mal. Cuando la impresora contesta, el switch la aprende otra vez.

## Lo que falta y lo que está viejo

No es lo mismo una entrada que falta que una entrada equivocada.

Caso ficticio. `notebook` se conecta por un switch chico que hay en su sala, y ese switch chico va al puerto 3 del principal. Alguien se la lleva a la otra sala, donde otro switch chico va al puerto 5. Los dos switches chicos siguen encendidos. Hasta que `notebook` mande algo, el principal sigue creyendo que está en el 3:

- con la entrada **vieja**, las tramas para `notebook` salen solo por el 3 y se pierden;
- **sin** la entrada, saldrían por todos los puertos, también por el 5, y llegarían.

Se arregla cuando `notebook` manda cualquier trama, o cuando la entrada vence. Por eso «reinicié el switch y anduvo» no prueba que el switch estuviera roto: reiniciar vacía su tabla. Y puede vaciar otras: corta los enlaces, y Linux, por defecto, borra los vecinos de una interfaz que pierde el enlace.

## Lo que una captura no ve

En una red con switch, un equipo ve lo suyo, los broadcast y lo que el switch no supo dónde mandar. Que en tu captura no aparezca una conversación entre otros dos **no dice nada** sobre si existió. Para saber si algo llegó a la impresora hay que mirar en la impresora, o preguntarle al switch.

## Una confianza que conviene conocer

ARP no comprueba quién contesta, y un equipo puede actualizar su tabla con una respuesta que nunca pidió: una pareja falsa se detecta vigilando qué dirección Ethernet usa cada IP, como hace el programa `arpwatch`, y se evita con switches que comparan los mensajes de ARP con la lista de qué equipo va en cada puerto.

Un aviso de `arpwatch` dice que una pareja cambió, no por qué. Un router nuevo da el mismo aviso. Primero se compara la dirección con la del equipo verdadero.

## Para decidir sin ayuda

Caso ficticio. En el estudio, `edicion` no puede imprimir. En `edicion`, `ip neigh` muestra la IP de la impresora con una dirección Ethernet, en estado `STALE`. En la tabla del switch, la impresora no figura.

Alguien propone: «Hay que cargar a la impresora a mano en el switch. Sin esa entrada, las tramas no le llegan». Antes del chequeo, decidí si es cierto y qué mirarías después.

## Para llevarte

- El switch aprende del **origen** y decide con el **destino**. Si no lo conoce, manda por todos los puertos menos el de entrada.
- ARP pregunta por la IP de **a quién se le entrega ahora**: el destino si está en la misma red, el router si no.
- Son dos tablas, en lugares distintos, y vencen por separado. Una entrada vieja puede hacer más daño que una que falta.
- No ver una trama en tu cable no prueba que no se haya mandado.

> **Fuente:** los plazos de ejemplo y que la tabla del switch puede estar incompleta sin que la red deje de andar, de §§3.2.1 y 3.2.2 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/ethernet.html), y los 15 minutos, de su [§3.3.6](https://book.systemsapproach.org/internetworking/basic-ip.html), de Larry Peterson y Bruce Davie. Cómo confirma Linux una entrada, de [arp(7)](https://man7.org/linux/man-pages/man7/arp.7.html) e [ip-neighbour(8)](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html). Que borra los vecinos al perder el enlace, de `arp_evict_nocarrier` en [IP Sysctl](https://docs.kernel.org/networking/ip-sysctl.html). Que un equipo guarda lo que le dicen antes de mirar si era una respuesta, de «Packet Reception» del [RFC 826](https://www.rfc-editor.org/rfc/rfc826.html). Los avisos, de [arpwatch(8)](https://manpages.debian.org/trixie/arpwatch/arpwatch.8.en.html). Que un switch puede comparar lo que dicen los mensajes de ARP con el puerto por el que entran, del §4 del [RFC 6959](https://www.rfc-editor.org/rfc/rfc6959.html). Todo eso solo se enlaza. Los casos y las tablas son propios.
