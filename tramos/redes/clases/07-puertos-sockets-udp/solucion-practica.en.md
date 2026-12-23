---
original: d7d3b6405944
---
# Solution: two programs, one port and messages that get lost

The outputs on this page are real. Except for the macOS one, they were obtained on December 23, 2026 on a GitHub test machine with Ubuntu 24.04, Linux 7.0 and Python 3.12, running these same programs. Where it says PUERTO (port) or PID goes a number the system chose: it changes on every run. On macOS only the closed kitchen was tested, and on Windows, nothing.

Your programs don’t have to be the same as these. What matters is what they note, what they answer and when.

## 1. What a port identifies

- **Why not the process number:** it would only work if a single operating system handed out the numbers on every host. The port is a go-between: the process that uses it can change.
- **Why 16 bits are enough:** the number holds within one host. What identifies is the pair, port and host.
- **How they learn each other’s:** the server reads the client’s port in the header of each message. The client has to know the server’s beforehand, and that’s why it’s fixed.
- **Full queue:** the message is discarded, and UDP doesn’t ask the sender to slow down.

`c3 50` is the source port, 50000. `4e 27`, the destination port, 20007. `00 13` is 19, the total length: minus 8 for the header, that leaves **11 bytes** of data, those of `a1 2 pizzas`. With 16 bits, Length goes up to 65535: 65527 bytes of data. In practice the limit is lower, because IP has its own too.

The reply leaves from 20007 and goes to 50000. `anotado, van 1` takes 14 bytes: Length is 22.

## 2. Two programs that talk

All three times, the counter wrote something like this, with another port and another number:

```text
envié desde el puerto PUERTO
contestó el puerto 20007: anotado, van 1
```

And the kitchen:

```text
escucho en el puerto 20007
del puerto PUERTO: a1 2 pizzas | anotados: 1
del puerto PUERTO: a1 2 pizzas | anotados: 2
del puerto PUERTO: a1 2 pizzas | anotados: 3
cierro
```

The three source ports were different: each run is another socket, and the kernel gives it a free one. They could coincide: nothing promises that they change. The last answer says 3, because the count lives in the kitchen.

`ss` showed this (with `-H`, which removes the headings):

```text
UNCONN 0      0      127.0.0.1:20007 0.0.0.0:* users:(("python3",pid=PID,fd=3))
```

The port is after the colon in `127.0.0.1:20007`. The program is at the end, in the column `-p` adds: its name, the process number (`pid`) and the number of the socket’s descriptor (`fd`). The name is `python3`, not “kitchen”.

`UNCONN` is “unconnected”: the kitchen receives from anyone. The counter’s port isn’t there: by the time you type the command, that socket has already closed.

The second kitchen doesn’t start:

```text
OSError: [Errno 98] Address already in use
```

The web server does, and the counter keeps getting answers from the kitchen: TCP and UDP each have their own 20007. The corrected sentence: “on this machine, now, UDP port 20007 of `127.0.0.1` is used by the kitchen”.

## 3. Nobody’s listening

```python
# cliente_2.py
import socket
import sys

puerto = int(sys.argv[1])
pedido = sys.argv[2]

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.settimeout(2)
    s.connect(("127.0.0.1", puerto))
    try:
        s.send(pedido.encode())
        print("envié desde el puerto", s.getsockname()[1])
        datos = s.recv(1024)
        print("contestó:", datos.decode())
    except TimeoutError:
        print("tiempo agotado: no llegó ninguna respuesta")
    except ConnectionError as error:
        print("rechazado:", error)
```

The send goes inside the `try` because the error is about an earlier send and shows up in the next operation, which may be a `send`. With a single send it’s almost always `recv` that shows it. With retries, a notice that arrived late can come up when sending again.

| Situation | `cliente_1.py`, unconnected | `cliente_2.py`, connected |
| --- | --- | --- |
| The kitchen is closed | timeout | refused |
| `pierde-pedido`, first message | timeout | timeout |
| `normal` | answer | answer |

The first row, just as it came out. `cliente_1.py`:

```text
envié desde el puerto PUERTO
tiempo agotado: no llegó ninguna respuesta
```

`cliente_2.py`:

```text
envié desde el puerto PUERTO
rechazado: [Errno 111] Connection refused
```

Only the first row changes. With `cliente_1.py` you can’t separate “there’s nobody” from “there’s someone who didn’t answer”. On the kitchen’s machine, `ss -lun` separates them: if the port isn’t listed, nobody’s listening.

