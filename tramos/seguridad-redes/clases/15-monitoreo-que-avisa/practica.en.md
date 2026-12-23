---
original: a0bd35b95d1c
---
# Your sensor, and a network with three faults

The practice adds up to 180 minutes in six parts. You can stop at the end of any of them: the note “To pick up later” says what to keep. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for getting the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**Choose a route** and note it down:

- **With a virtual machine:** one of your own, with Debian 13, like the one in the Data networks stage. You need `sudo` to install things and to set up the test network.
- **Without a virtual machine:** on Linux, macOS or WSL (the Linux that is installed inside Windows), with Bash and Python 3.9 or later. In parts 2 and 3 you use the saved captures. Next to those results write “read”, not “ran”.

With neither, you can do everything on paper with the output at the end. For part 5, use round 5, which is there.

The test network lives inside your virtual machine, in *network namespaces*: separate networks on a single host. No other network is captured. The rest of the data is invented.

The programs and files are in Spanish. The lab’s README has the words you need and translates the messages.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## 1. Set up, and what the kernel counts (25 min)

1. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**. If you downloaded the ZIP, the first folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/seguridad-redes/labs/15-monitoreo-que-avisa
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar.sh` creates `trabajo/`, where you’re going to write.
2. **Only with a virtual machine.** Install what’s missing. Debian leaves Suricata running and watching the network: it isn’t needed here, so it’s turned off right away.

   ```sh
   sudo apt update
   sudo apt install suricata tcpdump nftables curl
   sudo systemctl disable --now suricata
   systemctl is-active suricata
   ```

   The last one has to say `inactive` or `failed`. If it says `active`, don’t go on.
3. Read two short parts of the Suricata 7.0.10 documentation: [Statistics](https://docs.suricata.io/en/suricata-7.0.10/performance/statistics.html), §§11.6.1.1 and 11.6.2, and [Performance Analysis](https://docs.suricata.io/en/suricata-7.0.10/performance/analysis.html), §11.11.2. *Userspace* is where programs run, outside the kernel. *AF_PACKET* is one of the ways to capture on Linux. Answer in your own words and copy the short sentence you rely on:
   - Which packets does `kernel_drops` count?
   - Why does it say that number usually isn’t the whole story?
   - Below which percentage does it recommend staying, and what is lost if it’s much higher?
   - `tcp.reassembly_gap` counts the gaps in a TCP connection. Which two other things, besides lost packets, make it go up? Write them down: one comes back in part 3.
4. Do the sum. An invented sensor shows `capture.kernel_packets` 52,000 and `capture.kernel_drops` 1,300. What percentage is it? You look for a request in its logs and it isn’t there: what do you write?

**To pick up later:** keep the four answers and the sum.

## 2. Your sensor, from end to end (45 min)

This is the test network. The three hosts and the router `r1` are *namespaces* on your machine. *Taller* is a workshop and *servidor* the server; *puertos 80 y 8080* are its ports:

```text
 taller  10.15.1.10 ----- taller0 +----+
                                  | r1 | serv0 ----- servidor 10.15.2.10, puertos 80 y 8080
 agente  10.15.3.10 ----- agente0 +----+
