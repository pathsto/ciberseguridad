# Pedir una dirección sin tener ninguna

## La notebook de recepción

Caso ficticio. Una veterinaria estrena una notebook, `recepcion`. Se la enchufa a la red y a los pocos segundos ya imprime en la impresora del local. Pero no abre el sistema de turnos, que está en otra red, ni ningún sitio de afuera. Las demás computadoras andan.

Nadie configuró la notebook a mano. Lo que tiene se lo dio la red. Para saber qué salió mal hay que ver primero cómo se lo dio.

## El problema de empezar

Un paquete IP necesita dos direcciones: de quién sale y a quién va. `recepcion` no tiene la primera, porque es justo lo que quiere pedir. Tampoco la segunda, porque no sabe quién las reparte.

**DHCP** (*Dynamic Host Configuration Protocol*) lo resuelve con dos direcciones especiales:

- **Origen `0.0.0.0`**: «todavía no tengo dirección».
- **Destino `255.255.255.255`**: «para todos los de esta red». La trama también va a todos, a la dirección física `ff:ff:ff:ff:ff:ff`. Es un **broadcast**.

Los mensajes viajan por UDP. El servidor escucha en el puerto 67 y el cliente, en el 68.

## Cuatro mensajes

En la veterinaria, el servidor DHCP es `10.40.0.2`. Este es el intercambio. Lo armó un programa de la clase, `dhcp.py`: no se capturó en una red.

| | Mensaje | Lo manda | Origen IP | Destino IP | Qué dice |
| --- | --- | --- | --- | --- | --- |
| 1 | DISCOVER | `recepcion` | `0.0.0.0` | `255.255.255.255` | ¿Hay alguien que reparta direcciones? |
| 2 | OFFER | el servidor | `10.40.0.2` | `10.40.0.114` | Te ofrezco `10.40.0.114`, con estos datos |
| 3 | REQUEST | `recepcion` | `0.0.0.0` | `255.255.255.255` | Pido `10.40.0.114`, la que ofreció `10.40.0.2` |
| 4 | ACK | el servidor | `10.40.0.2` | `10.40.0.114` | Confirmado: es tuya por ocho horas |

Hay tres cosas para mirar despacio.

**Por qué el REQUEST también va a todos.** `recepcion` ya sabe quién es el servidor, pero puede haber más de uno y recibir varias ofertas. Con un solo mensaje para todos, el elegido se entera de que lo eligieron y los demás, de que pueden usar esa dirección para otro. El REQUEST lleva escrito a quién eligió.

**Por qué el origen sigue siendo `0.0.0.0`.** Un OFFER es una oferta, no una entrega. El servidor ni siquiera está obligado a guardar la dirección mientras espera. Recién con el ACK queda confirmada. Y antes de usarla, el cliente tendría que preguntar por **ARP** si alguien ya la tiene. ARP averigua qué dirección física corresponde a una IP de la misma red: se pregunta a todos y contesta quien la tiene.

**Cómo llegan las respuestas a quien todavía no tiene dirección.** El servidor arma la trama con la dirección física que el cliente puso en su pedido. No necesita preguntarla por ARP, y nadie podría contestarle. Algunos clientes no pueden recibir un paquete dirigido a una IP que todavía no tienen. Esos lo avisan en el pedido, y el servidor les contesta a todos.

De ahí sale un cuidado para cuando captures: si mirás desde **otra** computadora de la red, vas a ver los pedidos, que son para todos. Las respuestas pueden no aparecer, porque el switch se las entrega solo a quien pidió.

## Cómo se reconoce cada respuesta

En una red pueden pedir varios equipos a la vez, y todos escuchan en el puerto 68. Por eso cada cliente pone en su pedido un número al azar, `xid`, y el servidor lo repite en la respuesta. Si no coincide, el cliente la descarta.

## Dos variantes normales

- **Un cliente que recuerda su dirección** puede saltear los dos primeros mensajes y empezar con un REQUEST: «¿puedo seguir con esta?». Si el servidor no puede aceptarlo, lo esperable es un **NAK**, el mensaje que dice que no, y el cliente empieza de cero. Una captura con dos mensajes no está incompleta por eso.
- **Un servidor en otra red.** Un router no pasa un broadcast a otra red. Para no poner un servidor en cada una, un equipo de esa red, casi siempre el router, hace de *relay agent*: recibe el pedido y se lo reenvía al servidor, a su dirección.

> **Fuente:** los cuatro mensajes, a quién van y por qué el REQUEST avisa a los demás, de los §§3.1 y 3.2 de [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html); los puertos, el origen `0.0.0.0` y la entrega con la dirección física, de su §4.1; el `xid`, del §4.4.1. El *relay agent* y que un router no reenvía ese broadcast, del §3.3.7 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), de Larry Peterson y Bruce Davie. Todo eso solo se enlaza. El caso, la tabla y el programa son propios.
