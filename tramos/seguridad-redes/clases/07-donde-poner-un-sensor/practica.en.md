---
original: 28763a0b97b5
---
# Four captures and six questions

The practice adds up to 170 minutes in six parts. You can stop at the end of any of them: the note “To pick up later” says what to keep. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README, the manuals and the linked pages. It’s for looking up how something is used, not for getting the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**Choose a route** and write it down:

- **With Linux or macOS:** you need Bash and Python 3.9 or later. Nothing else gets installed. On Windows, a virtual machine with Linux or WSL, the Linux that installs inside Windows, will do.
- **Without that:** you do the same work on paper with the saved outputs at the end, and compare with the solution. Next to each result write “read”, not “run”.

All the data is made up. The programs read files: none of them captures traffic or looks at your network, and nothing uses the network after you download the lab.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## The network in this case

Fictional case. A salt works bags salt and ships it out in trucks. It has an office, and the head office is in another city.

```text
 oficina 10.7.1.0/24                    router r1                        internet
 +-----------+                    +--------------------+
 | despacho  |--+                 |                    |---- 192.0.2.80
 | 10.7.1.11 |  |                 | wg0   10.7.9.2     |
 +-----------+  |   +--------+    |  (to the tunnel)   |
 | balanza   |--+---| switch |----| lan0         wan0  |==== 198.51.100.40
 | 10.7.1.20 |  |   +--------+    |  10.7.1.1          |     head office:
 +-----------+  |                 |        203.0.113.9 |     romaneo 10.7.50.10
 | agente    |--+                 +--------------------+     and other servers
 | 10.7.1.30 |
 +-----------+
```

- `despacho` (dispatch) puts the loads together. `balanza` (the scale) weighs the bags and sends it each weight over UDP. On `agente`, an AI agent reads the orders.
- `romaneo` is the head office server that keeps the weight of each load. Only the office hosts talk to it; `r1`, on its own, doesn’t.
- What goes to the head office leaves through a WireGuard tunnel. Before entering the tunnel, `r1` replaces the source address with its own, `10.7.9.2`. The rest goes straight out to the internet, as `203.0.113.9`.
- The office is three hours behind UTC. `r1` gets its time over NTP. `despacho` doesn’t.

There are four sensors on trial. The three on the router use the same clock:

| Capture | Where it was taken |
| --- | --- |
| `equipo` (host) | On `despacho` |
| `antes` (before) | On `r1`, interface `lan0`: before NAT |
| `despues` (after) | On `r1`, interface `wg0`: after NAT, before the tunnel encrypts |
| `tunel` (tunnel) | On `r1`, interface `wan0`: the outside cable |

## 1. What the guide says (25 min)

1. Open NIST’s [SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), in English, and read §4.2.2, “Network Architectures and Sensor Locations”: pages 4-4 to 4-7, which are 38 to 41 in the PDF viewer. It’s from 2007: look for the ideas, not the products. An *IDPS* is a system that detects intrusions and can stop them.
2. Answer in your own words and copy the short phrase you rely on:
   - What does a passive sensor receive?
   - Why might a *spanning port* not see all the traffic? Find two reasons.
   - What does installing a *network tap* cost that a *spanning port* doesn’t?
   - What can happen if two sensors each see part of the same event?
   - According to the last paragraph, when does each mode make sense?
3. At the salt works, where would the guide put the first sensor? Which phrase makes you think so?

