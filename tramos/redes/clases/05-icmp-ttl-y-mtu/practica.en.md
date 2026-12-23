---
original: 305d1851cc47
---
# Who sends the notice and what fits

**Help allowed: documentation** in parts 1 to 4: the class texts, the manual pages (`man ping`, `man traceroute`) and the sources in part 1. It’s for looking up how something is written, not for being given the prediction ready-made. In part 5, **no help**. Everything is free and needs no account.

It’s 175 minutes in five parts. You can stop after any of them and go on another day with what you saved under “To pick up later.”

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**What you need.** Paper, Python 3.9 or later and the lab folder. If you don’t have the repository, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/redes/labs/05-icmp-ttl-y-mtu
python3 avisos.py
```

The last command shows the four you’re going to use. `avisos.py` reads a network written in a file and applies the rules of the class. **It calculates, it doesn’t observe:** it doesn’t open connections or look at your computer’s network. Its commands and output are in Spanish:

| In the program | Means |
| --- | --- |
| `mandar`, `trazar` | send, trace |
| `datos=`, `df=si`, `df=no` | data bytes, with DF, without DF |
| `PEDIDO`, `RESPUESTA`, `AVISO` | request, reply, notice |
| `VE: la respuesta`, `VE: nada` | sees: the reply, sees: nothing |
| `VE: un aviso de …` | sees: a notice from … |
| `VE: un error de su propio sistema` | sees: an error from its own system |
| `no hay ruta hacia el destino` | there is no route to the destination |
| `nadie contesta por esa dirección` | nobody answers for that address |
| `se agotó el TTL` | the TTL ran out |
| `el paquete no entra en el enlace que sigue` | the packet doesn’t fit in the next link |
| `es para él` | it’s for this machine |
| `recibe TTL 1, lo baja a 0 y lo descarta` | receives TTL 1, lowers it to 0 and discards it |
| `ninguna fila incluye a …` | no row covers … |
| `el paquete mide … y el enlace que sigue admite …` | the packet is … long and the next link allows … |
| `no entra en … y no lleva DF: lo parte` | doesn’t fit in … and has no DF: it splits it |
| `no manda avisos` | doesn’t send notices |
| `no tiene ruta hacia …: el aviso no sale` | has no route to …: the notice doesn’t go out |

**Choose an option** for part 4 and write it down. The other parts are the same for both:

- **With a virtual machine:** your own, with Linux, `sudo`, `iproute2`, `ping`, `tcpdump`, `nftables` and `tracepath`. You set up the network with network namespaces.
- **Without a virtual machine:** the same network in a file. Next to each result write “calculated by a program,” not “observed.”

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `python3` isn’t found, install Python from your system’s packages or from python.org. If you can’t use Python, do parts 1, 2, 3 (steps 1 to 3) and 5 by hand, and compare with the solution after writing all your predictions. The round is left pending, and so is part 4 if you have no virtual machine: write that down.
- If `avisos.py` names a line of the file, that line is written wrong. Correct it or copy the original again.
- If a page in part 1 doesn’t open, do what you can with readings 1 and 3 and write down what was left unchecked.
- If `laboratorio.sh` stops while setting up, it deletes what it had set up and ends. Run `sudo bash laboratorio.sh borrar`, read the message and, if you can’t solve it, go on with the option without a virtual machine.

## 1. The notices in the source (25 min)

1. In [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html), find “Destination Unreachable Message” and “Time Exceeded Message.” Make a table with codes 0, 1, 3 and 4 of type 3 and code 0 of type 11: what each one says and whether it’s sent by a router (the text says *gateway*) or by the destination machine.
2. Where does the address the notice goes to come from? Which part of the original packet is copied, and what for?
3. Look at the verb: **must** the router send the notice or **may** it? Compare with the start of §5.2.7.1 of [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html) and with what its §5.3.1 says about an expired TTL, and find in its §4.3.2.7 two cases in which it’s forbidden. What does all that tell you about a silence?
4. Open `avisos.py`. In the function `viaje`, in what order does the router look at the route, the TTL, the size and the neighbor? In `avisar`, in which cases does the machine that sent the packet not find out?

**To pick up later:** save the table and the list of cases without a notice.

## 2. The header sums (25 min)

The network is the one from the reading: 1500 on every link and 1400 between `r1` and `r2`. It goes from `recepcion` to `placas`. Everything sent is a `ping`. For the IPv6 ones, assume that the source doesn’t split: it sends each packet whole.

1. **By hand**, complete the table: how long the packet is, whether it arrives and, if not, who notices.

   | | Version | Data | DF | Length | Does it arrive? | Who notices |
   | --- | --- | --- | --- | --- | --- | --- |
   | a | IPv4 | 1372 | yes | | | |
   | b | IPv4 | 1380 | yes | | | |
   | c | IPv4 | 1380 | no | | | |
   | d | IPv4 | 1472 | yes | | | |
   | e | IPv4 | 1473 | yes | | | |
   | f | IPv6 | 1352 | — | | | |
   | g | IPv6 | 1372 | — | | | |

2. Check them one at a time. For IPv4 and for IPv6:

   ```sh
   python3 avisos.py mandar redes/clinica.txt recepcion placas datos=1372
   python3 avisos.py mandar redes/clinica6.txt recepcion placas datos=1352
   ```

   To send without DF, add `df=no`. If it doesn’t match, look for the header you missed or added.
3. Rows `d` and `e` don’t arrive. Is it the same fault? Compare who says so.
4. Without running anything: over that same link, how many data bytes fit in a UDP packet over IPv4? And in a TCP one over IPv4 without options? And if that TCP header carries 12 bytes of options? UDP is 8 long and TCP, 20 without options.

**To pick up later:** save the table, with the sums you corrected.

## 3. Four faults and a round (45 min)

1. In the same network, predict for each packet from `recepcion` who notices, what the notice says and who it goes to:

   | | Destination | Options |
   | --- | --- | --- |
   | a | `192.168.70.9` | |
   | b | `192.168.60.99` | |
   | c | `192.168.50.99` | |
   | d | `placas` | `ttl=1` |
   | e | `placas` | `ttl=2` |
   | f | `placas` | `ttl=3 datos=1400` |

   Check them with `mandar`, for example:

   ```sh
   python3 avisos.py mandar redes/clinica.txt recepcion placas ttl=3 datos=1400
   ```

2. `redes/clinica-muda.txt` is the same network, with a filter on `r1`: no notice leaves `r1` or goes through it. Predict what `recepcion` sees in each of the six. Which ones can no longer be told apart? Which one stays the same, and why? Check it.
3. In `redes/clinica-bucle.txt`, someone gave each router a default route towards the other. Predict what happens to a `ping` to `192.168.70.9`, which leaves with TTL 64: who sends the notice and what it says. Check it, and then run `python3 avisos.py trazar redes/clinica-bucle.txt recepcion 192.168.70.9`. How do you recognize the loop?
4. **A new round.** `bash preparar.sh` sets up a network of three routers and seven random packets in `trabajo/`. Read `trabajo/ronda.txt` and `trabajo/envios.txt` and complete `trabajo/respuestas.txt` by hand, looking only at the packet’s way there. Each answer is the word `llega` (it arrives) or three things: which machine notices, the fault (`sin-ruta`, no route; `ausente`, absent; `ttl` or `mtu`) and whether `origen` finds out (`si` or `no`). In that network, the router that says `calla` (keeps quiet) doesn’t send notices of its own, and does let other machines’ notices through. If `origen` itself notices, it finds out. Write down how many you expect to have right and run `bash check.sh`. If you don’t have Bash, use `python3 avisos.py preparar` and `python3 avisos.py comprobar`.

**To pick up later:** save your predictions and the round, with what you corrected. For another round, rename `trabajo`.

## 4. The clinic at work (45 min)

The minutes don’t include installing packages.

### With a virtual machine

**This lab has not been run yet.** The script and the commands were written from the documentation. There is no reference output: what you see on your machine is what counts. Read `laboratorio.sh` before giving it `sudo`. Each machine is a network namespace, and everything stays inside `rd5-recepcion`, `rd5-r1`, `rd5-r2` and `rd5-placas`.

1. On the machine, outside the lab, save `ip route > antes.txt` and `ip -br link >> antes.txt`.
2. Set up the network and look at it: `sudo bash laboratorio.sh armar` and `sudo bash laboratorio.sh ver`. Find the 1400 link.
3. Open another terminal and leave a capture running on `recepcion`: `sudo ip netns exec rd5-recepcion tcpdump -n -v -i eth0 icmp`. In the first one, predict and send:

   ```sh
   sudo ip netns exec rd5-recepcion ping -c 1 -W 5 192.168.70.9
   sudo ip netns exec rd5-recepcion ping -c 1 -W 5 192.168.60.99
   sudo ip netns exec rd5-recepcion ping -c 1 -W 5 192.168.50.99
   sudo ip netns exec rd5-recepcion ping -c 1 -W 5 -t 2 192.168.60.30
   ```

   For each one write down the sender of the notice, the text and whether the notice shows up in the capture. Which one doesn’t, and why?
4. Now the size. Predict and send with `-M do` and `-s 1372`, `-s 1373` and `-s 1473`:

   ```sh
   sudo ip netns exec rd5-recepcion ping -c 1 -W 5 -M do -s 1372 192.168.60.30
   ```

   Repeat the 1373 one. Who says so the first time and who the second? Look at `sudo ip -n rd5-recepcion route get 192.168.60.30`. Then try 1373 with `-M dont` and look at the capture: who split it?
5. **The black hole.** Run `sudo bash laboratorio.sh callar`: it adds a filter in `rd5-r1` that discards those notices. Delete what `recepcion` remembered with `sudo ip -n rd5-recepcion route flush cache`. Predict the ordinary `ping` and the 1373 one with DF, and check them. Give the notices back with `sudo bash laboratorio.sh hablar`.
6. Run `sudo ip netns exec rd5-recepcion tracepath -n 192.168.60.30`. On which line does the MTU of 1400 appear? Compare the hops with `python3 avisos.py trazar redes/clinica.txt recepcion placas`.
7. Stop the capture with Ctrl+C and run `sudo bash laboratorio.sh borrar`. Save `ip route` and `ip -br link` again in `despues.txt` and compare with `diff antes.txt despues.txt`. What do you expect?

### Without a virtual machine

1. Copy the network: `cp redes/clinica.txt redes/clinica-copia.txt`. At each step predict, check and put the copy back as it was.
2. **A second narrow link.** In the copy, add `mtu 1300` to `r2`’s interface `192.168.60.1/24` and to `placas`’s. Predict who sends the notice with `datos=1400` and who with `datos=1300`, and which number each one gives. How many notices does `recepcion` need to find the MTU of the path?
3. **A notice with no way back.** On `r2`, delete the row towards `192.168.50.0/24`. Predict what `recepcion` sees with a `ping` to `192.168.60.99` and with one to `placas`. Who finds out that `placas`’s reply was lost?
4. **The black hole.** With `redes/clinica-muda.txt`, compare `datos=56` and `datos=1400`. In a copy, remove only the line `calla` and repeat. Does the large packet arrive now? What changed?
5. **Two traces.** Run `trazar` from `recepcion` to `placas` with `clinica.txt` and with `clinica-placas-calla.txt`. Write what you can state about `placas` in each one, and check the second with `mandar`.
6. Write three things a real capture could show and this program can’t.
7. Read steps 3 to 6 of “With a virtual machine,” without running them, and write down which `ping` option corresponds to `datos=`, to `df=si` and to `ttl=`.

**To pick up later:** save each prediction with its result, and whether it was observed or calculated. Delete `antes.txt`, `despues.txt` and the copy of the network if you no longer need them. If you stopped `armar` with Ctrl+C, run `sudo bash laboratorio.sh borrar`.

## 5. The observatory’s report (35 min)

**No help.** Don’t open `redes/observatorio.txt` or run `avisos.py` until you finish. Fictional case.

At an observatory, the computer in the control room, `sala`, `172.22.1.15`, operates the camera in the dome, `cupula`, `172.22.2.40`. The orders sent by the control room arrive. The photos, sent by the dome, start to transfer and stand still, without any error. There are three routers in a row. This is the plan, with the MTU of each interface:

| Machine | Towards the control room | Towards the dome |
| --- | --- | --- |
| sala | — | `172.22.1.15`, 1500 |
| r1 | `172.22.1.1`, 1500 | `10.40.0.1`, 1420 |
| r2 | `10.40.0.2`, 1420 | `10.40.0.5`, 1500 |
| r3 | `10.40.0.6`, 1500 | `172.22.2.1`, 1500 |
| cupula | `172.22.2.40`, 1500 | — |

These tests were calculated by `avisos.py`. The `ping`s are over IPv4 and with DF:

| Test | Result |
| --- | --- |
| `ping` from sala to cupula, 56 bytes of data | Gets a reply |
| `ping` from cupula to sala, 56 bytes of data | Gets a reply |
| `ping` from sala to cupula, 1400 bytes of data | Notice from `172.22.1.1`: doesn’t fit, MTU 1420 |
| `ping` from cupula to sala, 1400 bytes of data | Nothing |

And a trace from `sala` to `cupula`:

```text
 1  172.22.1.1
 2  * * *
 3  10.40.0.6
 4  172.22.2.40
