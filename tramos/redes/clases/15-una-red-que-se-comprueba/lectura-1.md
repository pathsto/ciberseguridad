# Primero la tabla

## Tres redes y un router

Caso ficticio. Una carpintería con local a la calle tiene tres redes chicas, unidas por un router:

| Red | IPv4 | IPv6 | Quién está |
| --- | --- | --- | --- |
| `trabajo` | `10.51.10.0/24` | `2001:db8:51:10::/64` | `banco`, la computadora del taller |
| `servicios` | `10.51.20.0/24` | `2001:db8:51:20::/64` | `sierra`, el panel web de la sierra, y `nombres`, el DNS |
| `invitados` | `10.51.30.0/24` | `2001:db8:51:30::/64` | los teléfonos de quienes esperan |

Separarlas no protege nada todavía. Un router pasa paquetes de una red a otra: es su trabajo. Recién hay una separación cuando alguien decide **qué puede hablar con qué** y el router lo hace cumplir.

Lo habitual es abrir el archivo de reglas y empezar a escribir. El problema aparece después: nadie puede decir si una regla está bien, porque no hay con qué compararla. Por eso el orden es al revés: primero una tabla en castellano, después las reglas y al final una prueba por fila.

## Un caso resuelto

| # | Desde | Hacia | Protocolo y puerto | Por | ¿Pasa? | Por qué |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `trabajo` | `sierra` | TCP 8080 | IPv4 e IPv6 | sí | quien corta mira en el panel cuánto falta |
| 2 | `trabajo` | `nombres` | UDP y TCP 53 | IPv4 e IPv6 | sí | los equipos usan nombres, no direcciones |
| 3 | `invitados` | `nombres` | UDP y TCP 53 | IPv4 e IPv6 | sí | lo mismo |
| 4 | `trabajo` | el router | TCP 22 | IPv4 e IPv6 | sí | desde ahí se administra |
| 5 a 7 | cada red | el router | mensajes de vecinos | IPv6 | sí | sin esto, IPv6 no funciona |
| 8 | `invitados` | `sierra` | TCP 8080 | IPv4 e IPv6 | **no** | desde el panel se puede parar la sierra |
| 9 | `invitados` | el router | TCP 22 | IPv4 e IPv6 | **no** | nadie de visita administra el router |
| 10 | `sierra` | `banco` | TCP 22 | IPv4 e IPv6 | **no** | un panel no tiene nada que empezar |
| — | todo lo demás | | | | **no** | nadie lo pidió |

Los mensajes de vecinos son los que IPv6 usa para averiguar la dirección física del equipo de al lado, el trabajo que en IPv4 hace ARP. Si el router los descarta, ninguna otra fila anda por IPv6.

Mirá cómo está hecha:

- **Cada fila dice quién empieza.** La 1 deja que `banco` abra una conexión con `sierra`. La respuesta vuelve por esa misma conexión y no es otra fila. La 10 es otra pregunta: si `sierra` puede **empezar** una con `banco`. Que la 1 ande no dice nada de la 10.
- **Cada fila se puede probar.** Tiene un origen, un destino, un protocolo y un puerto. «Que los invitados no molesten» es una intención: no hay un pedido que la ponga a prueba.
- **Cada familia de direcciones es una prueba aparte.** La fila 1 son dos, una por IPv4 y otra por IPv6. La 2 son cuatro.
- **Cada porqué es una necesidad de la carpintería.** «Porque DNS usa el puerto 53» explica el número, no el permiso.

## Las filas que dicen que no

Si todo lo demás está prohibido, ¿para qué escribir la 8, la 9 y la 10? Porque una prohibición general no se prueba sola. Esas filas eligen los pedidos que más daño harían y los convierten en una prueba con resultado esperado. Las que conviene escribir:

- lo que alguien ya intentó o pidió;
- lo que tiene datos personales o mueve una máquina;
- lo que está al lado de algo permitido: el mismo servidor desde otra red, el mismo camino en el otro sentido;
- el propio router, que también es un destino.

## Lo que la tabla no puede decir

`banco` y otra computadora del taller están en la **misma** red. Sus paquetes van directo, sin pasar por el router, así que ninguna fila de esta tabla puede permitirlos ni frenarlos. Si dos equipos tienen que quedar separados, van en redes distintas, o cada uno lleva su propio filtro.

Y hay una decisión escondida en la palabra «desde». El origen de una fila es **la interfaz por la que entra el pedido**, no la dirección que dice el paquete. La interfaz la pone tu router. La dirección de origen la escribe quien manda.

> **Fuente:** que se permita solo lo necesario, y a los equipos que lo necesitan, del §4.1 de [SP 800-41](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), del NIST, que es de dominio público; que las consultas de DNS pueden ir por UDP o por TCP, de su §4.1.3. Qué hacen los mensajes de vecinos y su relación con ARP, del §3 de [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861.html); que el router no los tiene que descartar, del §4.4.1 de [RFC 4890](https://www.rfc-editor.org/rfc/rfc4890.html). Los dos solo se enlazan. El caso y la tabla son propios.