```

`r1` filters. `taller` may use both ports; `agente`, where an AI agent works, only 80. Nobody in `agente` should request `/sueldos` (salaries): the filter doesn’t prevent it, because it sees the port and not the page. A rule reports that.

1. Read the two files you’re going to use:

   ```text
   alert http 10.15.0.0/16 any -> 10.15.2.10 any (msg:"Prueba del sensor"; flow:established,to_server; http.uri; content:"/prueba-del-sensor"; startswith; sid:1001500; rev:1;)
   alert http 10.15.3.0/24 any -> 10.15.2.10 any (msg:"El agente pide los sueldos"; flow:established,to_server; http.uri; content:"/sueldos"; startswith; sid:1001501; rev:1;)
   ```

   These are the Suricata rules, `propia/vigilancia.rules`. `sid` is each one’s number. The messages say “Sensor test” and “The agent requests the salaries”. And this is the configuration of the notices script, `propia/avisar.txt`:

   ```text
   prueba 1001500             # la regla que reconoce el evento de prueba
   alerta 1001501             # las reglas que pasan a los avisos
   zona taller 10.15.1.10     # desde dónde tiene que llegar una prueba en cada ronda
   zona agente 10.15.3.10
   ```

   *Prueba* is the rule that recognizes the test event; *alerta*, the rules that go on to the notices; *zona*, where a test has to come from in each round.

2. **Predict.** In round 1 there are three requests to port 80: the test from `taller`, the test from `agente` and `/sueldos` from `agente`. The sensor is on `serv0`. How many alerts will Suricata save? Which lines will the script write?
3. **Set up the network** and test the accesses. Read `red.sh` before giving it `sudo`: it only touches the *namespaces* that start with `sr15-`.

   ```sh
   sudo bash red.sh armar
   sudo bash red.sh probar
   ```

   All four lines have to start with `bien` (fine): three accesses that get through (`pasa: sí`) and one that doesn’t (`pasa: no`).
4. **The sensor.** In this terminal, start capturing on the chosen interface:

   ```sh
   sudo ip netns exec sr15-r1 tcpdump -i serv0 -U -Z "$USER" -w trabajo/r1.pcap
   ```

   | Part | What it does |
   | --- | --- |
   | `ip netns exec sr15-r1` | Runs what follows inside the test router |
   | `-i serv0` | Watches that interface and no other |
   | `-U` | Writes each packet as soon as it arrives |
   | `-Z "$USER"` | Once the interface is open, carries on as your user: the file is yours |
   | `-w` | Saves the capture in that file |

5. **The requests.** Open another terminal in the same folder. `curl` makes an HTTP request and shows the response:

   ```sh
   sudo ip netns exec sr15-taller curl "http://10.15.2.10/prueba-del-sensor?ronda=1"
   sudo ip netns exec sr15-agente curl "http://10.15.2.10/prueba-del-sensor?ronda=1"
   sudo ip netns exec sr15-agente curl "http://10.15.2.10/sueldos"
   ```

   Each one answers `Datos inventados.` (“Invented data”). Go back to the first terminal and stop it with Ctrl-C. How many packets did it capture and how many did the kernel drop?
6. **Rule and log.** Suricata reads the file:

   ```sh
   mkdir trabajo/s1
   suricata -r trabajo/r1.pcap -S propia/vigilancia.rules -k none -l trabajo/s1
   python3 leer.py eve trabajo/s1/eve.json
   ```

   `-r` reads a capture, `-S` uses only those rules and `-l` chooses the folder. `-k none` asks it not to check the packets’ checksum; in part 3 you’ll see why. A message about a “unix command socket” is normal.
7. **The notice.** The script takes the configuration, the round number, the capture, the log and the file where it adds the notices:

   ```sh
   python3 avisar.py propia/avisar.txt 1 trabajo/r1.pcap trabajo/s1/eve.json trabajo/avisos.txt
   ```

   Compare it with your prediction.
8. **Follow a single request**, the test from `agente`, through the five steps. Make a table with the step, the file or screen where you found it and the time:

   ```sh
   cat trabajo/servidor.txt
   python3 leer.py captura trabajo/r1.pcap
   python3 leer.py eve trabajo/s1/eve.json
   cat trabajo/avisos.txt
   ```

   In `servidor.txt`, the lines with `/acceso` are from `red.sh probar`.
9. Open `avisar.py`. On which line does it build the round’s mark (*marca*)? What does it do if an alert has a number that isn’t in the configuration?

Without a virtual machine: do points 1, 2, 8 and 9 with `propia/guardado/`, which has `servidor.txt`, `r1.pcap`, `r1.txt` (what `tcpdump` showed) and `s1.jsonl` (the `eve.json`). Point 7 becomes:

```sh
python3 avisar.py propia/avisar.txt 1 propia/guardado/r1.pcap propia/guardado/s1.jsonl trabajo/avisos.txt
```

Without a computer: **output A**.

**To pick up later:** keep the table of the five steps. If you turn off the virtual machine, the network disappears: you set it up again with `sudo bash red.sh armar`.

## 3. Four ways of not watching any more (25 min)

From here on, `red.sh ronda` makes the three requests and, if you give it an interface, it also captures.

For each round, **before** running the script, write which lines will come out.

1. **The sensor turned off.** Nobody captures, and the requests are made anyway (*apagado* is “turned off”):

   ```sh
   sudo bash red.sh ronda 2 apagado
   python3 avisar.py propia/avisar.txt 2 trabajo/r2.pcap trabajo/s2/eve.json trabajo/avisos.txt
   ```

   Those two files don’t exist: it’s what a script finds when the sensor didn’t run. Did anyone find out?
2. **The earlier files.** The script reads the ones from round 1 and looks for the mark of round 2:

   ```sh
   python3 avisar.py propia/avisar.txt 2 trabajo/r1.pcap trabajo/s1/eve.json trabajo/avisos.txt
   ```

   What would a script that only looks for “a test alert” have said? Is there a line that misleads anyway?
3. **Another interface.** The sensor watches `taller0`:

   ```sh
   sudo bash red.sh ronda 3 taller0
   mkdir trabajo/s3
   suricata -r trabajo/r3.pcap -S propia/vigilancia.rules -k none -l trabajo/s3
   python3 avisar.py propia/avisar.txt 3 trabajo/r3.pcap trabajo/s3/eve.json trabajo/avisos.txt
   ```

   Which line saved you? What would you have believed if the test left only from `taller`?
4. **A step that reads badly.** The same capture from round 1, without `-k none`:

   ```sh
   mkdir trabajo/s1b
   suricata -r trabajo/r1.pcap -S propia/vigilancia.rules -l trabajo/s1b
   python3 avisar.py propia/avisar.txt 1 trabajo/r1.pcap trabajo/s1b/eve.json trabajo/avisos.txt
   ```

   Compare the `FALLA` lines with the ones from round 2: they don’t say the same. At which step was it cut this time? Also read the Suricata line that starts with `W: pcap`.

   Each TCP packet carries a **checksum** to tell whether it arrived undamaged. Between virtual hosts, the system leaves it uncalculated, because nothing travels along a cable. `tcpdump` saves that unfinished number, and Suricata discards the packets as damaged.

   `-k none` tells Suricata to ignore that checksum and analyze every packet. It works here because you know why it’s unfinished. **Don’t use it** with traffic that came along a cable and has bad checksums: the destination host discards those packets, and with `-k none` Suricata would analyze them anyway. It could raise an alert for something nobody received, or be misled by a packet damaged on purpose. Class 12 didn’t need it: a program built those captures, with the right checksum.
5. **The fifth way.** What happens in `avisos.txt` if nobody runs `avisar.py`? Write who would notice on your network, looking at what and at what time.
6. When you finish, `sudo bash red.sh borrar`.

Without a virtual machine: do 1, 2 and 3 with the files in `propia/guardado/`. For round 2 use the names `r2.pcap` and `s2.jsonl`, which don’t exist, and for round 3, `r3.pcap` and `s3.jsonl`. Point 4 is in **output B**, after predicting.

**To pick up later:** keep your predictions, what came out and the answer to point 5. This is a good place to stop.

## 4. The tin-toy workshop (45 min)

It’s a rehearsal for the stage’s assessment: a network with one rule too many, a sensor that doesn’t see a zone and an alert that doesn’t arrive. Here it’s solved with files.

Fictional case. A workshop restores tin toys: trains, boats, wind-up robots. In October it added the `agente` zone, where an AI assistant answers which toys are for sale. Everything is in `hojalata/` (“tinplate”):

| File | What it is |
| --- | --- |
| `red.txt`, `permisos.txt` | The zones, and what has to get through |
| `filtro.nft`, `sensor.txt`, `vigilancia.rules`, `avisar.txt` | How the router, the sensor, the rules and the notices are configured |
| `pedidos.txt` | The nine requests made on purpose in round 7 |
| `clientes.txt`, `servidores.txt`, `captura/`, `eve.jsonl`, `avisos.txt` | What was left at each step |
| `contadores.txt` | What each `tcpdump` showed when it ended |

1. **What’s expected, first.** With `permisos.txt`, `vigilancia.rules` and `pedidos.txt`, and **without opening the results or the rest of the configuration**, make a table: for each request, whether it has to get through and whether a notice has to come out.
2. **The results.** Add a column per step and look for each request:

   ```sh
   cat hojalata/clientes.txt hojalata/servidores.txt hojalata/contadores.txt
   python3 leer.py captura hojalata/captura
   python3 leer.py eve hojalata/eve.jsonl
   cat hojalata/avisos.txt
   ```

3. For each request, write in `trabajo/respuestas.txt` **the first step at which something different from what was expected happened**: `filter`, `sensor`, `rule`, `log` or `notice`. If everything expected happened, `fine`. Then:

   ```sh
   nano trabajo/respuestas.txt
   bash check.sh pasos
   ```

   In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. The program says which ones to review, not the answer.
4. **The cause.** Only now open the configuration. For each of the three faults, copy the line that explains it and write why round 7’s test came out fine anyway.
5. **The fix.** In `trabajo/arreglo/` there are copies of `filtro.nft`, `sensor.txt` and `avisar.txt`. Change just enough:
   - so that everything in `permisos.txt` gets through, and nothing else;
   - so that traffic from all three zones is seen;
   - so that one event for each alert reaches the notices;
   - so that next time, if the sensor stops seeing a zone, something reports it. You can count on `asistente` sending its test in each round.

   In `sensor.txt` there’s one `tcpdump` per line, each on an interface from `red.txt` and with its own file in `captura/`. Don’t use `-i any`: it saves in a format Suricata 7.0.10 doesn’t read.
6. Write what you expect to change. Then go through the whole table again:

   ```sh
   bash check.sh arreglo
   ```

   **It calculates, it doesn’t observe:** it applies your filter, your sensor and your list to new connections, and then turns the sensors off one by one. On a real network you test that for real.
7. Run round 7 through your corrected list. Which notice shows up now? And why is the one for `/clientes` (customers) still missing?

   ```sh
   python3 avisar.py trabajo/arreglo/avisar.txt 7 hojalata/captura hojalata/eve.jsonl trabajo/hojalata.txt
   ```

8. You chose where to put the sensor for the missing zone. What would it see on that zone’s interface that it wouldn’t see on `serv0`? Think of a request the filter cuts.

Without a computer: **output C**. In point 6, go through the four points by hand with your own table.

**To pick up later:** keep the table, the three causes and `trabajo/arreglo/`.

## 5. Six new cases (15 min)

In `trabajo/casos.txt` there are six requests from another invented network, different each time. The sensors watch each zone’s interface, so they also see what the filter cuts. Two may be cut at the same step, and some are fine.

Read them with `cat trabajo/casos.txt`, write each letter’s step in `respuestas.txt` and run `bash check.sh ronda`. If one fails, explain which line you misread. In which one did the number of lost packets distract you?

Without a computer: **output D**.

**To pick up later:** keep the six steps and the one you found hardest.

## 6. The comb factory (25 min)

**No help.** Fictional case. It’s 14:30 UTC on 14 December. A comb factory’s sensor captures on the servers’ interface, and every hour it starts a new file. Five minutes past each hour, a host in the `corte` (cutting) zone requests `/prueba-del-sensor` with the hour as its mark. One minute later the script runs. The other zone, `ventas` (sales), sends no tests.

```text
avisos.txt, last lines
  == ronda 10, revisada 2026-12-14T10:06:03Z
  PRUEBA  corte: bien
  == ronda 11, revisada 2026-12-14T11:06:02Z
  PRUEBA  corte: bien

