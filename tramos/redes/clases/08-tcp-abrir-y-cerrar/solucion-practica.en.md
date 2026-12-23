---
original: bb7051f46522
---
# Solution: opening, closing and being left waiting

The outputs from `ss`, the consoles and the programs are real: the repo’s CI took them on 23 December 2026, on Ubuntu 24.04 with Linux 7.0.0-1018-aws and Python 3.12.3, and `probar.sh` compares them on every run. Where it says PUERTO (port), PID or SEGUNDOS (seconds) there’s a number that changes on every run. The spaces and the order of `ss`’s lines may also vary. `tcp.py` calculated the tables in parts 2 and 6: they aren’t captures. The lab with namespaces wasn’t run.

## 1. The close in the source

1. They agree on **which number each one starts from**. Each side acknowledges one more because that field says which number it expects next, and so it counts all the earlier ones as received.
2. **Yes.** The studio is already in `ESTAB` and can send data. Each data segment also carries the `ack`, so the first one to arrive does the job of the one that got lost.
3. The one that closes first: `FIN_WAIT_1`, `FIN_WAIT_2`, `TIME_WAIT`, `CLOSED`. The other: `CLOSE_WAIT`, `LAST_ACK`, `CLOSED`. `ss` writes them with hyphens.
4. That a repeated, delayed FIN from this connection closes a new one, opened between the same ports. The book’s wait is 2 × 120 = 240 seconds.

## 2. The numbers, by hand

In the program’s table, `datos` is “data”, and the second part shows the state of each end once the segment has arrived.

```text
n  de        a         tipo     seq    ack    datos
 1  estudio   fonoteca  SYN      7300   -      0
 2  fonoteca  estudio   SYN+ACK  42000  7301   0
 3  estudio   fonoteca  ACK      7301   42001  0
 4  estudio   fonoteca  datos    7301   42001  25
 5  fonoteca  estudio   ACK      42001  7326   0
 6  fonoteca  estudio   datos    42001  7326   300
 7  estudio   fonoteca  ACK      7326   42301  0
 8  fonoteca  estudio   FIN+ACK  42301  7326   0
 9  estudio   fonoteca  ACK      7326   42302  0
10  estudio   fonoteca  datos    7326   42302  12
11  fonoteca  estudio   ACK      42302  7338   0
12  estudio   fonoteca  FIN+ACK  7338   42302  0
13  fonoteca  estudio   ACK      42302  7339   0

Estado de cada extremo cuando el segmento ya llegó:
 n  estudio     fonoteca
 1  SYN-SENT    SYN-RECV
 2  ESTAB       SYN-RECV
 3  ESTAB       ESTAB
 4  ESTAB       ESTAB
 5  ESTAB       ESTAB
 6  ESTAB       ESTAB
 7  ESTAB       ESTAB
 8  CLOSE-WAIT  FIN-WAIT-1
 9  CLOSE-WAIT  FIN-WAIT-2
10  CLOSE-WAIT  FIN-WAIT-2
11  CLOSE-WAIT  FIN-WAIT-2
12  LAST-ACK    TIME-WAIT
13  (nada)      TIME-WAIT

Calculado por un programa: no es una captura.
```

**The sum.** The studio took up 1 + 25 + 12 + 1 = 39 numbers: 7300 + 39 = 7339, the last `ack` it received. The library, 1 + 300 + 1 = 302: 42000 + 302 = 42302, the one that acknowledges its FIN and that repeats from there on.

Look at segment 10: the library has already closed and the studio goes on sending. That’s valid: each direction is closed separately. As the library closed first, the `TIME-WAIT` is its own.

With `tcpdump`: `[S]`, `[S.]`, `[.]` and, for 8, `[F.]`. The FIN has a dot because it also carries an `ack`.

**If you got one too few,** it’s almost always the SYN or the FIN left uncounted. If you got one too many, you added one for an ACK, which takes up none.

## 3. Opening, one line at a time

The library is listening and nobody has connected:

```text
State  Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN 0      128        127.0.0.1:20008      0.0.0.0:*    users:(("python3",pid=PID,fd=3))
```

