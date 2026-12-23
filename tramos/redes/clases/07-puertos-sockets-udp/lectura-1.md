# A quién le toca cada mensaje

## Una dirección no alcanza

Caso ficticio. En una rotisería, el programa del mostrador le manda los pedidos al programa de la cocina. La dirección IP lleva el paquete hasta la computadora de la cocina. Pero ahí corren muchos programas a la vez: ¿a cuál se lo entrega el kernel (el núcleo del sistema operativo)?

Para eso el mensaje lleva un segundo dato, el **puerto**: un número de 16 bits, entre 0 y 65535. UDP (*User Datagram Protocol*) agrega eso y poco más. Su cabecera tiene cuatro campos de dos bytes. Se llama **datagrama** (*datagram*) al conjunto de cabecera y datos:

| Campo | Qué dice | En un envío de `a1 2 pizzas` |
| --- | --- | --- |
| Source Port | De qué puerto sale | 50000, por ejemplo |
| Destination Port | A qué puerto va | 20007 |
| Length | Cuántos bytes ocupan la cabecera y los datos | 8 + 11 = 19 |
| Checksum | Una cuenta para detectar datos dañados | el que resulte |

Las direcciones IP no están ahí: van en la cabecera de IP, la que envuelve a esta.

## Qué identifica un puerto

Un programa que quiere usar la red le pide al kernel un **socket**: un objeto que el kernel guarda y por el que el programa manda y recibe. Con `bind`, el programa le asocia una dirección y un puerto. Desde ahí, el kernel pone en la cola de ese socket los datagramas que lleguen a esa dirección y ese puerto.

El puerto identifica, entonces, **un lugar de entrega en un equipo**, no un programa. Tres consecuencias:

- **El número solo no alcanza.** El 20007 de la cocina y el 20007 del mostrador son dos lugares distintos. Hace falta el par: dirección y puerto.
- **Cada protocolo tiene los suyos.** El 20007 de UDP y el 20007 de TCP se pueden usar a la vez, en dos programas que no se conocen.
- **El programa puede cambiar.** Si la cocina se cierra, otro programa puede pedir el 20007. Que un servicio suela estar en cierto puerto, como DNS en el 53, es una costumbre publicada: no prueba qué programa contesta en ese equipo.

## Un caso resuelto: cocina y mostrador

Este es el programa de la cocina, que acá hace de **servidor**: espera pedidos y contesta.

```python
# servidor_1.py
import socket
import sys

puerto = int(sys.argv[1])
anotados = 0

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind(("127.0.0.1", puerto))
    s.settimeout(600)
    print("escucho en el puerto", puerto, flush=True)
    try:
        while True:
            datos, origen = s.recvfrom(1024)
            anotados += 1
            print(f"del puerto {origen[1]}: {datos.decode(errors='replace')} | anotados: {anotados}", flush=True)
            s.sendto(f"anotado, van {anotados}".encode(), origen)
    except TimeoutError:
        print("diez minutos sin mensajes: cierro")
    except KeyboardInterrupt:
        print("cierro")
```

Y este, el del mostrador, que hace de **cliente**: pregunta y espera.

```python
# cliente_1.py
import socket
import sys

puerto = int(sys.argv[1])
pedido = sys.argv[2]

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.settimeout(2)
    s.sendto(pedido.encode(), ("127.0.0.1", puerto))
    print("envié desde el puerto", s.getsockname()[1])
    try:
        datos, origen = s.recvfrom(1024)
        print(f"contestó el puerto {origen[1]}: {datos.decode()}")
    except TimeoutError:
        print("timeout: no llegó ninguna respuesta")
    except ConnectionError as error:
        print("rechazado:", error)
```

Paso a paso:

1. `SOCK_DGRAM` pide un socket UDP. `AF_INET`, direcciones IPv4.
2. El servidor hace `bind` a un puerto **fijo**, porque el cliente tiene que saberlo de antemano. Con `127.0.0.1` solo recibe lo que sale de la misma máquina.
3. El cliente no hace `bind`. Al primer `sendto`, el kernel le da un puerto libre.
4. `recvfrom` devuelve dos cosas: los datos y **de dónde vinieron**. Con eso contesta el servidor: no tiene una lista de clientes, lee el origen de cada mensaje.
5. `settimeout` pone un límite a la espera. Sin él, `recvfrom` se puede quedar esperando para siempre. Si el plazo se cumple y no llegó nada, hay un **timeout**: Python lanza `TimeoutError` y el programa lo escribe.

Nadie abrió una conexión. El servidor se entera de que el cliente existe cuando llega el primer datagrama.

Una advertencia: el puerto y la dirección de origen los escribe quien manda. Sirven para saber adónde contestar, no para probar quién es. En esta clase todo pasa dentro de tu máquina. En una red, un servidor UDP que toma decisiones necesita otra comprobación.

> **Fuente:** qué identifica un puerto, cómo sabe cada parte el del otro y la cola de mensajes, de [§5.1 de Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/udp.html), de Larry Peterson y Bruce Davie. Los campos de la cabecera, de [RFC 768](https://www.rfc-editor.org/rfc/rfc768.html). `bind`, `sendto`, `recvfrom` y `settimeout`, de la [documentación de socket](https://docs.python.org/es/3/library/socket.html) de Python. Solo se enlazan. El caso, los programas y la cuenta son propios.