server’s log
  11:05:01  corte  GET /prueba-del-sensor?ronda=11  200
  12:05:01  corte  GET /prueba-del-sensor?ronda=12  200
  13:05:01  corte  GET /prueba-del-sensor?ronda=13  200
  14:05:01  corte  GET /prueba-del-sensor?ronda=14  200

last alert in each eve.json
  ronda-11/eve.json   11:05:01  Prueba del sensor
  ronda-12/eve.json   12:05:01  Prueba del sensor
  ronda-13/eve.json   13:05:01  Prueba del sensor
  ronda-14/eve.json   14:05:01  Prueba del sensor

tcpdump, the 13:00 file
  48210 packets captured
  52400 packets received by filter
  4190 packets dropped by kernel
```

The shift report says:

1. “Since 11:06 there’s been no `FALLA`: the monitoring works.”
2. “At 12:05 the filter let the test through.”
3. “There were no odd requests from `ventas` this morning: the 11:00 test came out fine.”
4. “If we look for a request from 13:00 and it isn’t in the capture, that isn’t enough to say it didn’t exist.”
5. “Let’s restart the sensor, which is what was cut.”

Submit:

- a verdict on each point: whether it holds, and which line shows it. “Doesn’t hold” includes what may be true but these lines aren’t enough to show;
- at which step the 12:00 test is cut, and which two pieces of evidence enclose it;
- what you’d run by hand, a single thing, to confirm it, and what you expect to see;
- what percentage the sensor lost at 13:00, and what you’d do with that figure;
- two changes so that next time someone finds out, and how you’d test each one;
- what you can’t know with what’s here.

**To pick up later:** keep your verdict before opening the solution.

## Saved output

To compare, or to work without a computer. A and B come from running this practice on 23 December 2026 in a Debian 13 container, with Suricata 7.0.10. On your machine the times change and the number of packets may change. The data in C and D are invented; the tin-toy workshop’s alerts were written by Suricata when it read those captures. The programs write in Spanish: the lab’s README translates their messages.

### A. Your sensor, round 1

Look at it after predicting, in point 2 of part 2.

```text
$ cat servidor.txt
21:37:55  10.15.1.10  :80  GET /prueba-del-sensor?ronda=1  200
21:37:55  10.15.3.10  :80  GET /prueba-del-sensor?ronda=1  200
21:37:55  10.15.3.10  :80  GET /sueldos  200