The studio connects and sends its request. **`connect` and `sendall` finish fine**, even though the library didn’t call `accept`. The only thing that appears in the console is the address and port it was given:

```text
('127.0.0.1', PUERTO)
```

```text
State  Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN 1      128        127.0.0.1:20008      0.0.0.0:*     users:(("python3",pid=PID,fd=3))
ESTAB  9      0          127.0.0.1:20008    127.0.0.1:PUERTO
ESTAB  0      0          127.0.0.1:PUERTO    127.0.0.1:20008 users:(("python3",pid=PID,fd=3))
```

- The line with local port 20008 and state `ESTAB` is the library’s end. The other `ESTAB`, the studio’s.
- **The 1 in `Recv-Q` on `LISTEN`** is the number of open connections waiting for an `accept`. **The 9** is the bytes of `disco 312`, which arrived and nobody read. The same column counts two different things depending on the state.
- The library’s end is missing its program: until the `accept`, that connection belongs only to the kernel.

The library attends. The first line is `origen`: the same address and port that `s.getsockname()` gave. The second, what `recv` brought:

```text
('127.0.0.1', PUERTO)
b'disco 312'
```

The studio reads the answer:

```text
b'disponible'
```

```text
State  Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN 0      128        127.0.0.1:20008      0.0.0.0:*     users:(("python3",pid=PID,fd=3))
ESTAB  0      0          127.0.0.1:20008    127.0.0.1:PUERTO users:(("python3",pid=PID,fd=4))
ESTAB  0      0          127.0.0.1:PUERTO    127.0.0.1:20008 users:(("python3",pid=PID,fd=3))
```

Both queues are at zero and now both ends have an owner.

**Refused**, with no delay:

```text
ConnectionRefusedError: [Errno 111] Connection refused
```

`mirar 20009` shows the same before and after:

```text
State Recv-Q Send-Q Local Address:Port Peer Address:Port Process
```

Only the headings. A refused attempt leaves no connection.

The sentence: `connect` finishing without an error proves that the kernel on the other side completed the opening on that port, and doesn’t prove that the program has attended to it or that it’s going to answer.

## 4. Closing, first one and then the other

The studio closed:

```text
State      Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN     0      128        127.0.0.1:20008      0.0.0.0:*     users:(("python3",pid=PID,fd=3))
CLOSE-WAIT 1      0          127.0.0.1:20008    127.0.0.1:PUERTO users:(("python3",pid=PID,fd=4))
FIN-WAIT-2 0      0          127.0.0.1:PUERTO    127.0.0.1:20008
```

The studio is waiting for the library’s FIN. The library is waiting for its program. The studio’s line no longer has a program: it closed it, and the kernel is the one dealing with it.

**The 1 in `Recv-Q`** isn’t a byte of data: it’s the FIN’s number. It arrived and it’s been acknowledged, but the program doesn’t know yet. The `recv` that returns zero bytes takes it off.

`recv` returned zero bytes: the studio isn’t going to send any more.

```text
b''
```

```text
State     Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN    0      128        127.0.0.1:20008      0.0.0.0:*     users:(("python3",pid=PID,fd=3))
TIME-WAIT 0      0          127.0.0.1:PUERTO    127.0.0.1:20008
```

One `TIME-WAIT` is left, and it’s **the studio’s**: the local port is the one the system gave it. The library’s has disappeared. The clock starts at about 60 seconds:

```text
State     Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN    0      128        127.0.0.1:20008      0.0.0.0:*
TIME-WAIT 0      0          127.0.0.1:PUERTO    127.0.0.1:20008 timer:(timewait,SEGUNDOSsec,0)
```

**The first restart works.** `fonoteca 4` shows no error: the `TIME-WAIT` has the studio’s port, not 20008.

With the second connection, the library reads the request, answers and closes. At the studio, the first `recv` brings the answer and the second, the close:

```text
b'disco 7'
```

```text
b'prestado'
b''
```

```text
State     Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN    0      128        127.0.0.1:20008      0.0.0.0:*     users:(("python3",pid=PID,fd=3))
TIME-WAIT 0      0          127.0.0.1:PUERTO    127.0.0.1:20008
TIME-WAIT 0      0          127.0.0.1:20008    127.0.0.1:PUERTO
```

