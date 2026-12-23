---
original: b5c00701dc8a
---
# Who each message is for

## An address isn’t enough

Fictional case. In a takeaway, the program at the counter sends orders to the program in the kitchen. The IP address carries the packet to the kitchen computer. But many programs run there at once: which one does the kernel (the core of the operating system) deliver it to?

For that, the message carries a second piece of data, the **port**: a 16-bit number, between 0 and 65535. UDP (*User Datagram Protocol*) adds that and little else. Its header has four fields of two bytes. Header and data together are called a **datagram**:

| Field | What it says | In a send of `a1 2 pizzas` |
| --- | --- | --- |
| Source Port | Which port it leaves from | 50000, for example |
| Destination Port | Which port it goes to | 20007 |
| Length | How many bytes the header and the data take | 8 + 11 = 19 |
| Checksum | A sum to detect damaged data | whatever it comes to |

The IP addresses aren’t there: they go in the IP header, the one that wraps this one.

## What a port identifies

A program that wants to use the network asks the kernel for a **socket**: an object the kernel keeps and through which the program sends and receives. With `bind`, the program ties an address and a port to it. From then on, the kernel puts the datagrams that arrive at that address and port in that socket’s queue.

So a port identifies **a place of delivery on a host**, not a program. Three consequences:

- **The number alone isn’t enough.** The kitchen’s 20007 and the counter’s 20007 are two different places. It takes the pair: address and port.
- **Each protocol has its own.** UDP 20007 and TCP 20007 can be in use at the same time, in two programs that know nothing of each other.
- **The program can change.** If the kitchen closes, another program can ask for 20007. That a service is usually on a certain port, like DNS on 53, is a published custom: it doesn’t prove which program answers on that host.

## A worked case: kitchen and counter

This is the kitchen’s program, which acts here as the **server**: it waits for orders and answers. The programs write in Spanish: `escucho en el puerto` is “listening on port”, `anotados` is “orders noted” and `cierro` is “closing”.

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

And this is the counter’s, which acts as the **client**: it asks and waits. `envié desde el puerto` is “sent from port”; `contestó el puerto`, “port … answered”; `timeout: no llegó ninguna respuesta`, “timeout: no answer arrived”, and `rechazado`, “refused”.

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

Step by step:

1. `SOCK_DGRAM` asks for a UDP socket. `AF_INET`, for IPv4 addresses.
2. The server binds to a **fixed** port, because the client has to know it beforehand. With `127.0.0.1` it only receives what comes from the same machine.
3. The client doesn’t call `bind`. On the first `sendto`, the kernel gives it a free port.
4. `recvfrom` returns two things: the data and **where they came from**. That’s what the server answers with: it has no list of clients, it reads the source of each message.
5. `settimeout` puts a limit on the wait. Without it, `recvfrom` can go on waiting forever. If the time runs out and nothing has arrived, there’s a **timeout**: Python raises `TimeoutError` and the program writes it.

Nobody opened a connection. The server finds out that the client exists when the first datagram arrives.

A warning: the source port and address are written by whoever sends. They tell you where to answer, they don’t prove who it is. In this class everything happens inside your machine. On a network, a UDP server that makes decisions needs some other check.

> **Source:** what a port identifies, how each side learns the other’s and the message queue, from [§5.1 of Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/udp.html), by Larry Peterson and Bruce Davie. The header fields, from [RFC 768](https://www.rfc-editor.org/rfc/rfc768.html). `bind`, `sendto`, `recvfrom` and `settimeout`, from Python’s [socket documentation](https://docs.python.org/3/library/socket.html). They are only linked. The case, the programs and the sum are our own.