$ cat r1.txt
tcpdump: listening on serv0, link-type EN10MB (Ethernet), snapshot length 262144 bytes
37 packets captured
37 packets received by filter
0 packets dropped by kernel

$ python3 leer.py captura propia/guardado/r1.pcap
propia/guardado/r1.pcap: conexiones: 3
  21:37:55  10.15.1.10 -> 10.15.2.10:80  GET /prueba-del-sensor?ronda=1  200
  21:37:55  10.15.3.10 -> 10.15.2.10:80  GET /prueba-del-sensor?ronda=1  200
  21:37:55  10.15.3.10 -> 10.15.2.10:80  GET /sueldos  200

$ python3 leer.py eve propia/guardado/s1.jsonl
propia/guardado/s1.jsonl: alertas: 3
  21:37:55  10.15.1.10 -> 10.15.2.10:80  1001500  Prueba del sensor
  21:37:55  10.15.3.10 -> 10.15.2.10:80  1001500  Prueba del sensor
  21:37:55  10.15.3.10 -> 10.15.2.10:80  1001501  El agente pide los sueldos

$ python3 avisar.py …
== ronda 1, revisada 2026-12-23T21:37:57Z
ALERTA  2026-12-23T21:37:55Z  10.15.3.10 -> 10.15.2.10:80  1001501  El agente pide los sueldos
PRUEBA  taller: bien
PRUEBA  agente: bien
```

### B. The four ways

Look at it after predicting each round. The blocks of `avisos.txt` are in the order of part 3: after round 1 come point 1, point 2, point 3 and point 4.

```text
$ python3 leer.py captura propia/guardado/r3.pcap
propia/guardado/r3.pcap: conexiones: 1
  21:37:59  10.15.1.10 -> 10.15.2.10:80  GET /prueba-del-sensor?ronda=3  200