There are two `TIME-WAIT`: the first connection’s, still waiting, and the new one, which has **20008** as its local port. That’s why the same `fonoteca 4` fails at `bind`:

```text
OSError: [Errno 98] Address already in use
```

What changed isn’t the program or how long you waited: it’s **who closed first**.

**Adding `SO_REUSEADDR` at that point isn’t enough.** `fonoteca 6` gives the same error, because the `TIME-WAIT` was left by a socket that hadn’t asked for it:

```text
OSError: [Errno 98] Address already in use
```

When that `TIME-WAIT` goes away, `fonoteca 6` works. With a server that already has the option the test is repeated, and the library ends up in `TIME-WAIT` again:

```text
State     Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN    0      128        127.0.0.1:20008      0.0.0.0:*     users:(("python3",pid=PID,fd=3))
TIME-WAIT 0      0          127.0.0.1:20008    127.0.0.1:PUERTO
```

Now `fonoteca 6` shows no error, with the `TIME-WAIT` still there. The same side closed first, on the same port: the only difference is that **the earlier socket had asked for the option too**. That’s why a server should always ask for it, and not only once it fails.

**The seconds.** In this test, `fonoteca 6` started working 63 seconds after the close, trying every second or so. Linux uses 60, a fixed value in its code. The RFC asks for twice the time a segment can survive in the network, and takes that lifetime as two minutes: that makes four. The book gives the same sum. Linux waits less: it frees the ports sooner and leaves less margin for a very late segment. To know how long your machine waits, what counts is what you saw.

## 5. A `CLOSE-WAIT` that won’t go away

```text
State      Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN     0      128        127.0.0.1:20010      0.0.0.0:*     users:(("python3",pid=PID,fd=3))
CLOSE-WAIT 1      0          127.0.0.1:20010    127.0.0.1:PUERTO users:(("python3",pid=PID,fd=5))
CLOSE-WAIT 1      0          127.0.0.1:20010    127.0.0.1:PUERTO users:(("python3",pid=PID,fd=6))
FIN-WAIT-2 0      0          127.0.0.1:PUERTO    127.0.0.1:20010
FIN-WAIT-2 0      0          127.0.0.1:PUERTO    127.0.0.1:20010
FIN-WAIT-2 0      0          127.0.0.1:PUERTO    127.0.0.1:20010
CLOSE-WAIT 1      0          127.0.0.1:20010    127.0.0.1:PUERTO users:(("python3",pid=PID,fd=4))
```

Three pairs. The clients closed: their ends are in `FIN-WAIT-2`. The server’s, in `CLOSE-WAIT`, with the PID of `servidor_1.py`; the 1 in `Recv-Q` is the FIN again. It’s the one that has to close.

After a minute:

```text
State      Recv-Q Send-Q Local Address:Port  Peer Address:Port Process
LISTEN     0      128        127.0.0.1:20010      0.0.0.0:*     users:(("python3",pid=PID,fd=3))
CLOSE-WAIT 1      0          127.0.0.1:20010    127.0.0.1:PUERTO users:(("python3",pid=PID,fd=5))
CLOSE-WAIT 1      0          127.0.0.1:20010    127.0.0.1:PUERTO users:(("python3",pid=PID,fd=6))
CLOSE-WAIT 1      0          127.0.0.1:20010    127.0.0.1:PUERTO users:(("python3",pid=PID,fd=4))
```

The `FIN-WAIT-2` went away: Linux doesn’t wait forever for a FIN on a connection that no longer belongs to any program. The `CLOSE-WAIT` are still there. After a year there would be one for each client, unless the process first reaches its maximum of descriptors, and then it stops attending. The cause is in the `conexiones` list: the program keeps each one and never closes it.

The server wrote this, and nothing gives the fault away:

```text
escucho en el puerto 20010
pedido: disco 312
pedido: disco 312
pedido: disco 312
cierro
```

