---
original: 2a5d1e12e562
---
# Silence or refusal

## Sending isn’t delivering

The client finishes `sendto` without an error. What does that prove? That the system accepted the datagram for sending. It doesn’t say it arrived, or that there’s anyone on the other side: UDP gives no notice that something arrived. Anything the client can know comes to it later, and it may be that nothing comes.

## Who says “there’s nobody here”

Suppose the datagram reaches the host, but no UDP socket has that port. The program can’t answer, because there’s no program. What can answer is that host’s **kernel**, with a message from another protocol.

That protocol is ICMP: hosts use it to give notice that a packet couldn’t be delivered. The notice is called *Port Unreachable*, and it carries the start of the datagram that caused it. With that, the client’s kernel finds which socket it had come from.

The standard says the host **should** send it, not that it always does. Also, a filtering device can discard those notices along the way. It can also send one itself, to stop a message, even if the program is open. That’s why the advice is not to depend on them. If the notice doesn’t arrive, the client sees the same as with any other failure: silence.

## The kernel got the notice: does the program find out?

It depends on the system and on the socket.

A UDP socket can be **connected**. The word is confusing: `connect` on a UDP socket sends nothing and agrees nothing with the other side. It only writes down, in your own kernel, which address and port that socket is going to talk to. From then on:

- `send` and `recv` don’t need the address;
- the socket receives only what comes from that destination;
- on Linux, a *Port Unreachable* from that destination becomes an error for the program. Python shows it as `ConnectionRefusedError`: “connection refused”, even though there was no connection.

And if the socket isn’t connected, like the one in `cliente_1.py`? On Linux, the kernel gets the notice and doesn’t pass it to the program. Other systems may do something else. The Windows documentation says that `recvfrom` can fail with an error, `WSAECONNRESET`, if an earlier send produced a *Port Unreachable*, and it doesn’t limit that to connected sockets.

The error doesn’t arrive at the moment of sending, either. It shows up in a **later** operation on the same socket: in the `recv` that follows or in the next `send`. It’s about something you had already sent, and it doesn’t say which of your sends it was.

Watch out for the Linux manual page udp(7): it says errors are passed on even when the socket isn’t connected. The kernel’s code does what we described above, unless the program asks for those notices with an option, `IP_RECVERR`. Which one do you believe? In the practice you’ll check it.

## To complete: the connected client

`cliente_2.py` is `cliente_1.py` with a connected socket. Three parts are missing:

```python
# cliente_2.py, to complete
import socket
import sys

puerto = int(sys.argv[1])
pedido = sys.argv[2]

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.settimeout(2)
    ____                          # write down the destination
    try:
        ____                      # send the order, without repeating the address
        print("envié desde el puerto", s.getsockname()[1])
        datos = ____              # receive, without asking for the source
        print("contestó:", datos.decode())
    except TimeoutError:
        print("tiempo agotado: no llegó ninguna respuesta")
    except ConnectionError as error:
        print("rechazado:", error)
```

The send is now inside the `try`. Why is that needed here, when in `cliente_1.py` it was outside? Write down the reason: you’ll use it when the client sends more than once.

## What each result proves

| The client sees | What it supports | What it doesn’t support |
| --- | --- | --- |
| An answer | That something answered from that address and port | Which program it was |
| A refusal | That a notice arrived: an earlier send wasn’t delivered | That the program is closed, that it’s still so now, or that none of the sends arrived |
| A timeout | That nothing arrived within that time | What the cause was |

The last row is the one most often misread. Behind the same silence there may be a lost request, a lost reply, a slow or stuck program, a filtered notice or, on Linux, an unconnected socket that didn’t hear about the refusal.

> **Source:** the notice, from “Destination Unreachable” in [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html); that the host should send it and that UDP has to pass errors to the application, from §§4.1.3.1 and 4.1.3.3 of [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html); that it gets filtered and shouldn’t be relied on, from §5.2 of [RFC 8085](https://www.rfc-editor.org/rfc/rfc8085.html); that a filter can send the same notice, from the `REJECT` target in [iptables-extensions(8)](https://manpages.debian.org/trixie/iptables/iptables-extensions.8.en.html). What `connect` does, from [connect(2)](https://man7.org/linux/man-pages/man2/connect.2.html). What the manual says, from [udp(7)](https://man7.org/linux/man-pages/man7/udp.7.html), and what the kernel does, from the function `__udp4_lib_err` in [net/ipv4/udp.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/udp.c), version 6.12. The Windows case, from [recvfrom](https://learn.microsoft.com/en-us/windows/win32/api/winsock/nf-winsock-recvfrom). They are only linked. The program and the table are our own.