```

Whoever checked it wrote this report:

> 1. `ping` gets a reply in both directions, so there are routes there and back between the control room and the dome.
> 2. In the trace, hop 2 doesn’t answer: `r2` is down.
> 3. The large `ping` from the control room received the notice with the MTU, so the size is already adjusted and the photos are going to fit.
> 4. The large `ping` from the dome gave no notice. In that direction there is no size problem: the camera has to be replaced.

Hand in:

- a verdict on each point: what the evidence supports and what it doesn’t;
- the path of a photo in packets of 1500 with DF: which machine discards it, which notice it should send, to whom and with which number;
- how many data bytes the largest `ping` with DF that crosses carries, with the sum;
- one change that fixes it, where it goes, and the test you would do afterwards. Say which result you expect **before** using the camera again;
- what would make you throw your explanation away;
- what you can’t know from this data.

Only then open `redes/observatorio.txt`, make your change in a copy and check it with `mandar`, from `cupula` to `sala`. If it still doesn’t arrive, look at who discards it now before undoing the change.

**To pick up later:** save your verdict before opening the solution.

> **Source:** the notices in part 1, from [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html) and [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html). The lab commands, from [ping(8)](https://man7.org/linux/man-pages/man8/ping.8.html), [tracepath(8)](https://man7.org/linux/man-pages/man8/tracepath.8.html), [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html), [veth(4)](https://man7.org/linux/man-pages/man4/veth.4.html), [ip-route(8)](https://man7.org/linux/man-pages/man8/ip-route.8.html) and [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). All of that is only linked. The cases, the tables and the program are our own.