When the program closes, the kernel closes its sockets and the `CLOSE-WAIT` disappear. **Restarting every night** clears the connections that piled up. It doesn’t fix the fault: in the morning they start piling up again, and a day with more clients may reach the maximum before night.

The fix:

```python
# servidor_2.py
import socket
import sys

puerto = int(sys.argv[1])

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as escucha:
    escucha.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    escucha.bind(("127.0.0.1", puerto))
    escucha.listen()
    escucha.settimeout(600)
    print("escucho en el puerto", puerto, flush=True)
    try:
        while True:
            conexion, origen = escucha.accept()
            with conexion:
                conexion.settimeout(5)
                try:
                    pedido = conexion.recv(100)
                    if pedido:
                        conexion.sendall(b"disponible")
                    print("pedido:", pedido.decode(errors="replace"), flush=True)
                except OSError as error:
                    print("un cliente falló:", error, flush=True)
    except TimeoutError:
        print("diez minutos sin clientes: cierro")
    except KeyboardInterrupt:
        print("cierro")
```

`with conexion:` closes it on leaving the block, whether or not it ended well. `conexion.close()` in a `finally` is also valid, and so is waiting for an empty `recv` and closing afterwards.

With the same three clients, `mirar 20010` shows the `LISTEN` and no `CLOSE-WAIT`. There are also connections in `TIME-WAIT`. With this fix there’s a race: the server closes as soon as it answers and the client, as soon as it reads. If one gets there first, there’s one `TIME-WAIT` on its side. If the two FINs cross, there are two, one at each end. With three clients you may see between three and six, and all of those results are correct: in one CI run there were three and in another, five. The checker says (`bien` is “fine”):

```text
bien  pedido 1: contesta «disponible»
bien  pedido 1: cierra su lado después de que el cliente cerró
bien  pedido 2: contesta «disponible»
bien  pedido 2: cierra su lado después de que el cliente cerró
bien  pedido 3: contesta «disponible»
bien  pedido 3: cierra su lado después de que el cliente cerró
bien  un cliente que se conecta y no pide nada: también cierra, cuando se cansa de esperar
bien  un cliente que se va sin pedir nada: también cierra
bien  después de esos tres, sigue atendiendo
Todo bien. Esto no comprueba tu explicación.
```

**Three fixes that aren’t enough:**

- **Closing only after `sendall`.** It works with your three clients. With one that connects and asks for nothing, `recv` fails after five seconds, the program jumps to the `except` and that connection isn’t closed.
- **Closing inside the `if pedido`.** If the client connects and leaves, `recv` returns zero bytes, there’s no request and nobody closes.
- **Deleting the list and nothing else.** Python closes the socket when nobody names it any more, and `conexion` goes on naming it until the next `accept`. There’s always one left unclosed.

## 6. The one left without an answer

In `sin-vuelta.txt` the library’s line `ruta 0.0.0.0/0 via 192.168.40.1` is missing.

| Network | 20008, open | 20009, closed |
| --- | --- | --- |
| `completa.txt` | Accepted. `ESTAB` at both | Refused, at once. Nothing is left |
| `sin-vuelta.txt` | Silence. `SYN-SENT`; at the library, only `LISTEN` | Silence: the RST doesn’t go out either. `SYN-SENT` |
| `dos-routers.txt` | Silence. `SYN-SENT`; at the library, `SYN-RECV`, which may go away | Silence: the RST breaks off at r2. `SYN-SENT` |
| `sin-ida.txt` | Silence, or a route error if r1 gives notice. At the library, only `LISTEN` | The same |

The two that are most often confused, just as the program calculated them. `llega` is “arrives” and `se corta`, “breaks off”:

```text
SYN      estudio -> r1 -> fonoteca: llega
SYN+ACK  fonoteca: se corta, fonoteca no tiene una ruta que sirva hacia 192.168.30.20

El programa de estudio ve: silencio hasta el timeout
ss en estudio: SYN-SENT mientras espera
ss en fonoteca: LISTEN y nada más: sin ruta para contestar, Linux no guarda el intento
```