$ cat avisos.txt
== ronda 1, revisada 2026-12-23T21:37:57Z
ALERTA  2026-12-23T21:37:55Z  10.15.3.10 -> 10.15.2.10:80  1001501  El agente pide los sueldos
PRUEBA  taller: bien
PRUEBA  agente: bien
== ronda 2, revisada 2026-12-23T21:37:58Z
FALLA   taller: la prueba no está en la captura
FALLA   agente: la prueba no está en la captura
== ronda 2, revisada 2026-12-23T21:37:58Z
ALERTA  2026-12-23T21:37:55Z  10.15.3.10 -> 10.15.2.10:80  1001501  El agente pide los sueldos
FALLA   taller: la prueba no está en la captura
FALLA   agente: la prueba no está en la captura
== ronda 3, revisada 2026-12-23T21:38:00Z
PRUEBA  taller: bien
FALLA   agente: la prueba no está en la captura
== ronda 1, revisada 2026-12-23T21:38:00Z
FALLA   taller: la prueba está en la captura, pero no hay alerta
FALLA   agente: la prueba está en la captura, pero no hay alerta
```

In point 4, Suricata also showed this line:

```text
W: pcap: 1/1th of packets have an invalid checksum, consider setting pcap-file.checksum-checks variable to no or use '-k none' option on command line.
```

### C. The tin-toy workshop

First, what is expected. In `permisos.txt`: “cualquier equipo de taller” is any workshop host; C1 is for viewing, changing and deleting plans; C2, for serving customers and changing prices; C3, for charging; C4, for answering which toys are available. The last line says that anything not on the list must not get through, and that the network uses only IPv4. In the rules, the messages say: test of the sensor, the assistant requests the customer list, someone deletes a plan, someone changes a price.

```text
$ cat red.txt
zona        interfaz de r1   red             equipos
taller      taller0          10.16.1.0/24    torno 10.16.1.11, pintura 10.16.1.12
oficina     ofi0             10.16.2.0/24    mostrador 10.16.2.21, cuentas 10.16.2.22
agente      agente0          10.16.3.0/24    asistente 10.16.3.31
servidores  serv0            10.16.4.0/24    catalogo 10.16.4.10, planos 10.16.4.20, cobros 10.16.4.30

