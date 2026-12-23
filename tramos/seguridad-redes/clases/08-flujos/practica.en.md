---
original: 734093018bbd
---
# Thirty packets, a few lines and two series

The practice adds up to 175 minutes in six parts. You can stop at the end of any of them: the note “To pick up later” says what to keep. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README, the manuals and the linked pages. It’s for looking up how something is used, not for getting the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**Choose a route** and note it down:

- **With Linux or macOS:** you need Bash and Python 3.9 or later. Nothing else gets installed. On Windows, a virtual machine with Linux or WSL, the Linux that is installed inside Windows, will do.
- **Without that:** you do the same work on paper or in a spreadsheet and use the saved output at the end. Next to each result write “read”, not “ran”.

All the data is made up. The programs read files: none of them captures traffic or looks at your network, and nothing uses the network after you download the lab.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## 1. The definition and one packet (25 min)

1. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**. If you downloaded the ZIP, the first folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/seguridad-redes/labs/08-flujos
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar.sh` creates `trabajo/`, where you’re going to write.
2. Read in English, in [§2 of RFC 7011](https://www.rfc-editor.org/rfc/rfc7011.html#section-2), the definitions of “Observation Point”, “Traffic Flow or Flow” and “Flow Key”. They’re less than two pages. Answer in your own words and copy the short phrase you rely on:
   - Which two things set the limits of a flow, apart from the shared properties?
   - Are the class’s five pieces of data mandatory for the RFC, or are they a choice?
   - Which phrase says that the two directions don’t go together?
3. Also read [§5.1.1 of RFC 5470](https://www.rfc-editor.org/rfc/rfc5470.html#section-5.1.1), “Flow Expiration”. It gives three reasons to close a flow. Which one does this class’s script use? What would happen with a silence of 0?
4. Look at the capture, one line per packet:

   ```sh
   python3 flujos.py mostrar datos/captura.pcap
   ```

   It’s from the butterfly house in the reading, on 4 November 2026. The hosts are the ticket office (`10.8.1.11`), the office (`10.8.1.12`) and `clima` (`10.8.1.21`), which measures temperature and humidity in the rooms. The servers are the visitor log (`10.8.2.10`) and the name server, or DNS (`10.8.2.53`). The sensor is on the router that joins the two networks.
5. **The prediction.** In packet 10, which number would you add to its flow and which column does it come from? How many bytes of difference are there between the two columns, and what are they due to?

**If you have `tcpdump`** (it comes with macOS; on Linux it may be missing, and there’s no need to install it), you can see packet 10 in full detail. Reading a file doesn’t need `sudo`. `TZ=UTC` shows the times in UTC, `-nn` leaves the numbers without translating them into names, `-v` adds the IP details and `-r` reads a file instead of watching the network:

```sh
TZ=UTC tcpdump -nn -v -r datos/captura.pcap 'tcp port 50112'
```

Without Linux or macOS: **output A**.

**To pick up later:** keep your answers to points 2, 3 and 5.

## 2. Group by hand (45 min)

Don’t use `flujos.py agrupar` here yet.

1. **Choose the silence.** Look at the column of times: what gaps are there between packets with the same five pieces of data? Choose how many seconds close a flow and write **why**: which gap seems normal to you and which one you want to notice. Any number greater than zero will do if you explain it. Write only the number, in seconds, on the `silencio` line of `trabajo/respuestas.txt`. The reason goes in your notes.
2. **Predict** how many flows you’ll get and how much all the packets and all the bytes add up to.
3. Group the thirty packets. A convenient way: in the table, put a letter next to each packet, the same one if they go together. When you finish, no packet is left without a letter.
4. Write one line per flow in `trabajo/flujos.csv`, below the field names:

   ```text
   inicio,fin,origen,puerto_origen,destino,puerto_destino,protocolo,paquetes,bytes
   ```

   You can open it with a text editor or with a spreadsheet and save it as CSV. Times go in UTC, like `13:20:02.110`; the date is optional. Numbers go without thousands separators. The order of the lines doesn’t matter.
5. Add up your `paquetes` and `bytes` columns. What do they have to give? If they don’t, look for the mistake before going on.

**To pick up later:** keep the table with the letters, `flujos.csv` and your reason for the silence.

## 3. Compare with a script (20 min)

1. Write down which line you trust least. Then:

   ```sh
   bash check.sh flujos
   ```

   It says which line and which field to review, not the answer. It reads your silence and builds the flows with it: if your reason is different and so is your number, it still matches.
2. Open `flujos.py` and read the function `agrupar`. It’s about fifteen lines. Which line decides whether a packet opens a new flow? Where is the rule “more than”, and not “equal to or more than”?
3. **Predict** how many flows there are with 10, 30, 60 and 120 seconds, and which numbers aren’t going to change. Check it:

   ```sh
   python3 flujos.py agrupar datos/captura.pcap 10
   python3 flujos.py agrupar datos/captura.pcap 30
   python3 flujos.py agrupar datos/captura.pcap 60
   python3 flujos.py agrupar datos/captura.pcap 120
   ```

4. With the summary alone, without going back to the capture, write **three questions you can no longer answer**. Then go back to the capture with `tcpdump` and the option `-A`, which shows the text of the packets, or to output A, and look at packet 27: what did you know there about the gap in `clima` that was lost in the summary?

   ```sh
   TZ=UTC tcpdump -nn -A -r datos/captura.pcap 'udp port 9125'
   ```

Without Linux or macOS: **output B**, after finishing part 2. If you chose another silence, check with the sum: 30 packets and 6,820 bytes.

**To pick up later:** keep what you corrected and your three questions. This is a good place to stop.

## 4. The same packets, counted by Zeek (25 min)

`datos/conn.log` was written by Zeek 9.0.2 when it read this same capture. You don’t have to install it.

1. **Predict** how many lines it’ll have. Remember that it joins both directions, and that by default it cuts UDP after 1 minute without packets and TCP after 5.
2. Look at it. Each line is a JSON object, a text format with pairs of name and value. This command puts each field on its own line:

   ```sh
   python3 -m json.tool --json-lines < datos/conn.log
   ```

3. Make a table with one row for each of Zeek’s lines and, next to it, which of your flows it joins. Compare `orig_pkts` and `orig_ip_bytes` with the outbound flow, and `resp_pkts` and `resp_ip_bytes` with the one coming back. Are they in the same order as yours?
4. Explain each difference. For each one decide whether it comes **from the silence** or **from how the tool builds the line**:
   - the number of lines;
   - the ticket office’s line: add `duration` to `ts` and compare it with the `fin` of your outbound flow;
   - the two `clima` lines, if you chose more than 90 seconds.
5. Look at `conn_state` in the office’s line, the one that goes to port 8443. [Zeek’s reference](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html), in English, says what each value means. Which packet is missing from the capture, and what does that tell you about the word “start”?

Without Linux or macOS: **output C**.

**To pick up later:** keep the table and your explanations.

## 5. Two series with no reply (30 min)

They’re flows already built, from 13:40 to 13:53, on the same network. The sensor sees traffic pass in both directions.

1. Open `datos/serie-1.csv` and `datos/serie-2.csv` and look at them for a minute, without counting. What do you think is going on in each one? Write it down.
2. **Predict**, for each series, how many distinct values there are in `origen`, `puerto_origen`, `destino` and `puerto_destino`. Check it:

   ```sh
   python3 flujos.py contar datos/serie-1.csv
   python3 flujos.py contar datos/serie-2.csv
   ```

3. Which fields tell the series apart and which don’t? Look at `paquetes`, `bytes` and the times too.
4. For each series write three things: a sentence that the lines **prove**, two different explanations that are still standing and **one piece of data** that would tell them apart, with where you’d look for it.
5. **A new round.** `trabajo/` has four series, from A to D. For each one write in `trabajo/respuestas.txt` the shape and whether anything comes back:

   | Shape | In English | What happens |
   | --- | --- | --- |
   | `muchos-a-uno` | `many-to-one` | Many hosts go to the same service on one server |
   | `uno-a-puertos` | `one-to-ports` | One host goes to many ports on one server |
   | `uno-a-equipos` | `one-to-hosts` | One host goes to the same port on many servers |
   | `uno-a-uno` | `one-to-one` | One host insists on the same service |

   After the shape goes `con` (or `with`) if there are lines coming back and `sin` (or `without`) if there aren’t, for example `A one-to-one without`. Both languages work. Write down which one gives you the most doubts and run `bash check.sh series`.
6. In the series that are `with`, what do you know that you wouldn’t know if they were `without`? And what do you still not know?

Without Linux or macOS: **output D**, which has round 3.

**To pick up later:** keep your sentences from point 4 and the round number, which is in `trabajo/numero.txt`.

## 6. The balloon workshop (30 min)

Both routes do this part the same way, on paper and with **no help**. Fictional case.

A workshop repairs hot-air balloons and keeps the plans of each envelope on a server. The sensor is on the router that joins the work computers (`10.6.1.0/24`) with the servers (`10.6.2.0/24`). The workshop is in a time zone three hours behind UTC. The table was written for the class; it isn’t the output of a program.

**A.** The flows of 12 November, from 02:10 to 02:20 UTC, with 60 seconds of silence:

| | start | end | source | destination | protocol | packets | bytes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 02:10:04 | 02:10:41 | 10.6.1.15:41022 | 10.6.2.30:8443 | tcp | 4,210 | 6,180,300 |
| 2 | 02:10:04 | 02:10:41 | 10.6.2.30:8443 | 10.6.1.15:41022 | tcp | 2,100 | 109,608 |
| 3 | 02:12:30 | 02:12:33 | 10.6.1.15:41100 | 10.6.2.30:8443 | tcp | 3 | 180 |
| 4 | 02:13:30 | 02:13:33 | 10.6.1.15:41101 | 10.6.2.30:8443 | tcp | 3 | 180 |
| 5 | 02:14:30 | 02:14:33 | 10.6.1.22:50210 | 10.6.2.30:8443 | tcp | 3 | 180 |
| 6 | 02:15:10 | 02:15:12 | 10.6.1.22:50214 | 10.6.2.31:8443 | tcp | 14 | 5,200 |
| 7 | 02:15:10 | 02:15:12 | 10.6.2.31:8443 | 10.6.1.22:50214 | tcp | 12 | 9,100 |

**B.** The Zeek `conn.log` from the same sensor has, for 02:10:04, a single line: `orig_pkts` 4,210, `orig_ip_bytes` 6,180,300, `resp_pkts` 2,100, `resp_ip_bytes` 109,608.

**C.** The sensor’s counter of lost packets shows 0 for that period.

This is the report you’re handed:

1. “`10.6.1.15` went through ports: in four minutes it used 41022, 41100 and 41101.”
2. “About 6.2 MB in packets went from `10.6.1.15` to `10.6.2.30`, in less than a minute.”
3. “The plan was uploaded in full.”
4. “Zeek has one line where we have two: one of the two is missing half.”
5. “There was activity at two in the morning, with the workshop closed.”
6. “From 02:12:30, the sensor saw no replies from `10.6.2.30` on port 8443.”
7. “Someone turned `10.6.2.30` off.”

Hand in:

- a verdict on each point: it holds, it’s wrong or evidence is missing, and with which line or piece of data;
- what the pair of lines 6 and 7 adds to understanding the failure, and what it doesn’t;
- the first two pieces of data you’d ask for, where you’d look for them and what would change depending on what you find;
- a line you’d write yourself instead of point 7.

**To pick up later:** keep your verdict before opening the solution.

## Saved output

This is real output from this lab, run by its `probar.sh` on 23 December 2026 on Ubuntu 24.04, with Python 3.12.3 and `tcpdump` 4.99.4. The data is always the same, so on your machine it has to give the same.

**Output A.** `flujos.py mostrar datos/captura.pcap`:

```text
 n  hora UTC      origen             destino            prot  flags    datos    IP
 1  13:20:00.000  10.8.1.21:49200    10.8.2.10:9125     udp   -           23    51
 2  13:20:02.100  10.8.1.11:33517    10.8.2.53:53       udp   -           44    72
 3  13:20:02.104  10.8.2.53:53       10.8.1.11:33517    udp   -           60    88
 4  13:20:02.110  10.8.1.11:50112    10.8.2.10:8443     tcp   SYN          0    60
 5  13:20:02.112  10.8.2.10:8443     10.8.1.11:50112    tcp   SYN+ACK      0    60
 6  13:20:02.113  10.8.1.11:50112    10.8.2.10:8443     tcp   ACK          0    52
 7  13:20:03.200  10.8.1.12:41830    10.8.2.10:8443     tcp   ACK         80   132
 8  13:20:03.260  10.8.2.10:8443     10.8.1.12:41830    tcp   ACK        900   952
 9  13:20:03.262  10.8.1.12:41830    10.8.2.10:8443     tcp   ACK          0    52