The first box proves the kernel’s code right: the unconnected socket didn’t get the error. It holds for that Linux and for `127.0.0.1`. In one test on macOS (Darwin 25.4.0, Python 3.14.3), with the kitchen closed, the result was the same: a timeout when unconnected and refused when connected, with another number, `[Errno 61]`. **If on your system `cliente_1.py` said “rechazado” (refused), that’s also a valid result:** it means that system passes the notice on even if the socket isn’t connected. What would be wrong is writing down the result without saying which system it was on.

## 4. Lost request, lost reply

```python
# cliente_3.py
import socket
import sys
import time

puerto = int(sys.argv[1])
pedido = sys.argv[2]

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.settimeout(1)
    s.connect(("127.0.0.1", puerto))
    for intento in range(1, 4):
        try:
            s.send(pedido.encode())
            datos = s.recv(1024)
            print(f"intento {intento}: {datos.decode()}")
            sys.exit(0)
        except TimeoutError:
            print(f"intento {intento}: tiempo agotado")
        except ConnectionError:
            print(f"intento {intento}: rechazado")
            time.sleep(1)

print("sin respuesta: no sé si el pedido quedó anotado")
sys.exit(1)
```

```python
# servidor_2.py
import socket
import sys

puerto = int(sys.argv[1])
regla = sys.argv[2] if len(sys.argv) > 2 else "normal"
recibidos = 0
anotados = 0

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind(("127.0.0.1", puerto))
    s.settimeout(600)
    print("escucho en el puerto", puerto, "| regla:", regla, flush=True)
    try:
        while True:
            datos, origen = s.recvfrom(1024)
            recibidos += 1
            if regla == "pierde-pedido" and recibidos == 1:
                print("hago de cuenta que este pedido no llegó", flush=True)
                continue
            anotados += 1
            print(f"del puerto {origen[1]}: {datos.decode(errors='replace')} | anotados: {anotados}", flush=True)
            if regla == "pierde-respuesta" and recibidos == 1:
                print("hago de cuenta que esta respuesta se perdió", flush=True)
                continue
            s.sendto(f"anotado, van {anotados}".encode(), origen)
    except TimeoutError:
        print("diez minutos sin mensajes: cierro")
    except KeyboardInterrupt:
        print("cierro")
```

The new rule goes **after** adding to `anotados`: the order was done and what’s missing is the reply. Before it, it would be `pierde-pedido` again.

In these outputs, `intento` is “attempt”, `hago de cuenta que esta respuesta se perdió` is “I’ll pretend this reply got lost” and `sin respuesta: no sé si el pedido quedó anotado`, “no answer: I don’t know whether the order was noted”.

With `normal`:

```text
intento 1: anotado, van 1
código de salida: 0
```

With `pierde-pedido`, the counter and the kitchen:

```text
intento 1: tiempo agotado
intento 2: anotado, van 1
código de salida: 0
```

```text
escucho en el puerto 20007 | regla: pierde-pedido
hago de cuenta que este pedido no llegó
del puerto PUERTO: a1 2 pizzas | anotados: 1
cierro
```

With `pierde-respuesta`:

```text
intento 1: tiempo agotado
intento 2: anotado, van 2
código de salida: 0
```

```text
escucho en el puerto 20007 | regla: pierde-respuesta
del puerto PUERTO: a1 2 pizzas | anotados: 1
hago de cuenta que esta respuesta se perdió
del puerto PUERTO: a1 2 pizzas | anotados: 2
cierro
```

The line “código de salida” (exit status) was added by the test; you see it with `echo $?`.

In this test, the number does give the copy away: it says 2, the kitchen started from zero and there’s a single client. Step 6 shows that this clue isn’t enough.

With a 3-second wait, `pierde-respuesta` gives the same as with 1: the reply never arrives and the order is noted twice. A longer wait helps if the reply is **delayed**, not if it’s lost.

With `pierde-pedido` and another counter sending `b7` during the wait, `cliente_3.py` wrote:

```text
intento 1: tiempo agotado
intento 2: anotado, van 2
código de salida: 0
```

And the kitchen:

```text
escucho en el puerto 20007 | regla: pierde-pedido
hago de cuenta que este pedido no llegó
del puerto PUERTO: b7 1 empanada | anotados: 1
del puerto PUERTO: a1 2 pizzas | anotados: 2
cierro
```

The two runs show the same thing at the counter, line by line. In one, `a1` was noted twice; in the other, once, and the other order was `b7`. **The number doesn’t say what got lost.**

With the kitchen closed:

```text
intento 1: rechazado
intento 2: rechazado
intento 3: rechazado
sin respuesta: no sé si el pedido quedó anotado
código de salida: 1
```

Here you know more than the program says: there was one refusal for each send, so none of them found the kitchen. With a timeout in just one of the three, you couldn’t say so any more: that one may have been noted.