If the PDF doesn’t open, try from the [publication’s page](https://csrc.nist.gov/pubs/sp/800/94/final). If that doesn’t work either, answer with reading 1 and note that it wasn’t checked against the guide.

**To pick up later:** keep your answers.

## 2. The same connection, four times (30 min)

1. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**. If you downloaded the ZIP, the first folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/seguridad-redes/labs/07-donde-poner-un-sensor
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar.sh` creates `trabajo/`, where you’ll write. The programs’ messages are in Spanish; the lab’s README in English explains them.
2. Look at the capture taken on `despacho`:

   ```sh
   python3 sensor.py mostrar capturas/equipo.pcap
   ```

   There’s one line per packet. `hora` is the time the sensor wrote down, in UTC; `origen` is the source and `destino`, the destination. `bytes` is the size of the whole IP packet.
3. One connection goes from `despacho` to `romaneo`, port 8443. **Predict**, for its first packet, which source and which destination you’ll see in `antes`, in `despues` and in `tunel`. Write it down before looking.
4. Check it:

   ```sh
   python3 sensor.py mostrar capturas/antes.pcap
   python3 sensor.py mostrar capturas/despues.pcap
   python3 sensor.py mostrar capturas/tunel.pcap
   ```

5. Make a table with that first packet at the four places: line number, time, source, destination and bytes. What changes from one place to another? One of the times doesn’t add up: write it down, it gets solved in part 4.
6. In `tunel`, that packet measures 124 bytes and in `despues`, 60. Where do the extra ones come from? With `tunel` alone, what can you say about what happened at 14:05:58? And with `despues`?

**If you have `tcpdump`** (it comes with macOS; on Linux it may be missing, and there’s no need to install it), you can open the same captures. Reading a file doesn’t ask for `sudo`. `TZ=UTC` shows the times in UTC, `-nn` leaves the numbers without translating them into names and `-r` reads a file instead of watching the network:

```sh
TZ=UTC tcpdump -nn -r capturas/despues.pcap
```

Without Linux or macOS: **outputs A**.

**To pick up later:** keep your prediction and the table.

## 3. Six questions and two sensors (35 min)

The salt works can maintain **two** of the four sensors. This is what it wants to be able to answer:

| | Question | Data needed |
| --- | --- | --- |
| 1 | Did `romaneo` reject any connection from the office? | An `RST` coming from `romaneo` |
| 2 | Which internet addresses talked to port 22 on `r1`? | The source of each one |
| 3 | Which office host talked to `192.0.2.80`? | The host’s address |
| 4 | Did the weights from `balanza` reach `despacho`? | The packets between the two |
| 5 | When was the last time the office talked to `romaneo`? | The time of the last packet, from any host |
| 6 | Which internet address do the tunnel’s packets come from? | The source, on the outside |

Port 22 is SSH’s, which is used to administer a host remotely.

1. For each question, write down which places answer it. Remember the two conditions: that **all** the packets needed pass through, whatever the answer turns out to be, and that the data can be **read**. Back each “yes” with a packet number.
2. What would someone who looks only at `equipo` answer to question 5? What would warn them that it’s wrong?
3. Write the six possible pairs and how many questions each one answers. Which do you choose? What was left unanswered?
4. Copy it into `trabajo/respuestas.txt`, in the section for part 3 (`Parte 3`), and check. After each question’s number go the places, or `nobody` if none answers it; after `par`, the two you choose; after `quedan`, the questions left unanswered:

   ```sh
   nano trabajo/respuestas.txt
   bash check.sh lugares
   ```

   In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. The program says what to review, not the answer.
5. **What none of them sees.** Write down an exchange between two hosts on this network that wouldn’t appear in any of the four captures. What would you put in place to see it, and what would it cost?
6. Invent a seventh question that’s answered only from `despues`.

Without Linux or macOS: do points 1 to 3, 5 and 6 with **outputs A**.

**To pick up later:** keep the table of places, the pairs and your blind spots. This is a good place to stop.

## 4. The time and what’s missing (35 min)

1. **The clock.** Find in `equipo` and in `antes` the packet that opens the connection to `romaneo`. How many seconds are there between the two times? Which of the two clocks is wrong and how do you know? Repeat the calculation with the last packet of that connection: does it come out the same? Write after `corregir` how much has to be added to or subtracted from `equipo`, with its sign.
2. With the time corrected, what happened first: the first weight from `balanza` or the attempt by `agente` on port 5432 of `romaneo`? What would you have said without correcting?
3. **The lost ones.** Look at the counters each sensor left when it finished, in `tcpdump`’s format:

   ```sh
   cat contadores/antes.txt
   cat contadores/equipo.txt
   ```

   How many packets did `antes` lose? **Predict** in which connection.
4. Find them. Compare the connection to `romaneo` in `equipo` and in `antes`, and write after `faltan` the numbers from **`equipo`** that aren’t in `antes`. A warning: in `equipo` there are three packets that aren’t in `antes` either and weren’t lost. Why?
5. Check both things:

   ```sh
   bash check.sh reloj
   ```

6. If one of the lost ones had been the `RST` from `romaneo`, what would you have answered to question 1 looking only at `antes`? What would have made you doubt?
7. **A timeline.** `trabajo/eventos.txt` has six events from another day, written down by four hosts. At the top is the same packet seen by `r1` and by `despacho`: the clock on `despacho` is no longer off by the same amount as in the captures, so work out the difference again. `r1` and `romaneo` have the right time. So does `balanza`, but it writes the office’s local time without saying so. In `respuestas.txt`, write the UTC time of each event after its letter, and the six letters in order after `orden`. Then run:

   ```sh
   cat trabajo/eventos.txt
   bash check.sh eventos
   ```

Without Linux or macOS: **outputs A** for the captures, **outputs B** for the counters and **outputs C** for the events, which are those of round 7.

**To pick up later:** keep the correction, the lost packets and the round number, which is in `trabajo/numero.txt`.

## 5. What gets kept (20 min)

With the pair you chose, write the plan in `trabajo/guardar.txt`. The sizes are made up:

| Per day | Flows (`flujos`) | Headers (`cabeceras`) | Content (`contenido`) |
| --- | --- | --- | --- |
| `antes` | 0.02 GB | 1.5 GB | 25 GB |
| `tunel` | 0.03 GB | 1.6 GB | 25 GB |

The rules of the case:

- The disk holds 30 GB.
- Question 1 is asked to fix a fault from the week: 7 days. Question 5, to review the month: 30 days. Questions 2, 3 and 6, to reconstruct an incident: 180 days.
- You keep the smallest record that answers the question. Flows have addresses, ports, protocol, times, packets and bytes, without flags.
- No record is kept for more days than the question that justifies it asks for.
- Each line says which role reads it.

A line is written like this, with an example from another network. It says: keep (`guarda`), at the place `pasillo`, flows for 15 days for (`para`) questions 8 and 9, and reception reads them (`lee`):

```text
guarda pasillo flujos 15 para 8,9 lee recepcion
```

You can also write it as `keep pasillo flows 15 for 8,9 read by reception`.

1. **Predict** how many GB your plan will take up. Do the sum.
2. Write the lines and run `bash check.sh guardar`.
3. What would happen to the disk if you kept everything in headers? And what would you gain by keeping the content from `tunel`?
4. Choose who reads each record and write why. Then write a use of that same data that should **not** be allowed at the salt works.
5. Write down which question is left out of the plan and what you’d say to whoever needs it.

Without Linux or macOS: do the sum by hand and go through the rules one by one.

**To pick up later:** keep the plan and the sum.

## 6. The map library (25 min)

Both routes do this part the same way, on paper and with **no help**. Fictional case.

A map library digitizes old maps. A router `r` joins three parts: `salas` (`10.4.1.0/24`), the reading rooms, with `escaner`, `consulta` and an `agente`; `deposito` (`10.4.2.0/24`), the storeroom, with the server `planos`, which holds the maps, and `copias`, which holds the backups; and the internet, where the router goes out with the address `203.0.113.30`. The office is three hours behind UTC. The data was written for the class; it isn’t the output of a program.

**A.** The only sensor, `borde`, is on `r`, on the outside cable. The clock on `r` gets its time over NTP. On 20 November it wrote down: from 02:10:05 to 02:24:40 UTC, ten TLS (encrypted) connections from `203.0.113.30` to `198.51.100.90`, port 443, with 1.1 GB uploaded. Its lost-packet counter reads 0.

**B.** The filter on `r` writes down each new connection that crosses from `salas` to `deposito`: at 02:05:10 UTC, `agente` opened one to `planos`. It wrote down no other between 02:00 and 02:30.

**C.** The log on `planos`, with no time zone: “23:08:40 new connection from 10.4.1.30” and “23:09:10 to 23:12:00 900 maps read by 10.4.1.30”. `10.4.1.30` is `agente`. `planos` accepted that single connection all night.

This is the report you’re handed:

1. “The 1.1 GB were sent by `agente`.”
2. “The reading of the maps ended before the upload to the internet began.”
3. “The counter at 0 proves that there was no traffic that night that the sensor didn’t see.”
4. “Nobody touched `copias`: there’s no record that names it.”
5. “We need to buy disk and keep a year of content at `borde`. If we’d had it, we’d know which maps left.”
6. “To know which host in `salas` talks to the internet, what’s needed is another place, not more disk.”

Hand in:

- a verdict on each point: it holds, it’s wrong or evidence is missing, and with which piece of data (it’s wrong if a piece of data contradicts it; evidence is missing if no data settles it);
- a timeline in UTC with the connection, the reading and the upload, and the calculation you used to correct the clock;
- where you’d put a second sensor, which record you’d keep there, for how long, what for and who would read it;
- what would still go unseen with your two sensors.

**To pick up later:** keep your verdict before opening the solution.

## Saved outputs

These are outputs from this lab, run by its `probar.sh` on 23 December 2026. The captures and the counters are always the same, so on your machine they have to come out equal. The data is made up.

**Outputs A.** `python3 sensor.py mostrar capturas/equipo.pcap`:

```text
 n  hora          origen                 destino                prot  flags    bytes
 1  14:07:18.600  10.7.1.20:6100         10.7.1.11:6100         udp   -           48
 2  14:07:21.400  10.7.1.11:51244        10.7.50.10:8443        tcp   SYN         60
 3  14:07:21.419  10.7.50.10:8443        10.7.1.11:51244        tcp   SYN+ACK     60
 4  14:07:21.420  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK         52
 5  14:07:21.424  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK        362
 6  14:07:21.443  10.7.50.10:8443        10.7.1.11:51244        tcp   ACK         52
 7  14:07:21.461  10.7.50.10:8443        10.7.1.11:51244        tcp   ACK       1252
 8  14:07:21.462  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK         52
 9  14:07:21.464  10.7.50.10:8443        10.7.1.11:51244        tcp   ACK        912
10  14:07:21.465  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK         52
11  14:07:23.710  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK        147
12  14:07:23.732  10.7.50.10:8443        10.7.1.11:51244        tcp   ACK         92
13  14:07:23.734  10.7.1.11:51244        10.7.50.10:8443        tcp   FIN+ACK     52
14  14:07:23.753  10.7.50.10:8443        10.7.1.11:51244        tcp   FIN+ACK     52
15  14:07:23.754  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK         52
16  14:07:48.600  10.7.1.20:6100         10.7.1.11:6100         udp   -           48
17  14:08:18.600  10.7.1.20:6100         10.7.1.11:6100         udp   -           48
```

`python3 sensor.py mostrar capturas/antes.pcap`:

```text
 n  hora          origen                 destino                prot  flags    bytes
 1  14:05:04.000  10.7.1.11:51244        10.7.50.10:8443        tcp   SYN         60
 2  14:05:04.019  10.7.50.10:8443        10.7.1.11:51244        tcp   SYN+ACK     60
 3  14:05:04.020  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK         52
 4  14:05:04.024  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK        362
 5  14:05:04.043  10.7.50.10:8443        10.7.1.11:51244        tcp   ACK         52
 6  14:05:04.062  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK         52
 7  14:05:04.065  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK         52
 8  14:05:06.310  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK        147
 9  14:05:06.334  10.7.1.11:51244        10.7.50.10:8443        tcp   FIN+ACK     52
10  14:05:06.353  10.7.50.10:8443        10.7.1.11:51244        tcp   FIN+ACK     52
11  14:05:06.354  10.7.1.11:51244        10.7.50.10:8443        tcp   ACK         52
12  14:05:40.000  10.7.1.30:44310        192.0.2.80:443         tcp   SYN         60
13  14:05:40.031  192.0.2.80:443         10.7.1.30:44310        tcp   SYN+ACK     60
14  14:05:40.032  10.7.1.30:44310        192.0.2.80:443         tcp   ACK         52
15  14:05:40.036  10.7.1.30:44310        192.0.2.80:443         tcp   ACK        569
16  14:05:40.069  192.0.2.80:443         10.7.1.30:44310        tcp   ACK       1352
17  14:05:40.070  10.7.1.30:44310        192.0.2.80:443         tcp   ACK         52
18  14:05:40.110  10.7.1.30:44310        192.0.2.80:443         tcp   ACK        232
19  14:05:40.142  192.0.2.80:443         10.7.1.30:44310        tcp   FIN+ACK     52
20  14:05:40.143  10.7.1.30:44310        192.0.2.80:443         tcp   FIN+ACK     52
21  14:05:40.174  192.0.2.80:443         10.7.1.30:44310        tcp   ACK         52
22  14:05:58.000  10.7.1.30:51877        10.7.50.10:5432        tcp   SYN         60
23  14:05:58.019  10.7.50.10:5432        10.7.1.30:51877        tcp   RST+ACK     40
```

`python3 sensor.py mostrar capturas/despues.pcap`:

```text
 n  hora          origen                 destino                prot  flags    bytes
 1  14:05:04.000  10.7.9.2:51244         10.7.50.10:8443        tcp   SYN         60
 2  14:05:04.019  10.7.50.10:8443        10.7.9.2:51244         tcp   SYN+ACK     60
 3  14:05:04.020  10.7.9.2:51244         10.7.50.10:8443        tcp   ACK         52
 4  14:05:04.024  10.7.9.2:51244         10.7.50.10:8443        tcp   ACK        362
 5  14:05:04.043  10.7.50.10:8443        10.7.9.2:51244         tcp   ACK         52
 6  14:05:04.061  10.7.50.10:8443        10.7.9.2:51244         tcp   ACK       1252
 7  14:05:04.062  10.7.9.2:51244         10.7.50.10:8443        tcp   ACK         52
 8  14:05:04.064  10.7.50.10:8443        10.7.9.2:51244         tcp   ACK        912
 9  14:05:04.065  10.7.9.2:51244         10.7.50.10:8443        tcp   ACK         52
10  14:05:06.310  10.7.9.2:51244         10.7.50.10:8443        tcp   ACK        147
11  14:05:06.332  10.7.50.10:8443        10.7.9.2:51244         tcp   ACK         92
12  14:05:06.334  10.7.9.2:51244         10.7.50.10:8443        tcp   FIN+ACK     52
13  14:05:06.353  10.7.50.10:8443        10.7.9.2:51244         tcp   FIN+ACK     52
14  14:05:06.354  10.7.9.2:51244         10.7.50.10:8443        tcp   ACK         52
15  14:05:58.000  10.7.9.2:51877         10.7.50.10:5432        tcp   SYN         60
16  14:05:58.019  10.7.50.10:5432        10.7.9.2:51877         tcp   RST+ACK     40
```

`python3 sensor.py mostrar capturas/tunel.pcap`:

```text
 n  hora          origen                 destino                prot  flags    bytes
 1  14:05:04.000  203.0.113.9:51820      198.51.100.40:51820    udp   -          124
 2  14:05:04.019  198.51.100.40:51820    203.0.113.9:51820      udp   -          124
 3  14:05:04.020  203.0.113.9:51820      198.51.100.40:51820    udp   -          124
 4  14:05:04.024  203.0.113.9:51820      198.51.100.40:51820    udp   -          428
 5  14:05:04.043  198.51.100.40:51820    203.0.113.9:51820      udp   -          124
 6  14:05:04.061  198.51.100.40:51820    203.0.113.9:51820      udp   -         1324
 7  14:05:04.062  203.0.113.9:51820      198.51.100.40:51820    udp   -          124
 8  14:05:04.064  198.51.100.40:51820    203.0.113.9:51820      udp   -          972
 9  14:05:04.065  203.0.113.9:51820      198.51.100.40:51820    udp   -          124
10  14:05:06.310  203.0.113.9:51820      198.51.100.40:51820    udp   -          220
11  14:05:06.332  198.51.100.40:51820    203.0.113.9:51820      udp   -          156
12  14:05:06.334  203.0.113.9:51820      198.51.100.40:51820    udp   -          124
13  14:05:06.353  198.51.100.40:51820    203.0.113.9:51820      udp   -          124
14  14:05:06.354  203.0.113.9:51820      198.51.100.40:51820    udp   -          124
15  14:05:20.400  192.0.2.201:40222      203.0.113.9:22         tcp   SYN         60
16  14:05:21.400  192.0.2.201:40222      203.0.113.9:22         tcp   SYN         60
17  14:05:23.400  192.0.2.201:40222      203.0.113.9:22         tcp   SYN         60
18  14:05:40.000  203.0.113.9:44310      192.0.2.80:443         tcp   SYN         60
19  14:05:40.031  192.0.2.80:443         203.0.113.9:44310      tcp   SYN+ACK     60
20  14:05:40.032  203.0.113.9:44310      192.0.2.80:443         tcp   ACK         52
21  14:05:40.036  203.0.113.9:44310      192.0.2.80:443         tcp   ACK        569
22  14:05:40.069  192.0.2.80:443         203.0.113.9:44310      tcp   ACK       1352
23  14:05:40.070  203.0.113.9:44310      192.0.2.80:443         tcp   ACK         52
24  14:05:40.110  203.0.113.9:44310      192.0.2.80:443         tcp   ACK        232
25  14:05:40.142  192.0.2.80:443         203.0.113.9:44310      tcp   FIN+ACK     52
26  14:05:40.143  203.0.113.9:44310      192.0.2.80:443         tcp   FIN+ACK     52
27  14:05:40.174  192.0.2.80:443         203.0.113.9:44310      tcp   ACK         52
28  14:05:58.000  203.0.113.9:51820      198.51.100.40:51820    udp   -          124
29  14:05:58.019  198.51.100.40:51820    203.0.113.9:51820      udp   -          108
30  14:06:12.700  198.51.100.150:58810   203.0.113.9:22         tcp   SYN         60
31  14:06:13.700  198.51.100.150:58810   203.0.113.9:22         tcp   SYN         60
```

**Outputs B.** The counters for `equipo`:

```text
17 packets captured
17 packets received by filter
0 packets dropped by kernel
```

Those for `antes`:

```text
23 packets captured
26 packets received by filter
3 packets dropped by kernel
```

Those for `despues`:

```text
16 packets captured
16 packets received by filter
0 packets dropped by kernel
```

Those for `tunel`:

```text
31 packets captured
31 packets received by filter
0 packets dropped by kernel
```

**Outputs C.** The events of round 7, which is built with `bash preparar.sh 7`. The comments say: round 7, made-up events from another day; the same `SYN`, written down by two sensors; and then the six events, shuffled, with the letter, who wrote it down, the time as they wrote it and what they saw. `pesada` is a weighing:

```text
# Ronda 7. Eventos inventados de otro día. El mismo SYN, anotado por dos sensores:
r1        2026-11-19T14:22:30Z
despacho  2026-11-19T14:24:27Z
# Los seis eventos, desordenados: letra, quién lo anotó, la hora como la escribió y qué vio
a  despacho  2026-11-19T14:26:12Z       10.7.1.20 > 10.7.1.11:6100 udp
b  despacho  2026-11-19T14:26:26Z       10.7.1.20 > 10.7.1.11:6100 udp
c  balanza   2026-11-19 11:26:13        pesada 412
d  romaneo   2026-11-19T11:25:08-03:00  10.7.9.2 > 10.7.50.10:8443 POST /romaneos
e  r1        2026-11-19T14:25:46Z       10.7.1.30 > 192.0.2.80:443 SYN
f  r1        2026-11-19T14:23:05Z       10.7.1.30 > 192.0.2.80:443 SYN
```