10  13:20:04.500  10.8.1.11:50112    10.8.2.10:8443     tcp   ACK        400   452
11  13:20:04.503  10.8.2.10:8443     10.8.1.11:50112    tcp   ACK          0    52
12  13:20:09.020  10.8.1.11:50112    10.8.2.10:8443     tcp   ACK       1448  1500
13  13:20:09.021  10.8.1.11:50112    10.8.2.10:8443     tcp   ACK       1448  1500
14  13:20:09.030  10.8.2.10:8443     10.8.1.11:50112    tcp   ACK          0    52
15  13:20:09.400  10.8.2.10:8443     10.8.1.11:50112    tcp   ACK        120   172
16  13:20:09.405  10.8.1.11:50112    10.8.2.10:8443     tcp   FIN+ACK      0    52
17  13:20:09.408  10.8.2.10:8443     10.8.1.11:50112    tcp   FIN+ACK      0    52
18  13:20:09.409  10.8.1.11:50112    10.8.2.10:8443     tcp   ACK          0    52
19  13:20:20.004  10.8.1.21:49200    10.8.2.10:9125     udp   -           23    51
20  13:20:40.003  10.8.1.21:49200    10.8.2.10:9125     udp   -           23    51
21  13:20:47.900  10.8.1.12:40211    10.8.2.53:53       udp   -           44    72
22  13:20:47.903  10.8.2.53:53       10.8.1.12:40211    udp   -           60    88
23  13:20:48.300  10.8.1.12:41830    10.8.2.10:8443     tcp   ACK         95   147
24  13:20:48.371  10.8.2.10:8443     10.8.1.12:41830    tcp   ACK        640   692
25  13:20:48.373  10.8.1.12:41830    10.8.2.10:8443     tcp   ACK          0    52
26  13:21:00.006  10.8.1.21:49200    10.8.2.10:9125     udp   -           23    51
27  13:22:30.010  10.8.1.21:49200    10.8.2.10:9125     udp   -           32    60
28  13:22:50.008  10.8.1.21:49200    10.8.2.10:9125     udp   -           23    51
29  13:23:10.011  10.8.1.21:49200    10.8.2.10:9125     udp   -           23    51
30  13:23:30.009  10.8.1.21:49200    10.8.2.10:9125     udp   -           23    51
```

Packet 10 with `tcpdump -v`:

```text
13:20:04.500000 IP (tos 0x0, ttl 64, id 10, offset 0, flags [DF], proto TCP (6), length 452)
    10.8.1.11.50112 > 10.8.2.10.8443: Flags [P.], cksum 0xfcdd (correct), seq 1:401, ack 1, win 502, options [nop,nop,TS val 4028 ecr 4025], length 400
