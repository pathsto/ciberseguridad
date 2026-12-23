# El switch aprende mirando el origen

## Un estudio con cuatro equipos

Caso ficticio. Un estudio de fotografía tiene cuatro equipos enchufados a un **switch**, el aparato que une los cables de una red local. Cada cable va a un **puerto**, un lugar numerado del switch. No es el puerto de un programa, como el 8080: tienen el mismo nombre y son cosas distintas.

| Equipo | Puerto del switch | Dirección Ethernet |
| --- | --- | --- |
| `edicion`, la computadora de edición | 1 | `00:00:5e:00:53:20` |
| `impresora` | 2 | `00:00:5e:00:53:30` |
| `notebook` | 3 | `00:00:5e:00:53:40` |
| `router`, la salida a otras redes | 4 | `00:00:5e:00:53:01` |

La **dirección Ethernet**, o dirección MAC, identifica una placa de red. Lo que viaja por el cable es una **trama** (*frame*): empieza con dos direcciones Ethernet, la de destino y la de origen, y adentro lleva otra cosa, por ejemplo un paquete IP. Para no repetir números, de acá en adelante usamos el nombre de cada equipo en lugar de su dirección.

Para decidir por dónde sale una trama, este switch mira esas dos direcciones y nada más. No le importan las IP ni lo que hay adentro. No cambia ninguna dirección: la trama sale igual que como entró.

## Dos usos para dos direcciones

El switch tiene una **tabla de direcciones** que dice en qué puerto está cada una. Nadie se la carga. La arma solo, con las tramas que recibe, y con cada una hace dos cosas, en este orden:

1. **Aprende del origen.** Si la trama entró por el puerto 1 y la mandó `edicion`, entonces a `edicion` se llega por el 1. Lo anota, y si ya lo tenía, lo renueva.
2. **Decide con el destino.** Lo busca en la tabla:

| El destino… | La trama sale… |
| --- | --- |
| está en la tabla | solo por ese puerto |
| no está en la tabla | por todos los puertos menos aquel por el que entró |
| es la dirección de **broadcast**, `ff:ff:ff:ff:ff:ff`, que quiere decir «para todos» | por todos los puertos menos aquel por el que entró |

Las dos últimas filas dan el mismo recorrido por motivos distintos. En el broadcast, quien manda **quiere** que llegue a todos. En la otra, el switch **no sabe** y manda por todos lados para no perder la trama. Eso se llama *flooding*.

Falta una regla chica. Si el destino está en el mismo puerto por el que entró la trama, el switch no la manda a ningún lado. Pasa cuando en ese puerto hay otro switch con varios equipos.

## Un caso resuelto

El switch recién se enciende: su tabla está vacía. Pasan cuatro tramas.

| Trama | Aprende | Busca | Sale por | Por qué |
| --- | --- | --- | --- | --- |
| `edicion` → `impresora` | `edicion` en el 1 | `impresora`: no está | 2, 3 y 4 | No sabe dónde está |
| `impresora` → `edicion` | `impresora` en el 2 | `edicion`: en el 1 | 1 | Lo aprendió de la primera |
| `edicion` → `impresora` | `edicion`, lo renueva | `impresora`: en el 2 | 2 | Lo aprendió de la segunda |
| `notebook` → broadcast | `notebook` en el 3 | Es para todos | 1, 2 y 4 | No busca a nadie |

Mirá la primera fila: el switch aprendió dónde está **quien habla**, no dónde está la impresora. Eso recién lo supo cuando la impresora mandó algo. Un equipo que solo recibe y nunca manda nada no entra en la tabla.

Mirá también la última. Un broadcast enseña lo mismo que cualquier otra trama, porque también tiene un origen.

## Que salga no es que la usen

La primera trama llegó también a `notebook` y a `router`. No era para ellos. La placa de red compara el destino con su propia dirección y descarta lo que no es suyo ni es broadcast.

Esa es la situación normal, pero no es una protección. Un programa de captura como `tcpdump` puede pedirle a la placa que entregue todo lo que llegue por el cable. Quien captura en `notebook` ve entonces lo que el switch manda por el puerto 3: lo suyo, los broadcast y las tramas con destino desconocido.

> **Fuente:** cómo aprende un switch, qué hace con lo que no conoce y con un broadcast, de §§3.2.1 y 3.2.4 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/ethernet.html), de Larry Peterson y Bruce Davie. El libro dice *bridge* para el mismo aparato. Que un equipo descarta las tramas que no son para él, de su [§2.6.2](https://book.systemsapproach.org/direct/ethernet.html), «Addresses». Que `tcpdump` pone la placa en ese modo salvo que se le pida lo contrario, de la opción `-p` de [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html). Todo eso solo se enlaza. El caso y las tablas son propios.