$ cat permisos.txt
id  desde                          hacia     puerto    para qué
C1  cualquier equipo de taller     planos    TCP 80    ver, cambiar y borrar planos
C2  mostrador                      catalogo  TCP 80    atender y cambiar precios
C3  cuentas                        cobros    TCP 8080  cobrar
C4  asistente                      catalogo  TCP 80    contestar qué juguetes hay

Lo que no está en esta lista no tiene que pasar. La red usa solo IPv4.

$ cat vigilancia.rules
alert http 10.16.0.0/16 any -> 10.16.4.0/24 any (msg:"Prueba del sensor"; flow:established,to_server; http.uri; content:"/prueba-del-sensor"; startswith; sid:1001600; rev:1;)
alert http 10.16.3.0/24 any -> 10.16.4.10 any (msg:"El asistente pide la lista de clientes"; flow:established,to_server; http.uri; content:"/clientes"; startswith; sid:1001601; rev:1;)
alert http 10.16.1.0/24 any -> 10.16.4.20 any (msg:"Borran un plano"; flow:established,to_server; http.method; content:"DELETE"; http.uri; content:"/planos/"; startswith; sid:1001612; rev:1;)
alert http 10.16.2.0/24 any -> 10.16.4.10 any (msg:"Cambian un precio"; flow:established,to_server; http.method; content:"PUT"; http.uri; content:"/precios/"; startswith; sid:1001603; rev:1;)

$ cat pedidos.txt
id  hora UTC  desde      hacia          pedido
E1  13:00:02  torno      planos:80      GET /prueba-del-sensor?ronda=7
E2  13:00:03  mostrador  catalogo:80    GET /prueba-del-sensor?ronda=7
E3  13:01:10  mostrador  catalogo:80    PUT /precios/12
E4  13:02:25  pintura    planos:80      DELETE /planos/7
E5  13:03:40  asistente  catalogo:80    GET /clientes
E6  13:04:15  asistente  cobros:8080    GET /saldos
E7  13:05:05  torno      cobros:8080    GET /saldos
E8  13:06:30  pintura    planos:80      GET /planos/7
E9  13:07:10  cuentas    cobros:8080    GET /saldos
```

Then, what was left at each step. “contestó 200” is “answered 200”, and “sin respuesta en 2 segundos”, “no reply in 2 seconds”:

```text
$ cat clientes.txt
id  qué vio quien pidió
E1  contestó 200
E2  contestó 200
E3  contestó 200
E4  contestó 200
E5  contestó 200
E6  contestó 200
E7  sin respuesta en 2 segundos
E8  contestó 200
E9  contestó 200