```text
SYN      estudio -> r1 -> r2 -> fonoteca: llega
SYN+ACK  fonoteca -> r2: se corta, r2 no tiene una ruta que sirva hacia 192.168.30.20

El programa de estudio ve: silencio hasta el timeout
ss en estudio: SYN-SENT mientras espera
ss en fonoteca: LISTEN y SYN-RECV; este último puede irse si le llega un aviso de que no hay ruta
```

**Six of the eight** can look the same from the studio. A capture on the library’s interface tells the networks apart:

- no SYN comes in: `sin-ida`;
- the SYN comes in and nothing goes out: `sin-vuelta`;
- the SYN comes in and a SYN+ACK or an RST goes out: `dos-routers`. And which of the two goes out says whether the port is open.

In `sin-ida` and `sin-vuelta`, the capture doesn’t show whether there’s anyone on the port. `ss` at the library says that, with the `LISTEN`.

**The repairs:**

- `sin-vuelta`: at the library, `ruta 0.0.0.0/0 via 192.168.40.1`. One only towards `192.168.30.0/24` is also valid.
- `dos-routers`: at r2, `ruta 192.168.30.0/24 via 10.40.0.1`.
- `sin-ida`: at r1, `ruta 192.168.40.0/24 via 10.40.0.2`.

Trying 20009 too is useful because a refusal **already proves the way there and the way back**. If after the repair you get “refused” on the closed one and silence on the open one, the problem that’s left isn’t a route.

**With `rp_filter`,** the SYN would be discarded on the way in, before reaching TCP. At the studio it looks the same: silence. The repair is the same too, because adding the route meets both conditions.

**In the virtual machine** there’s no output to compare with. If the capture shows the SYN coming in and nothing going out, it matches the calculation. With the route added, a complete opening is expected on 20008 and, on 20009, an `[S]` followed by an `[R.]`.

## 7. No help: the club that takes no bookings

**1. It doesn’t hold up.** `TIME-WAIT` is the normal wait of whoever closed first. With about 30 connections a minute and a 60-second wait, there have to be about 30. And it doesn’t grow: 29 at all three times. `cartelera` closes properly.

**2. It’s the other way round.** `CLOSE-WAIT` on `reservas` means that `cartelera`’s FIN arrived and that `reservas`’s program didn’t close.

**3. It doesn’t hold up.** At the same time, `cartelera` connects without trouble: `reservas` isn’t full. And 8444, where there’s no program, also times out from `porteria`. An overloaded program doesn’t explain that.

**4. It solves neither.** It clears the `CLOSE-WAIT` that piled up, which come back, and it changes nothing for `porteria`.

**How many are left unclosed.** From 09:00 to 10:00, 60 were added, and another 60 in the next hour: **one a minute, out of 30**. The other numbers agree: 29 in `TIME-WAIT` are the ones that closed properly in the last minute, and the one in `FIN-WAIT-2` is the one from the last minute that `reservas` didn’t close. So the program almost always closes: the fault is on a path that’s seldom used, such as an error or an odd request. That’s what to look for in its code.

**`porteria`.** The `SYN-RECV` proves that its SYN arrived and that `reservas` had a route to answer: the way there works and the SYN+ACK went out. What’s in doubt is **the way back, after `reservas`**. The refusal from 8444, which `cartelera` sees and `porteria` doesn’t, says the same: the RST doesn’t come back either. Now I’d look at the routers’ tables towards `porteria`’s network and at a capture on its interface, to see whether the SYN+ACK arrives.

**What would change my mind:**

- About the `CLOSE-WAIT`: if they appeared with another address at the other end. Then the fault wouldn’t be in `cartelera`’s requests. Or if `ss -p` showed that they belong to another program.
- About `porteria`: if a capture on its interface showed the SYN+ACK arriving. Then the way back works up to that point and the problem is in `porteria`, for example a filter of its own that discards what comes in. A lost third segment doesn’t explain it: with the SYN+ACK accepted, `connect` would already have finished without an error.

**What can’t be known:** which request makes `reservas` not close, on which host the way back breaks off, or whether it’s because of a missing route or a filter on the path to the other building. The case only rules out filters on `cartelera`’s network.