```

The text carried by packets 26 and 27:

```text
26  sala=1 temp=26.5 hum=80
27  sala=1 temp=26.9 hum=83 reinicio
```

**Output B.** How many flows `agrupar` gives with each silence. The full list with 60 is in the solution:

```text
10    18 flujos, 30 paquetes, 6820 bytes
30    12 flujos, 30 paquetes, 6820 bytes
60    10 flujos, 30 paquetes, 6820 bytes
120    9 flujos, 30 paquetes, 6820 bytes
```

**Output C.** The `conn.log` fields used in part 4, in the order Zeek wrote them:

| ts | orig | resp | proto | duration | conn_state | orig_pkts | orig_ip_bytes | resp_pkts | resp_ip_bytes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 13:20:02.100 | 10.8.1.11:33517 | 10.8.2.53:53 | udp | 0.004 | SF | 1 | 72 | 1 | 88 |
| 13:20:02.110 | 10.8.1.11:50112 | 10.8.2.10:8443 | tcp | 7.298 | SF | 7 | 3668 | 5 | 388 |
| 13:20:47.900 | 10.8.1.12:40211 | 10.8.2.53:53 | udp | 0.003 | SF | 1 | 72 | 1 | 88 |
| 13:20:00.000 | 10.8.1.21:49200 | 10.8.2.10:9125 | udp | 60.006 | S0 | 4 | 204 | 0 | 0 |
| 13:22:30.010 | 10.8.1.21:49200 | 10.8.2.10:9125 | udp | 59.999 | S0 | 4 | 213 | 0 | 0 |
| 13:20:03.200 | 10.8.1.12:41830 | 10.8.2.10:8443 | tcp | 45.173 | OTH | 4 | 383 | 2 | 1644 |

**Output D.** The first four lines of each series and the count for both. `hacia los servidores` means towards the servers, `hacia los equipos`, towards the work computers, `renglones`, lines, and `distintos`, distinct:

```text
$ head -5 datos/serie-1.csv
inicio,fin,origen,puerto_origen,destino,puerto_destino,protocolo,paquetes,bytes
2026-11-04T13:40:36.609Z,2026-11-04T13:40:39.623Z,10.8.1.17,54058,10.8.2.10,8443,tcp,3,180
2026-11-04T13:41:18.720Z,2026-11-04T13:41:18.720Z,10.8.1.25,59257,10.8.2.10,8443,tcp,1,60
2026-11-04T13:42:02.481Z,2026-11-04T13:42:05.484Z,10.8.1.16,34877,10.8.2.10,8443,tcp,3,180
2026-11-04T13:42:38.506Z,2026-11-04T13:42:38.506Z,10.8.1.18,55765,10.8.2.10,8443,tcp,1,60
$ python3 flujos.py contar datos/serie-1.csv
hacia los servidores (10.8.2.x): 24 renglones
  origen           12 distintos
  puerto_origen    24 distintos
  destino           1 distinto
  puerto_destino    1 distinto
