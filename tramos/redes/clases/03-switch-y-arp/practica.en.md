---
original: 783fea3a9b46
---
# Predict who each frame reaches

**Help allowed: documentation** in parts 1 to 4: the class texts, the manual pages (`man ip-neighbour`, `man bridge`, `man tcpdump`) and the sources for part 1. It’s for looking up how to write something, not for getting the prediction done for you. In part 5, **no help**. Everything is free and needs no account.

It’s 200 minutes in five parts. You can stop at the end of any of them and carry on another day with what you saved under “To pick up again.”

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**What you need.** Paper, Python 3.9 or later and the lab folder. If you don’t have the path, run `git clone https://github.com/pathsto/ciberseguridad.git`. Then, from where you cloned it:

```sh
cd ciberseguridad/tramos/redes/labs/03-switch-y-arp
python3 red.py
```

The last command shows the four you’re going to use. `red.py` reads a network written in a file and applies the rules from the class. **It calculates, it doesn’t observe:** it doesn’t open connections or look at your computer’s network.

Its output is in Spanish. What you need to read it:

| In the output | Means |
| --- | --- |
| `todos` | everyone: the broadcast |
| `datos` | data |
| `¿quién tiene…? Contestale a…` | who has…? Tell… |
| `… soy yo` | … that’s me |
| `IP: de … a …` | IP packet, from … to … |
| `entra por`, `sale por` | comes in on, goes out on |
| `aprende`, `renueva` | learns, refreshes |
| `estaba en el 3, ahora en el 5` | was on 3, now on 5 |
| `no tiene a …`, `tiene a … ahí` | doesn’t have …, has … there |
| `sale por ningún puerto`, `está del lado por el que entró` | goes out on no port, it’s on the side it came in from |
| `llega a`, `nadie` | reaches, no one |
| `Vecinos de` | neighbors of |
| `descarta`, `reenvía` | discards, forwards |

**Choose an option** for part 4 and write it down. The other parts are the same for both:

- **With a virtual machine:** your own, with Linux, `sudo`, `iproute2`, `ping` and `tcpdump`. You set up the network with network namespaces.
- **Without a virtual machine:** the same network in a file, traced with `red.py`. Next to each result write “calculated by a program,” not “observed.”

**If something fails, don’t go on to the next step.** Write down the command and the message.

- If `python3` isn’t found, install Python from your system’s packages or from python.org.
- If `red.py` names a line in the file, that line is written wrong. Fix it or copy the original again.
- If a command in `laboratorio.sh armar` fails, or you stop it with Ctrl+C, it deletes what it had set up and exits. Run `sudo bash laboratorio.sh borrar`, read the message and, if you can’t solve it, continue with the option without a virtual machine.
- If you set up the network again, stop the captures and start them over: the earlier ones stayed in the namespaces that were deleted.

## 1. The rules in the source (30 min)