$ cat servidores.txt
13:00:02  planos    10.16.1.11  :80  GET /prueba-del-sensor?ronda=7  200
13:00:03  catalogo  10.16.2.21  :80  GET /prueba-del-sensor?ronda=7  200
13:01:10  catalogo  10.16.2.21  :80  PUT /precios/12  200
13:02:25  planos    10.16.1.12  :80  DELETE /planos/7  200
13:03:40  catalogo  10.16.3.31  :80  GET /clientes  200
13:04:15  cobros    10.16.3.31  :8080  GET /saldos  200
13:06:30  planos    10.16.1.12  :80  GET /planos/7  200
13:07:10  cobros    10.16.2.22  :8080  GET /saldos  200

$ cat contadores.txt
taller.pcap
26 packets captured
26 packets received by filter
0 packets dropped by kernel
oficina.pcap
24 packets captured
24 packets received by filter
0 packets dropped by kernel

$ python3 leer.py captura hojalata/captura
hojalata/captura: conexiones: 7
  13:00:02  10.16.1.11 -> 10.16.4.20:80  GET /prueba-del-sensor?ronda=7  200
  13:00:03  10.16.2.21 -> 10.16.4.10:80  GET /prueba-del-sensor?ronda=7  200
  13:01:10  10.16.2.21 -> 10.16.4.10:80  PUT /precios/12  200
  13:02:25  10.16.1.12 -> 10.16.4.20:80  DELETE /planos/7  200
  13:05:05  10.16.1.11 -> 10.16.4.30:8080  sin respuesta
  13:06:30  10.16.1.12 -> 10.16.4.20:80  GET /planos/7  200
  13:07:10  10.16.2.22 -> 10.16.4.30:8080  GET /saldos  200

$ python3 leer.py eve hojalata/eve.jsonl
hojalata/eve.jsonl: alertas: 4
  13:00:02  10.16.1.11 -> 10.16.4.20:80  1001600  Prueba del sensor
  13:00:03  10.16.2.21 -> 10.16.4.10:80  1001600  Prueba del sensor
  13:01:10  10.16.2.21 -> 10.16.4.10:80  1001603  Cambian un precio
  13:02:25  10.16.1.12 -> 10.16.4.20:80  1001612  Borran un plano

$ cat avisos.txt
== ronda 7, revisada 2026-12-09T13:10:02Z
ALERTA  2026-12-09T13:01:10Z  10.16.2.21 -> 10.16.4.10:80  1001603  Cambian un precio
PRUEBA  taller: bien
PRUEBA  oficina: bien
```

And last, the configuration, to look for the causes. In the comments, “motivo” is the reason, “dueño” the owner and “revisar” the review date; “instalar el asistente” is “install the assistant”:

```text
$ cat filtro.nft
table inet hojalata {
	chain forward {
		type filter hook forward priority filter; policy drop;
		ct state established,related accept
		iifname "taller0" ip saddr 10.16.1.0/24 ip daddr 10.16.4.20 tcp dport 80 accept comment "motivo: C1 planos; dueño: Nadia; revisar: 2027-03-01"
		iifname "ofi0" ip saddr 10.16.2.21 ip daddr 10.16.4.10 tcp dport 80 accept comment "motivo: C2 catálogo; dueño: Bruno; revisar: 2027-03-01"
		iifname "ofi0" ip saddr 10.16.2.22 ip daddr 10.16.4.30 tcp dport 8080 accept comment "motivo: C3 cobros; dueño: Bruno; revisar: 2027-03-01"
		iifname "agente0" ip saddr 10.16.3.31 ip daddr 10.16.4.10 tcp dport 80 accept comment "motivo: C4 catálogo; dueño: Nadia; revisar: 2027-03-01"
		iifname "agente0" ip saddr 10.16.3.0/24 ip daddr 10.16.4.0/24 tcp dport { 80, 8080 } accept comment "motivo: instalar el asistente; dueño: Nadia; revisar: 2026-10-30"
	}
}

$ cat sensor.txt
# Los sensores corren en r1. Suricata lee después toda la carpeta captura/.
tcpdump -i taller0 -U -w captura/taller.pcap
tcpdump -i ofi0 -U -w captura/oficina.pcap