hacia los equipos (10.8.1.x): 0 renglones
$ head -5 datos/serie-2.csv
inicio,fin,origen,puerto_origen,destino,puerto_destino,protocolo,paquetes,bytes
2026-11-04T13:40:30.683Z,2026-11-04T13:40:30.683Z,10.8.1.37,46463,10.8.2.10,3389,tcp,1,60
2026-11-04T13:41:13.251Z,2026-11-04T13:41:14.258Z,10.8.1.37,35060,10.8.2.10,6379,tcp,2,120
2026-11-04T13:41:19.481Z,2026-11-04T13:41:22.488Z,10.8.1.37,35561,10.8.2.10,5432,tcp,3,180
2026-11-04T13:42:13.568Z,2026-11-04T13:42:16.592Z,10.8.1.37,49838,10.8.2.10,8080,tcp,3,180
$ python3 flujos.py contar datos/serie-2.csv
hacia los servidores (10.8.2.x): 24 renglones
  origen            1 distinto
  puerto_origen    24 distintos
  destino           1 distinto
  puerto_destino   24 distintos
hacia los equipos (10.8.1.x): 0 renglones
```

Round 3:

```text
$ python3 flujos.py contar trabajo/serie-A.csv
hacia los servidores (10.8.2.x): 13 renglones
  origen            1 distinto
  puerto_origen    13 distintos
  destino          13 distintos
  puerto_destino    1 distinto
hacia los equipos (10.8.1.x): 0 renglones
$ python3 flujos.py contar trabajo/serie-B.csv
hacia los servidores (10.8.2.x): 14 renglones
  origen            1 distinto
  puerto_origen    14 distintos
  destino           1 distinto
  puerto_destino   14 distintos
hacia los equipos (10.8.1.x): 14 renglones
  origen            1 distinto
  puerto_origen    14 distintos
  destino           1 distinto
  puerto_destino   14 distintos
$ python3 flujos.py contar trabajo/serie-C.csv
hacia los servidores (10.8.2.x): 16 renglones
  origen            9 distintos
  puerto_origen    16 distintos
  destino           1 distinto
  puerto_destino    1 distinto
hacia los equipos (10.8.1.x): 0 renglones
$ python3 flujos.py contar trabajo/serie-D.csv
hacia los servidores (10.8.2.x): 15 renglones
  origen            1 distinto
  puerto_origen    15 distintos
  destino          15 distintos
  puerto_destino    1 distinto
hacia los equipos (10.8.1.x): 0 renglones
```