## 5. No help: the server that remembers

```python
# servidor_3.py
import socket
import sys

puerto = int(sys.argv[1])
regla = sys.argv[2] if len(sys.argv) > 2 else "normal"
recibidos = 0
respuestas = {}

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.bind(("127.0.0.1", puerto))
    s.settimeout(600)
    print("escucho en el puerto", puerto, "| regla:", regla, flush=True)
    try:
        while True:
            datos, origen = s.recvfrom(1024)
            recibidos += 1
            if regla == "pierde-pedido" and recibidos == 1:
                print("hago de cuenta que este pedido no llegó", flush=True)
                continue
            ident, _, pedido = datos.decode(errors="replace").partition(" ")
            if ident in respuestas:
                print(f"del puerto {origen[1]}: {ident} repetido, no lo anoto de nuevo", flush=True)
            else:
                respuestas[ident] = f"anotado {ident}, van {len(respuestas) + 1}"
                print(f"del puerto {origen[1]}: {ident} {pedido} | anotados: {len(respuestas)}", flush=True)
            if regla == "pierde-respuesta" and recibidos == 1:
                print("hago de cuenta que esta respuesta se perdió", flush=True)
                continue
            s.sendto(respuestas[ident].encode(), origen)
    except TimeoutError:
        print("diez minutos sin mensajes: cierro")
    except KeyboardInterrupt:
        print("cierro")
```

`cliente_3.py` already does its part because it sends the same message in all three attempts, with the same identifier. If it generated it inside the `for`, each attempt would be a new order.

With `pierde-respuesta`:

```text
intento 1: tiempo agotado
intento 2: anotado a1, van 1
código de salida: 0
```

```text
escucho en el puerto 20007 | regla: pierde-respuesta
del puerto PUERTO: a1 2 pizzas | anotados: 1
hago de cuenta que esta respuesta se perdió
del puerto PUERTO: a1 repetido, no lo anoto de nuevo
cierro
```

There’s a single order noted and the client still gets its reply. If you kept only the identifiers and answer with the current total, you also avoid the copy. But if another order came in between the two attempts, the second reply gives a different number from the one it was due. The checker accepts both ways. What isn’t enough is remembering only the last identifier: if another order comes in between, the retry looks new. This dictionary grows without limit. A real server has to decide how long it remembers.

## 6. No help: the nursery’s watering

| The manager’s decision | Wanted | Ordered | Why |
| --- | --- | --- | --- |
| First (`r1`) | 5 | 5 | The reply was lost or delayed; the identifier prevented the copy |
| Second (`r2`) | 5 | 5 | No failures |
| Third (`r3` and `r4`) | 5 | 10 | Reopening the app created another identifier |
| Fourth (`r5`) | 5 | 5, and 10 after 08:32 | The controller accepted the order at 08:30:00; the restart wiped the memory |

By 08:31 the controller had ordered **25 minutes**. If it handles the 08:32 attempt, `r5` looks new to it: **30 minutes** ordered, against the 20 that were wanted.

These aren’t minutes of water. At 08:31 the `r5` order was one minute old, and the program had crashed one second after accepting it: the records don’t say whether the valve stayed open. If you counted elapsed time, up to 21 minutes, that’s also right, as long as you said so.

**The 08:30:02 note is wrong.** The refusal says that one send wasn’t delivered. It doesn’t cover the first attempt, which ended in silence and had already been accepted: it’s in the controller’s record, at 08:30:00. “Refused” invites you to read “it wasn’t done”, and that would hold if every attempt, from the first one, had had its own refusal. The opposite, that the water came out, can’t be stated either: what’s on record is the order.

**What to change:**

- **Keep the identifier on the phone** until there’s an answer, and use the same one on reopening. It fixes `r3` and `r4`. It doesn’t fix the controller’s restart.
- **Keep the controller’s identifiers on disk**, before watering. It fixes `r5`. One case remains: if it’s cut off between saving and watering, it doesn’t water, and it remembers that it did.
- **Change the message** to `regar hasta 08:35`. Repeating it makes no difference, even if everything’s forgotten, and an 08:36 retry doesn’t water. It needs clocks that are right, and an old copy that arrives late can overwrite a newer order.

Any of the three will do if you said which failure remains. **Comparing the text doesn’t work:** `r1` and `r2` say the same thing and are two different decisions. Looking at the port doesn’t either: `r1` and `r2` left from the same one, and `r3` and `r4`, which were a single decision, from two.

**What can’t be known:** whether the 08:00:00 reply was lost or arrived late, why the program closed, or whether the water really came out. The controller’s record says that it gave the order.