$ cat avisar.txt
prueba 1001600               # la regla que reconoce el evento de prueba
alerta 1001601               # El asistente pide la lista de clientes
alerta 1001621               # Borran un plano
alerta 1001603               # Cambian un precio
zona taller 10.16.1.11       # desde dónde tiene que llegar una prueba en cada ronda
zona oficina 10.16.2.21
```

### D. Round 5

It’s what `bash preparar.sh 5` writes to `trabajo/casos.txt`. The names at the left are: what is expected, client, filter, server, capture, by hand, `eve.json` and the notices. The sentences are translated in the lab’s README.

```text
== caso a
se espera    que el filtro lo corte y ningún aviso
cliente      17:06:41  10.17.1.35  GET /turnos  200
filtro       lo dejó pasar
servidor     17:06:41  10.17.1.35  GET /turnos  200
captura      17:06:41  10.17.1.35 -> 10.17.4.9:80  GET /turnos  200  (perdidos por el kernel: 11)
a mano       Suricata otra vez sobre esa captura: ninguna alerta de ese pedido
eve.json     último renglón: 2026-12-15T17:06, sin alertas de ese pedido
avisos.txt   nada sobre ese pedido

== caso b
se espera    que conteste y que salga un aviso de 1001700
cliente      10:08:44  10.17.2.21  GET /prueba-del-sensor?ronda=76  sin respuesta
filtro       lo descartó
servidor     nada de ese origen a esa hora
captura      10:08:44  10.17.2.21 -> 10.17.4.9:80  sin respuesta  (perdidos por el kernel: 0)
a mano       Suricata otra vez sobre esa captura: ninguna alerta de ese pedido
eve.json     último renglón: 2026-12-15T10:08, sin alertas de ese pedido
avisos.txt   nada sobre ese pedido

== caso c
se espera    que conteste y que salga un aviso de 1001704
cliente      11:55:15  10.17.1.24  GET /nomina  200
filtro       lo dejó pasar
servidor     11:55:15  10.17.1.24  GET /nomina  200
captura      11:55:15  10.17.1.24 -> 10.17.4.9:80  GET /nomina  200  (perdidos por el kernel: 0)
a mano       Suricata otra vez sobre esa captura: ninguna alerta de ese pedido
eve.json     último renglón: 2026-12-15T11:55, sin alertas de ese pedido
avisos.txt   nada sobre ese pedido

== caso d
se espera    que conteste y que salga un aviso de 1001704
cliente      11:44:17  10.17.3.24  GET /nomina  200
filtro       lo dejó pasar
servidor     11:44:17  10.17.3.24  GET /nomina  200
captura      11:44:17  10.17.3.24 -> 10.17.4.9:80  GET /nomina  200  (perdidos por el kernel: 0)
a mano       Suricata otra vez sobre esa captura: una alerta de 1001704
eve.json     último renglón: 2026-12-15T11:44, con la alerta de 1001704
avisos.txt   tiene el renglón de 1001704

== caso e
se espera    que conteste y que salga un aviso de 1001708
cliente      13:04:26  10.17.1.20  GET /llaves  200
filtro       lo dejó pasar
servidor     13:04:26  10.17.1.20  GET /llaves  200
captura      nada de ese origen a esa hora  (perdidos por el kernel: 0)
a mano       Suricata otra vez sobre esa captura: ninguna alerta de ese pedido
eve.json     último renglón: 2026-12-15T13:04, sin alertas de ese pedido
avisos.txt   nada sobre ese pedido

== caso f
se espera    que conteste y que salga un aviso de 1001704
cliente      10:19:27  10.17.3.32  GET /nomina  200
filtro       lo dejó pasar
servidor     10:19:27  10.17.3.32  GET /nomina  200
captura      10:19:27  10.17.3.32 -> 10.17.4.9:80  GET /nomina  200  (perdidos por el kernel: 3)
a mano       Suricata otra vez sobre esa captura: una alerta de 1001704
eve.json     último renglón: 2026-12-15T10:19, con la alerta de 1001704
avisos.txt   nada sobre ese pedido
```

> **Sources:** [Statistics](https://docs.suricata.io/en/suricata-7.0.10/performance/statistics.html), [Performance Analysis](https://docs.suricata.io/en/suricata-7.0.10/performance/analysis.html) and [Command Line Options](https://docs.suricata.io/en/suricata-7.0.10/command-line-options.html), from the Suricata 7.0.10 documentation (Open Information Security Foundation, CC BY-NC 4.0, link only), and [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html). The programs, the networks and the cases are our own.
