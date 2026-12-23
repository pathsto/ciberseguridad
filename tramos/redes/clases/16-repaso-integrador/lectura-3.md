# Decirlo sin ayuda y cerrar el tramo

## Qué pide el tramo sin ayuda

Son dos partes. Las hacés por tu cuenta, sin ayuda, y te corregís vos:

- **Una práctica.** En una máquina virtual propia y sin conexión, reparás una red con más de una falla. Antes de cada cambio escribís qué esperás que pase.
- **Un oral.** En voz alta o por escrito, explicás una captura que no viste, defendés una decisión de tu proyecto, predecís el efecto de un cambio y lo comprobás, y contestás preguntas de dos tramos anteriores.

Los desafíos, problemas sin pasos ni pistas, son para practicar. Todavía no hay ninguno publicado en este tramo, y eso no frena nada.

Lo que se mira es el camino, más que la respuesta. «No sé si fue el servidor o el filtro; lo separo mirando ahí» vale más que acertar sin poder decir cómo.

## Tres frases que conviene cambiar

| Frase | Qué le falta | Una que se puede comprobar |
| --- | --- | --- |
| «El servidor lo rechaza» | saber quién contestó | «Volvió un RST. En la captura del servidor se lo ve salir, así que fue él» |
| «Es el firewall» | una prueba que dé distinto si no lo es | «El pedido entra al router y no sale. Con esa regla corregida, sale» |
| «Ya funciona» | desde dónde, y por qué versión de IP | «Abre desde la oficina, por IPv4 y por IPv6. Desde visitas sigue cerrado» |

## Cerrar el proyecto

El proyecto es una red chica en tu máquina virtual. Revisá que esté cada pieza:

| Pieza | Qué se tiene que ver |
| --- | --- |
| Tres redes unidas por un router | Planificadas por vos, con IPv4 e IPv6 |
| DHCP y anuncios de IPv6 | Un equipo recién conectado queda configurado solo |
| DNS y una página por HTTPS | Se abre por su nombre, con un certificado que el cliente comprueba |
| Tabla de permisos | Las filas del sí y las del no, cada una con su prueba |
| Scripts | La red se arma y se borra de nuevo |
| Informe | Qué decidiste, qué comprobaste, qué falló y qué quedó sin probar |
| Ayuda, si hubo | Qué pediste, qué descartaste y cómo comprobaste lo que aceptaste |

Lo validás vos: nadie más tiene que aprobarlo. En [`validar-proyecto.md`](https://github.com/pathsto/ciberseguridad/blob/main/tramos/redes/evaluacion/validar-proyecto.md) hay un prompt, un texto para pegarle a tu asistente, y una lista corta para hacerlo sin asistente. Si algo queda en «todavía no», lo corregís y volvés a validar.

## Decidí sin ayuda

Caso ficticio. En un club de kayak, los botes se reservan en `reservas`, un servidor de otra red. Desde la red de socios no abría: quedaba sin respuesta. Lena sacó **todas** las reglas del router y abrió. Anotó: «Era el firewall. Lo dejé sin reglas y quedó solucionado».

Antes del chequeo escribí qué parte de esa nota está probada, qué parte no y qué harías vos a continuación. La lectura no lo resuelve.

## Para llevarte

- Un mensaje de error dice hasta dónde llegó el pedido. Lo que ya pasó no hace falta revisarlo de nuevo.
- «Rechazada» quiere decir que algo contestó. Falta saber quién.
- Una prueba sirve para elegir entre dos causas si con cada una esperás un resultado distinto.
- Si el mensaje no cambia, mirá si el pedido llega más lejos antes de deshacer.
- «Anda» vale para un equipo, un camino y una versión de IP. Lo demás hay que probarlo.

> **Fuente:** lo que piden la práctica, el oral y el proyecto sale del [plan del tramo](https://github.com/pathsto/ciberseguridad/blob/main/tramos/redes/tramo.json) y de [la guía de desafíos](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md). Las tablas y el caso son propios.