1. In [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/ethernet.html), read §3.2.1, “Learning Bridges.” A *bridge* is the switch. The last paragraph says that the table isn’t needed for the network to work correctly. Explain why with the rules from reading 1, and what gets worse if the table is always empty.
2. In [§3.3.6](https://book.systemsapproach.org/internetworking/basic-ip.html), “Address Translation (ARP),” find what a machine that hears an ARP question does. Write down the three cases: it already had whoever is asking, it’s the one being looked for, neither.
3. Open `red.py`. In the function `trama`, find the line that learns and the one that decides. What would happen if the switch learned from the **destination** instead of the source? Follow it by hand with two frames: `edicion` → `impresora` and then `notebook` → `impresora`. Keep to the order in reading 1, it learns first and decides afterwards, and to its small rule. Then find the three cases from point 2 in `recibir_arp`.

If a page of the book doesn’t open, do that point with readings 1 and 2 and write down what was left unchecked.

**To pick up again:** save the three cases and your explanation for point 3.

## 2. Ten frames and a switch (35 min)

The studio now has a five-port switch. `edicion` is on 1, `impresora` on 2 and `router` on 4. Ports 3 and 5 each go to a small switch, in two rooms, always on. `notebook` is in the room on port 3. The table starts empty, and entries expire after 120 seconds with no frames from that machine.

| | Event |
| --- | --- |
| 1 | `edicion` → `impresora` |
| 2 | `impresora` → `edicion` |
| 3 | `edicion` → `impresora` |
| 4 | `notebook` → broadcast |
| 5 | `router` → `notebook` |
| | `notebook` is taken to the room on port 5. It doesn’t send anything yet |
| 6 | `edicion` → `notebook` |
| 7 | `notebook` → `router` |
| 8 | `edicion` → `notebook` |
| | 200 seconds go by with no frames |
| 9 | `router` → `impresora` |
| 10 | `impresora` → `router` |

1. **By hand**, make a table with five columns: frame, what the switch learns, what it finds when it looks up the destination, which ports it goes out on and whether it reaches the destination. The small switches’ ports count even if there’s no one on them.
2. Compare, one at a time:

   ```sh
   python3 red.py seguir redes/tramas.txt
   ```

   In the file, `todos` is the broadcast. If it doesn’t match, find which step the difference was in: learning or deciding.
3. Without running anything, answer:
   - if frame 2 hadn’t existed, which ones change?
   - if someone had emptied the switch table right before frame 6, where would 6 have gone out, and would it have arrived?

   Check it with a copy of the file, for example `redes/tramas-copia.txt`. Emptying the table is written `vaciar switch`.
4. **A new round.** `bash preparar.sh` sets up eight random frames in `trabajo/`. Read `trabajo/ronda.txt` and fill in `trabajo/respuestas.txt` by hand, with the ports each one goes out on, in any order, like `1 2 5`. In the round, `mover` moves a machine to another port, `esperar` lets seconds go by and `vaciar switch` empties the table. Write down how many you expect to get right and run `bash check.sh`. It answers `bien` (right), `revisala` (look at it again), `sin contestar` (not answered) or `no se entiende` (can’t be read). If you don’t have Bash, use `python3 red.py preparar` and `python3 red.py comprobar`.

**To pick up again:** save the table and your round, with the answers you corrected. For another round, rename `trabajo`.

## 3. Before the packet, a question (40 min)

The same network, with IP addresses. All the tables are empty: the switch’s and each machine’s neighbor table. `notebook` is back on port 3.

| Machine | Port | IP address | Default gateway |
| --- | --- | --- | --- |
| `edicion` | 1 | `192.168.30.20/24` | `192.168.30.1` |
| `impresora` | 2 | `192.168.30.30/24` | `192.168.30.1` |
| `notebook` | 3 | `192.168.30.40/24` | `192.168.30.1` |
| `router` | 4 | `192.168.30.1/24` | |

Four things happen, one after another. Nothing gets to expire:

- **a.** `edicion` sends a request to `192.168.30.30`, which replies.
- **b.** `edicion` sends a request to `198.51.100.7`, which is in another network and replies.
- **c.** `notebook` sends a request to `192.168.30.20`, which replies.
- **d.** `edicion` sends a request to `192.168.30.99`. No one has that IP address.

1. **By hand**, write down all the frames in order. For each one: who sends it, which Ethernet address it goes to, whether it carries ARP or an IP packet, which destination IP address that packet has and which ports it goes out on. You decide how many there are. Count a single ARP question when no one replies.
2. Write down how the switch table and the four neighbor tables end up.
3. Check it with `python3 red.py seguir redes/arp.txt`. If you had a frame too many or too few, find which table you read wrong.
4. Predict what someone capturing on `notebook` sees during a, b, c and d. Check it with `python3 red.py capturar redes/arp.txt notebook`.
5. In **c**, why did `notebook` have to ask, if it had already heard the questions from `edicion`?
6. Looking only at the capture from point 4, what difference is there between the question about `192.168.30.30`, which did get a reply, and the question about `192.168.30.99`, which didn’t?

**To pick up again:** save the list of frames and the five tables.

## 4. Empty one table and not the other (60 min)

The same four machines, now on a four-port switch: `edicion` on 1, `impresora` on 2, `notebook` on 3 and `router` on 4.

### With a virtual machine

**This lab hasn’t been run yet.** The script and the commands were written from the documentation. There is no reference output: what you see on your machine is what counts. Read `laboratorio.sh` before giving it `sudo`. Each machine is a network namespace, a separate copy of the network inside the same machine. The switch is another one, with a Linux *bridge*. Each cable is a pair of virtual interfaces (`veth`). The four Ethernet addresses are the ones from reading 1.

1. On the machine, outside the lab, save `ip route > antes.txt` and `ip -br link >> antes.txt`.
2. Set up the network and look at the tables: `sudo bash laboratorio.sh armar` and `sudo bash laboratorio.sh ver`. What do you expect the switch to have learned before anyone talks?
3. Open two more terminals and leave a capture running in each one. `-e` shows the Ethernet addresses:

   ```sh
   sudo ip netns exec rd3-notebook tcpdump -e -n -i eth0
   sudo ip netns exec rd3-impresora tcpdump -e -n -i eth0
   ```

   **Predict** what each one is going to show. Then, in the first terminal:

   ```sh
   sudo ip netns exec rd3-edicion ping -c 1 -W 2 192.168.30.30
   sudo bash laboratorio.sh ver
   ```

   If a few seconds later an ARP question addressed to a single machine appears, it’s the confirmation described in reading 3.
4. **Make the switch forget.** Predict what `notebook` is going to see. Run the two commands one right after the other:

   ```sh
   sudo bridge -n rd3-switch fdb flush dev br0 dynamic
   sudo ip netns exec rd3-edicion ping -c 1 -W 2 192.168.30.30
   ```

   If your `bridge` doesn’t know `flush`, empty the printer’s port with `sudo ip -n rd3-switch link set dev p2 type bridge_slave fdb_flush`.

   If `notebook` doesn’t see the packet, someone talked between the two commands and the switch learned again: repeat them on a single line, joined with `&&`. If it sees a broadcast ARP question, `edicion` didn’t have the entry either: look at `ver` before going on.
5. **Make the machine forget.** Predict and run:

   ```sh
   sudo ip -n rd3-edicion neigh flush dev eth0
   sudo ip netns exec rd3-edicion ping -c 1 -W 2 192.168.30.30
   ```

   If `notebook` doesn’t see any question, `edicion` learned the printer again: repeat the two commands on a single line. Then compare what it saw in points 4 and 5. Looking only at that capture, what do you know in each case about the switch table, and what about the one on `edicion`?
6. **Towards another network.** Stop the capture on `impresora` and start one just like it on `rd3-router`. `198.51.100.7` plays the part of a machine in another network: to avoid setting up another one, that IP address is on the router itself. Predict the destination Ethernet address and IP address of the request, and run the `ping` from `rd3-edicion` to `198.51.100.7`.
7. **An absent machine.** Predict how many questions `notebook` is going to see and run the `ping` to `192.168.30.99`. Right after that, look at `sudo ip -n rd3-edicion neigh show`. What state is that entry in?
8. Stop the captures with Ctrl+C and run `sudo bash laboratorio.sh borrar`. Save `ip route` and `ip -br link` again in `despues.txt` and compare with `diff antes.txt despues.txt`. What do you expect?

### Without a virtual machine

1. Copy the network: `cp redes/tablas.txt redes/tablas-copia.txt`. Read it. It already has a request from `edicion` to the printer. **Predict** the frames and which ones `notebook` sees. Check it with `seguir` and with `capturar`.
2. **Make the switch forget.** Add `vaciar switch` and `pedir edicion 192.168.30.30` at the end. Predict what `notebook` sees in the second request and check.
3. **Make the machine forget.** Change `vaciar switch` to `vaciar edicion`, which deletes its neighbor table. Predict and check. Looking only at the capture on `notebook`, what do you know in each case about the switch table, and what about the one on `edicion`?
4. **Let time go by.** Change that line to `esperar 200` and then to `esperar 1000`. Both time limits are in the file. Which table expires in each case, and which of the earlier points does it look like?
5. **Towards another network.** Add `pedir edicion 198.51.100.7`. Predict the two destination addresses of the request.
6. **An absent machine.** Copy the original again. Add `pedir edicion 192.168.30.99` and look at the capture on `notebook`. In another copy, add `apagar impresora` (turns it off), `vaciar edicion` and `pedir edicion 192.168.30.30`. Can `edicion` tell an IP address no one uses from a machine that is off?
7. Write down three things a real capture could show and this program can’t.
8. Read points 3 to 7 of “With a virtual machine,” without running them, and write down which Linux command corresponds to each change you made in the copy.

**To pick up again:** save each prediction with its result, and whether it was observed or calculated.

## 5. The optician’s report (35 min)

**No help**, without running `red.py` and without opening `redes/optica.txt` until the end. Fictional case.

An optician’s has four machines on a four-port switch:

| Machine | IP address |
| --- | --- |
| `mostrador`, the front desk | `10.60.5.20` |
| `taller`, the machine that cuts lenses | `10.60.5.30` |
| `respaldo`, the backup machine | `10.60.5.40` |
| `router` | `10.60.5.1` |

The plan says the network is `10.60.5.0/24`. The prescription server, `10.80.1.7`, is at another branch, behind the router. Since today, `mostrador` can’t open the prescriptions. The lens machine does get its jobs.

Someone captured on `respaldo` from 10:00. **`red.py` put this capture together**, with the time in seconds since then. `->` separates who sends the frame and who it goes to:

```text
   0 s  mostrador -> todos  ARP: ¿quién tiene 10.60.5.30? Contestale a 10.60.5.20
 420 s  mostrador -> taller  IP: de 10.60.5.20 a 10.60.5.30
 430 s  mostrador -> todos  ARP: ¿quién tiene 10.80.1.7? Contestale a 10.60.5.20
 440 s  respaldo -> todos  ARP: ¿quién tiene 10.60.5.1? Contestale a 10.60.5.40
 440 s  router -> respaldo  ARP: 10.60.5.1 soy yo, router
 440 s  respaldo -> router  IP: de 10.60.5.40 a 10.80.1.7
 440 s  router -> respaldo  IP: de 10.80.1.7 a 10.60.5.40
```

With that, they wrote this report:

> 1. At 10:00 `mostrador` asked about the lens machine and there was no reply. The lens machine was still off.
> 2. At 10:07 we got a frame that was for the lens machine. The switch is failing: it has to be replaced.
> 3. Ten seconds later, `mostrador` asked about the prescription server and no one replied. The server was off.
> 4. At 440 seconds the server replied to `respaldo`. Clearly someone turned it on in between. There’s nothing to fix.

Hand in:

- a verdict on each point: what the evidence supports and what it doesn’t;
- which line of the capture shows the fault, and why that line shouldn’t exist;
- what you would check on `mostrador`, what value you expect to find and what you would change;
- which frames you expect to see from `respaldo` after the repair, when `mostrador` asks for the prescriptions again;
- what would make you throw your explanation away;
- what you can’t know from this capture.

Only then open `redes/optica.txt` and run `python3 red.py seguir redes/optica.txt`. Make your change in a copy and run it again. If it doesn’t match what you expected, find which table or which decision you read wrong before touching anything else.

**To pick up again:** save your verdict before opening the solution.

> **Source:** the rules in part 1, from §§3.2.1 and 3.3.6 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/ethernet.html), by Larry Peterson and Bruce Davie. The lab commands, from [ip-netns(8)](https://manpages.debian.org/trixie/iproute2/ip-netns.8.en.html), [veth(4)](https://man7.org/linux/man-pages/man4/veth.4.html), [ip-link(8)](https://man7.org/linux/man-pages/man8/ip-link.8.html), [bridge(8)](https://man7.org/linux/man-pages/man8/bridge.8.html), [ip-neighbour(8)](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html) and [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html). All of that is only linked. The cases, the tables and the program are our own.
