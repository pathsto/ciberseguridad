# Lo que entra y lo que no

## El MTU se mide con las cabeceras IP adentro

Cada enlace tiene un tamaño máximo de paquete, el **MTU** (*Maximum Transmission Unit*). Se cuenta desde el primer byte de la cabecera IP hasta el último dato. La cabecera de Ethernet, que mide 14, no se cuenta. En una red Ethernet común el MTU es 1500.

En la clínica, el enlace entre `r1` y `r2` admite 1400. ¿Cuántos bytes de datos entran en un `ping`? El caso resuelto:

| Parte | Bytes |
| --- | --- |
| Cabecera IPv4, sin opciones | 20 |
| Cabecera ICMP del `ping` | 8 |
| Datos: 1400 − 20 − 8 | 1372 |

Con 1372 de datos el paquete mide justo 1400 y pasa. Con 1373 mide 1401 y no entra. El número que se le da a `ping -s` es el de los **datos**: quien escribe `-s 1400` manda 1428 bytes.

El límite de un camino es el del enlace **más angosto**. Que `recepcion` y `placas` tengan 1500 en su interfaz no dice nada del medio. Y un `ping` común, con 56 bytes de datos, mide 84: pasa por cualquiera de estos enlaces y no prueba nada sobre los grandes.

## Qué hace el router con el que no entra

En IPv4 depende de un bit de la cabecera, **DF** (*Don't Fragment*, «no partir»):

| Paquete demasiado grande | Qué hace el router |
| --- | --- |
| IPv4 sin DF | Lo parte en **fragmentos**. El destino los junta. Si se pierde uno, se pierde el paquete entero |
| IPv4 con DF | Lo descarta y avisa: tipo 3, código 4, con el MTU del enlace que sigue |
| IPv6 | Lo descarta y avisa: *Packet Too Big*, tipo 2, con ese MTU |

En IPv6 no hay DF porque no hay nada que elegir: **el router nunca parte**. Solo puede hacerlo quien creó el paquete. Además, su cabecera mide 40, el doble que la de IPv4. En el mismo enlace entran menos datos.

¿Y si el paquete no entra ni en el primer enlace? Con DF, no sale: `ping -M do -s 1473` desde una interfaz de 1500 da un error del propio sistema. No hubo ningún router ni ningún aviso por la red. Sin DF, o en IPv6, lo puede partir el propio equipo que lo crea.

## Para qué sirve el aviso

El aviso no es solo una queja: trae un número. Quien mandó el paquete puede achicar los siguientes a ese MTU y probar otra vez. Si más adelante hay otro enlace todavía más angosto, llega otro aviso con otro número. Así se encuentra el MTU del camino sin conocerlo de antes. Se llama **descubrimiento de MTU** (*Path MTU Discovery*), y necesita dos cosas: que el router avise y que el aviso llegue.

Fijate a quién le llega: al que mandó el paquete **grande**. Si `placas` manda una radiografía y `r2` la descarta, el aviso es para `placas`. `recepcion` solo ve que la imagen no termina de llegar.

En Linux podés pedir esa prueba con `ping -M do -s <datos> <destino>`: `do` pone DF. En otros sistemas la opción es distinta: mirá su manual. Después del primer aviso, Linux recuerda ese MTU para ese destino. El segundo intento puede fallar sin salir, con un error propio en vez del aviso del router.

## Para completar

Las cabeceras de UDP miden 8 y las de TCP, 20 si no llevan opciones.

| Enlace más angosto | Qué se manda | Cabeceras | Datos que entran |
| --- | --- | --- | --- |
| 1400 | `ping` por IPv4 | 20 + 8 | 1372 |
| 1400 | `ping` por IPv6 | 40 + 8 | … |
| 1460 | UDP por IPv4 | … | … |
| 1460 | TCP por IPv6, sin opciones | … | … |

Completá también la razón: ¿por qué en la última fila entran menos datos que en la tercera, si el enlace es el mismo?

> **Fuente:** el MTU, la fragmentación y que el destino junta los pedazos, del §3.3.2 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), de Larry Peterson y Bruce Davie. Qué trae el aviso y qué hace quien lo recibe, de los §§3 y 4 de [RFC 1191](https://www.rfc-editor.org/rfc/rfc1191.html). *Packet Too Big*, del §3.2 de [RFC 4443](https://www.rfc-editor.org/rfc/rfc4443.html). Que en IPv6 solo parte el origen, y la cabecera de 40, de los §§3 y 4.5 de [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200.html). Las cuentas de `ping -s` y las opciones de `-M`, de [ping(8)](https://man7.org/linux/man-pages/man8/ping.8.html). Todo eso solo se enlaza. El caso y las tablas son propios.
