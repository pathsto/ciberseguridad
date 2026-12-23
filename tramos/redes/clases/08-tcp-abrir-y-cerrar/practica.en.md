---
original: c16963cb10c3
---
# Opening, closing and being left waiting

**Help allowed: documentation** in parts 1 to 6: the class texts, `man ss` and the [socket documentation](https://docs.python.org/3/library/socket.html). It’s for looking up how something is written, not for being given the prediction. In part 7, **no help**. Everything is free and needs no account.

**Before checking,** write down what you expect to see. **Afterwards,** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

It’s 200 minutes in seven parts. You can stop at the end of any of them and go on another day with what you kept under “To pick up again”. If you do it in two sittings, the best place to stop is between 3 and 4.

**What you need.** A Linux terminal, like the one in your virtual machine from the Architecture stage, Python 3.10 or later, `ss` and the lab folder. The mandatory part goes through `127.0.0.1`, without `sudo`. Make a folder for your programs, for example `~/redes08`, and clone the path if you don’t have it:

```sh
git clone https://github.com/pathsto/ciberseguridad.git
cd ciberseguridad/tramos/redes/labs/08-tcp-abrir-y-cerrar
```

The programs are written in Spanish: `estudio` is the studio, `fonoteca` the record library, `escucha` the socket that listens and `conexion` the one for each client.

**If you use another system,** parts 1, 2, 6 and 7 are the same. `ss` belongs to Linux, and the times and error texts may change: in parts 3 to 5 write the predictions and compare them with the saved outputs in the solution. Write “read”, not “run”.

**If something fails, don’t go on to the next step.** Write down the command and the message.

- `Address already in use` when you don’t expect it: another program is left on that port, or a `TIME-WAIT` from a moment ago. Don’t go on to `listen`. Close the Python consoles with `exit()`, wait a minute and start the part again. If it goes on, change 20008 to another number between 20000 and 30000 everywhere.
- `timed out` in `accept` or `recv`: a minute went by and nothing arrived. The socket is still good: do the missing step in the other console and repeat the line.
- `Broken pipe` or `Connection reset by peer`: the other side has already closed. Close both consoles and start the part again.
- `ss` doesn’t show something you expected: check whether more than a minute has passed since the previous step. If it has, the `FIN-WAIT-2` or the `TIME-WAIT` has already expired. Close both consoles and repeat the connection from `fonoteca 1`.

## 1. The close in the source (20 min)

In [Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/tcp.html), read §5.2.3, “Connection Establishment and Termination”, with its two figures. Answer in your own words and copy the short sentence you rely on:

1. Which two pieces of data do the ends want to agree on when opening? Why does each one acknowledge one number more than the one it received?
2. If the third segment of the opening gets lost, does the connection still work? Why?
3. Which states does the side that closes first go through? And the other?
4. What problem does `TIME_WAIT` avoid? The book asks for a wait of twice the time a datagram can live in the network, and takes that lifetime as 120 seconds (it explains this at the end of §5.2.1). How long is the wait? Write it down, because in part 4 you’ll look at how long Linux waits.

If the page doesn’t open, answer with readings 1 and 3 and write down that you didn’t check it.

**To pick up again:** keep the four answers.

## 2. The numbers, by hand (30 min)

1. The studio starts at 7300 and the library, at 42000. This happens, in order: the connection opens; the studio sends 25 bytes; the library sends 300; **the library closes**; the studio still sends 12; the studio closes. Each sending of data is acknowledged with a separate ACK, and so is each FIN.

   Write the whole table: segment number, who sends it, type, `seq`, `ack` and bytes of data. There are 13 segments. Next to it, note which state each end is in from the first FIN on.
2. Check your table with a sum: how many numbers did each side take up in all, and does it match the last `ack` it received?
3. Compare with the program, which applies the same rule and opens no connection:

   ```sh
   python3 tcp.py numeros casos/practica.txt
   ```

4. Write the flags of segments 1, 2, 3 and 8 as `tcpdump` would show them.
5. **A new round.** `bash preparar.sh` sets up another connection in `trabajo/`. Read `trabajo/ronda.txt` and fill in `trabajo/respuestas.txt`. Write down how many you expect to have right and run `bash check.sh`. What happened is written in `caso.txt`; looking at it spoils nothing, but the table already says it all. For another round, rename `trabajo`.

**To pick up again:** keep your table and the round, with the answers you corrected.

## 3. Opening, one line at a time (30 min)

You’re going to play the library and the studio in two Python consoles, and look on from a third terminal. Type the lines one by one.

**Terminal 1**, the library. Open `python3` and type:

```python
# fonoteca 1
import socket
escucha = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
escucha.bind(("127.0.0.1", 20008))
escucha.listen()
escucha.settimeout(60)
```

**Terminal 3**, for looking. This function (`mirar`, “look”) shows the connections on a port, from both sides:

```sh
mirar() { ss -tanp "( sport = :${1:-20008} or dport = :${1:-20008} )"; }
mirar
```

1. **Prediction.** Now the studio connects and sends its request, but the library does **not** call `accept`. Does `connect` finish fine, fail or wait? And `sendall`? How many rows will `mirar` show, and in which state?

   **Terminal 2**, the studio. Open `python3`:

   ```python
   # estudio 1
   import socket
   s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   s.settimeout(60)
   s.connect(("127.0.0.1", 20008))
   s.sendall(b"disco 312")
   s.getsockname()
   ```

2. Run `mirar`. Both ends are on the same machine, so each connection shows up twice. Which is which? In the `Recv-Q` column there are two numbers other than zero: what does each one count? The `ss` page doesn’t say: work it out from what the studio did and what’s still to be done at the library. What’s one of the rows missing in the program column, and why?
3. Now the library does attend:

   ```python
   # fonoteca 2
   conexion, origen = escucha.accept()
   conexion.settimeout(60)
   origen
   conexion.recv(100)
   conexion.sendall(b"disponible")
   ```

   Compare `origen` with what `s.getsockname()` returned. At the studio, `s.recv(100)`. Run `mirar` again: what changed?
4. **Refused.** Choose a port where there’s nobody: `mirar 20009` should show no connections. **Predict** what the studio sees, how long it takes and what’s left in `ss`. Then, in terminal 2:

   ```python
   # estudio 2
   otro = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   otro.settimeout(5)
   otro.connect(("127.0.0.1", 20009))
   ```

5. Complete this sentence with what you saw: “`connect` finishing without an error proves that…, and doesn’t prove that…”.

**Optional, with `sudo`** (about 5 more minutes, not in the total). To see the real segments, in another terminal: `sudo tcpdump -n -S -i lo 'tcp port 20008 or tcp port 20009'`. Close the consoles, wait a minute and repeat the part. Look for the three segments of the opening and the RST from 20009, and follow their numbers as in part 2. Stop it with Ctrl+C. **There’s no reference output:** the CI works with an ordinary user and doesn’t capture.

**To pick up again:** keep the outputs of `mirar`. Part 4 goes on with these same consoles: if you stop here, close them with `exit()` and, when you come back, repeat `fonoteca 1`, `estudio 1`, `fonoteca 2` and `s.recv(100)`.

## 4. Closing, first one and then the other (40 min)

Do this part in one go: some steps depend on a one-minute clock.

1. **Prediction.** The studio closes and the library hasn’t yet. Which state is each end in? Write it down, and only then type `s.close()` at the studio and run `mirar`. Look at the library’s `Recv-Q` too: the studio sent no new byte of data. What does that number count?
2. At the library, within the minute:

   ```python
   # fonoteca 3
   conexion.recv(100)
   conexion.close()
   ```

   What did `recv` return? Run `mirar`. Which row is left, and whose port is it? Look again with the clock: `ss -tano 'sport = :20008 or dport = :20008'`. How long is left?
3. **Can the library be restarted?** With that `TIME-WAIT` still there, predict whether the `bind` will work:

   ```python
   # fonoteca 4
   escucha.close()
   escucha = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   escucha.bind(("127.0.0.1", 20008))
   escucha.listen()
   escucha.settimeout(60)
   ```

4. **Now the library closes first.** At the studio, another connection:

   ```python
   # estudio 3
   s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   s.settimeout(60)
   s.connect(("127.0.0.1", 20008))
   s.sendall(b"disco 7")
   ```

   At the library:

   ```python
   # fonoteca 5
   conexion, origen = escucha.accept()
   conexion.recv(100)
   conexion.sendall(b"prestado")
   conexion.close()
   ```

   Before going on, read step 5 and write down its two predictions: the minute of the next `TIME-WAIT` starts with the studio’s `s.close()`. Only then type this at the studio, and look at the two `recv` calls:

   ```python
   # estudio 4
   s.recv(100)
   s.recv(100)
   s.close()
   ```

   **Predict** whose the `TIME-WAIT` will be and run `mirar`.
5. **Restarting again.** This step has to fit within the `TIME-WAIT` minute. **Predict before you start:** does `fonoteca 4` work again? Is it enough to add `SO_REUSEADDR` only now, as in `fonoteca 6`?

   You can paste the blocks you’ve already typed once, up to the `bind` line. The two that follow go in only if `bind` worked: a `listen` without `bind` takes any port and listens on all of your machine’s addresses.

   Repeat `fonoteca 4` and, straight away, type:

   ```python
   # fonoteca 6
   escucha.close()
   escucha = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
   escucha.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
   escucha.bind(("127.0.0.1", 20008))
   escucha.listen()
   escucha.settimeout(60)
   ```

   Run `mirar` straight away. If the `TIME-WAIT` with 20008 as its local port is gone, the test doesn’t count: repeat the whole of `fonoteca 4`, to go back to a server without the option, and start again from step 4.

   If it’s still there, neither of the two worked. Explain the first error by comparing the outputs of `mirar` from steps 2 and 4. The second has another reason: on Linux, both the socket that left the `TIME-WAIT` and the new one have to have asked for the option. Repeat `mirar` until that `TIME-WAIT` goes away, about a minute, and type `fonoteca 6` again: this time there’s no error.
6. **The same test, with the option from the start.** Repeat `estudio 3`, `fonoteca 5` and `estudio 4`, and run `mirar`: the `TIME-WAIT` is the library’s again. Predict, and repeat `fonoteca 6` straight away, also within the minute. What was the only thing that changed between this test and the one in step 5?
7. Compare the seconds you saw with the wait you worked out in part 1. Why can they differ?

**To pick up again:** keep the outputs and your explanations from steps 5 and 6. Close both consoles with `exit()`.

## 5. A `CLOSE-WAIT` that won’t go away (25 min)

The library is now a program that attends to many. Save it as `~/redes08/servidor_1.py`. It answers fine, and it has a fault:

```python
# servidor_1.py
import socket
import sys

puerto = int(sys.argv[1])
conexiones = []

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as escucha:
    escucha.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    escucha.bind(("127.0.0.1", puerto))
    escucha.listen()
    escucha.settimeout(600)
    print("escucho en el puerto", puerto, flush=True)
    try:
        while True:
            conexion, origen = escucha.accept()
            conexiones.append(conexion)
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

And this is the studio, in `cliente_1.py`:

```python
# cliente_1.py
import socket
import sys

puerto = int(sys.argv[1])

with socket.create_connection(("127.0.0.1", puerto), timeout=5) as s:
    s.sendall(b"disco 312")
    print(s.recv(100).decode())
```

1. Open the server in terminal 1, `python3 servidor_1.py 20010`, and run the client **three times** in terminal 2. The client takes the same port: `python3 cliente_1.py 20010`. All three get their answer. **Predict** how many rows `mirar 20010` will show, and in which states, and check it.
2. Which end closed? Which program has to do something?
3. Wait a little over a minute and look again. What went away and what stayed? What would happen after a year?
4. Close the server with Ctrl+C and look once more. Someone suggests restarting it every night. What does that fix and what doesn’t it?
5. Copy it as `servidor_2.py` and fix it: after each client, the connection has to end up closed **always**, also if the client connects and asks for nothing, leaves without asking or cuts off abruptly. The five seconds of patience, the answer and the “escucho en el puerto” (“listening on port”) notice don’t change. Check it by hand and with the checker, which takes less than a minute:

   ```sh
   bash check.sh servidor ~/redes08/servidor_2.py
   ```

**To pick up again:** keep your program, the checker’s output and the three outputs of `mirar`.

## 6. The one left without an answer (30 min)

Inside your machine the way back can’t be missing. This case is **calculated**: the program reads a network written in a file, applies the routing rule and says which segment arrives. It sends nothing.

```text
estudio ------------ r1 ------------ fonoteca
192.168.30.20        .30.1  .40.1    192.168.40.10, listening on 20008
```

1. Read `redes/completa.txt` and `redes/sin-vuelta.txt`. Which line is missing in the second?
2. **Predict** all eight cases before running anything. For each one: which segments arrive, what the studio’s program sees and what `ss` would show at each end while it waits. In `dos-routers.txt` the library is in another building, behind `r2`.

   | Network | Port 20008, open | Port 20009, closed |
   | --- | --- | --- |
   | `completa.txt` | … | … |
   | `sin-vuelta.txt` | … | … |
   | `dos-routers.txt` | … | … |
   | `sin-ida.txt` | … | … |

3. Check them one by one:

   ```sh
   python3 tcp.py conectar redes/completa.txt estudio fonoteca 20008
   ```

   In its answers, `llega` is “arrives”, `se corta` is “breaks off” and `silencio` is “silence”.
4. How many cases look the same from the studio? Of those, which can a capture on the library’s interface tell apart, and which can only `ss` at the library?
5. Repair them in a copy, with a `ruta … via …` line on the right host, and run both columns again. Why is it worth trying the closed port too?
6. The program assumes there are no filters. It doesn’t take `rp_filter` into account either, a setting with which Linux can discard a packet if it has no route to its source. If it were on at the library in `sin-vuelta.txt`, would anything change in what the studio sees?

**Optional, in your virtual machine** (about 20 more minutes, not in the total). `laboratorio.sh` builds the network of `sin-vuelta.txt` with network namespaces. **It hasn’t been run yet:** it was written from the documentation and there’s no reference output. Read it before giving it `sudo`. You need `iproute2`, `tcpdump` and `curl`.

1. `sudo bash laboratorio.sh armar` (build) and `sudo bash laboratorio.sh ver` (view).
2. In another terminal, a server at the library: `sudo ip netns exec rd8-fonoteca python3 -m http.server 20008 --bind 192.168.40.10 --directory redes`.
3. In another, the capture: `sudo ip netns exec rd8-fonoteca tcpdump -n -S -i eth0 tcp`.
4. In the first, `sudo ip netns exec rd8-estudio curl --noproxy '*' --max-time 20 http://192.168.40.10:20008/`. While it waits, from another terminal, `sudo ip netns exec rd8-estudio ss -tan`, and the same with `rd8-fonoteca`. Does the SYN come in? Does anything go out?
5. Add the route: `sudo ip -n rd8-fonoteca route add default via 192.168.40.1`. Repeat with port 20008 and with 20009. Look for `[S]`, `[S.]`, `[F.]` and `[R.]` in the capture, and follow the numbers as in part 2.
6. Stop everything with Ctrl+C and run `sudo bash laboratorio.sh borrar` (delete).

If a step fails, write down the command and the message, delete the network and stay with what you calculated.

**To pick up again:** keep the table of eight cases, with “calculated” or “observed” next to each one.

## 7. No help: the club that takes no bookings (25 min)

On paper. Fictional case, with data put together by hand for the class.

A club has a server, `reservas`, listening on port 8443. The screen at the entrance, `cartelera`, asks it for the bookings **30 times a minute**, with a new connection each time. There are no filters on that network. From today, `porteria`, in another building, also has to connect, and it can’t.

Someone counted the connections on port 8443 three times:

| Time | `reservas`: `CLOSE-WAIT` | `reservas`: `TIME-WAIT` | `cartelera`: `TIME-WAIT` | `cartelera`: `FIN-WAIT-2` |
| --- | --- | --- | --- | --- |
| 09:00 | 40 | 0 | 29 | 1 |
| 10:00 | 100 | 0 | 29 | 1 |
| 11:00 | 160 | 0 | 29 | 1 |

They also noted three tests, all at 11:

- From `cartelera`, connecting to 8443 works. To 8444, where there’s nothing, it gives “refused” at once.
- From `porteria`, 8443 times out. So does 8444.
- While `porteria` was waiting, `ss` on `reservas` showed a connection in `SYN-RECV` with `porteria`’s address.

And they wrote this:

> 1. `cartelera` always has about 30 connections stuck in `TIME-WAIT`. Its program needs fixing so that it closes properly.
> 2. The `CLOSE-WAIT` on `reservas` grow because `cartelera` hangs up without notice.
> 3. `porteria` can’t get in because `reservas` is full: it already has 160 connections.
> 4. Restarting `reservas` every night solves both things.

Hand in:

- a verdict on each point: what the data support and what they don’t;
- how many connections per minute are left unclosed and what share of the total they are, with the numbers in the table that confirm it;
- which stretch of the path between `porteria` and `reservas` definitely works, which is in doubt and what you’d look at now;
- for each of the two problems, the test that would make you discard your explanation;
- what you can’t know from these data.

**To pick up again:** keep your verdict before opening the solution.

> **Source:** the questions in part 1 come from §5.2.3 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/tcp.html), by Larry Peterson and Bruce Davie. The `ss` options, from [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html). What `Recv-Q` counts depending on the state, from `tcp_diag_get_info` in [net/ipv4/tcp_diag.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/tcp_diag.c), version 6.12. The commands of the optional parts, from [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html), [veth(4)](https://man7.org/linux/man-pages/man4/veth.4.html) and [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html). `rp_filter`, from the [kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html). All of that is linked only. The cases and the programs are our own.
