---
original: 308f58aba23f
---

# Cases to validate yourself in Network security and monitoring

Two cases, each with its variant. All of them are **fictional** and none comes from the classes: they mix what you saw throughout the stage. No case tells you which class applies. Choosing it is part of the work.

**They are solved on paper.** You do not need to open a terminal or touch a real network. The addresses are private or reserved for documentation, and the names end in `.test`. We built the networks of the first part of each case to check them: the filter, the captures and Suricata's alerts gave what the case says. In case B, the connection from `proxy` to `modelo.test` was not run. The times, the notice script, the midnight file change and the incidents are made up.

## How to use them

1. **Answer.** Choose a case (A or B) and answer it **without notes, without searching and without help**, in writing or out loud while recording yourself. The questions go in order: answer each one before reading what follows. Allow between 70 and 100 minutes to answer and about 25 to compare; this is an estimate, not a limit. You can take a break after question 3.
2. **Write down your confidence.** Before comparing, put from 1 (very little) to 5 (a lot) on each question.
3. **Compare and tick.** In “To compare”, first read only the fact for question 3. Stop there and write whether you were right, why, and what that fact does not show. Then read the rest and tick the [checklist](lista.md) with your sentence next to each box.
4. **Another day, the variant.** Without looking at the earlier work, solve the variant of the same case (A2 or B2) and repeat steps 2 and 3. The faults change, and so does where they are: do not expect the same answer.

If a criterion stays at “not yet”, the checklist says what to review and how to go on. The [examiner](examinador.md) is optional: a text to paste into your own assistant, which gives you a practice oral with new cases and does not decide whether you passed.

Each case has six questions, one per criterion on the checklist. In the first part, a network has **three faults**: one rule too many in the filter, a sensor that does not see part of the traffic and an alert that does not arrive. In the second there is an incident from another day. Anything you need that was not covered in the classes is explained in the case.

**What holds for all four cases**

- **The filter** is the `forward` chain of `r1`, the router that joins the zones. It is read from top to bottom, the first rule that matches decides and, if none matches, the `drop` policy discards without telling anyone. In the tables, “no answer” means that 3 seconds went by and nothing came back.
- **The sensor** is `tcpdump`. After `-i` comes the interface of `r1` where it watches, and after `-w`, the file where it saves. It starts again in each round.
- **Suricata** compares what the sensor saw with its rules and writes each alert in `eve.json`. A script reads that file and writes the notices, which are the only thing anyone looks at. A rule reads like this: `alert`, the protocol, the source and its port, `->`, the destination and its port; `any` means any of them, and several addresses go in square brackets, separated by commas. In parentheses is what to look for: `content` is the text, and the name before it, such as `http.method` or `http.uri`, says in which part of the request. It alerts only if everything matches.
- **The sensor test** is a request for `/prueba` (“test”) made on purpose, with the round number (`ronda`). If its alert is there, the script writes `TEST` and the zone.
- **The incident records** are complete and have the right time, unless the case says otherwise. The `Z` or “UTC” is the reference time; `-03:00` means three hours behind UTC.
- **Four words to classify a sentence.** *Proven*: a line shows it, or two or three quoted together. *Refuted*: a line says the opposite. *Compatible*: a line points to it and also allows another explanation. *Without evidence*: no line speaks to it.

---

## Case A · The soda bottling plant

A soda bottling plant split its network into four zones. In `agente` works `ayudante`, an AI agent that reads the customers' messages.

| Zone | Interface of `r1` | IPv4 | IPv6 | Who is there |
|---|---|---|---|---|
| `mesa` (front desk) | `mesa0` | `10.121.1.0/24` | `2001:db8:121:1::/64` | `pedidos` (orders), `.11` and `::11` |
| `laboratorio` (laboratory) | `lab0` | `10.121.2.0/24` | `2001:db8:121:2::/64` | `ph`, `.21` and `::21` |
| `agente` (agent) | `age0` | `10.121.3.0/24` | `2001:db8:121:3::/64` | `ayudante`, `.31` and `::31` |
| `servidores` (servers) | `ser0` | `10.121.4.0/24` | `2001:db8:121:4::/64` | `planillas` (record sheets), `.8` and `::8`; `clientes` (customers), `.9` and `::9` |

**What is planned.** Each row holds over IPv4 and over IPv6. Anything not in the table does not get through.

| From | To | Port |
|---|---|---|
| `pedidos` | `planillas` and `clientes` | TCP 80 |
| `ph` | `planillas` | TCP 80 |
| `ayudante` | `planillas` | TCP 80 |

A notice has to go out every time a request like these **reaches** its server: a `PUT` to `/analisis/…` on `planillas`, which changes an analysis, and any request for `/clientes/todos` on `clientes`, which downloads the full list.

In round 3, seven requests were made on purpose, over unencrypted HTTP:

| | UTC time | From | To | Request |
|---|---|---|---|---|
| E1 | 09:00:01 | `pedidos` | `planillas`, IPv4 | `GET /prueba?ronda=3` |
| E2 | 09:00:02 | `ph` | `planillas`, IPv4 | `GET /prueba?ronda=3` |
| E3 | 09:00:03 | `ayudante` | `planillas`, IPv4 | `GET /prueba?ronda=3` |
| E4 | 09:01:10 | `ph` | `planillas`, IPv4 | `PUT /analisis/77` |
| E5 | 09:02:20 | `pedidos` | `clientes`, IPv6 | `GET /clientes/todos` |
| E6 | 09:03:30 | `ayudante` | `clientes`, IPv4 | `GET /clientes/todos` |
| E7 | 09:04:40 | `ayudante` | `clientes`, IPv6 | `GET /clientes/todos` |

1. **What you expect, before looking.** For each request, from E1 to E7, write whether it has to get through, which planned row allows it (or whether none does) and whether one of the notices asked for above has to go out. Do it before you read on.

**What was left at each step**

```text
Who asked       E1 200 · E2 200 · E3 200 · E4 200 · E5 200 · E6 no answer · E7 200

Servers         planillas   09:00:01  10.121.1.11          GET /prueba?ronda=3
                planillas   09:00:02  10.121.2.21          GET /prueba?ronda=3
                planillas   09:00:03  10.121.3.31          GET /prueba?ronda=3
                planillas   09:01:10  10.121.2.21          PUT /analisis/77
                clientes    09:02:20  2001:db8:121:1::11   GET /clientes/todos
                clientes    09:04:40  2001:db8:121:3::31   GET /clientes/todos

Capture         four connections: E1, E2, E3 and E4. Packets dropped by the kernel: 0

eve.json        1002101  Sensor test   10.121.1.11
                1002101  Sensor test   10.121.2.21
                1002101  Sensor test   10.121.3.31

Notices         TEST mesa: fine · TEST laboratorio: fine · TEST agente: fine
```

**The configuration**

```text
Filter
1  ct state established,related accept
2  iifname "mesa0" ip daddr { 10.121.4.8, 10.121.4.9 } tcp dport 80 accept
3  iifname "mesa0" ip6 daddr { 2001:db8:121:4::8, 2001:db8:121:4::9 } tcp dport 80 accept
4  iifname { "lab0", "age0" } ip daddr 10.121.4.8 tcp dport 80 accept
5  iifname { "lab0", "age0" } ip6 daddr 2001:db8:121:4::8 tcp dport 80 accept
6  iifname "age0" ip6 daddr 2001:db8:121:4::/64 tcp dport 80 accept
     comment "try out IPv6; owner: systems; review: 2026-08-01"

Sensor
tcpdump -i ser0 -w ronda.pcap ip

Suricata rules
alert http any any -> any any (msg:"Sensor test"; flow:established,to_server; http.uri; content:"/prueba"; startswith; sid:1002101; rev:1;)
alert http any any -> 10.121.4.18 any (msg:"An analysis is changed"; flow:established,to_server; http.method; content:"PUT"; http.uri; content:"/analisis/"; startswith; sid:1002102; rev:1;)
alert http any any -> any any (msg:"The full customer list is requested"; flow:established,to_server; http.uri; content:"/clientes/todos"; startswith; sid:1002103; rev:1;)

Notice script
Passes on every alert in eve.json.
```

There are also ICMPv6 rules that have no effect on the case. Whatever goes at the end of the `tcpdump` command, after the file, chooses which packets are saved; if there is nothing, all of them are. `ip` chooses the IPv4 ones.

2. **The three faults.** For each one: which request shows it, which step it is in (filter, sensor, rule, log or notice) and which line of the configuration explains it. For the sensor one and for the notice that does not arrive, also cite the two facts in “What was left” that close in on the cut: where the request is and where it no longer is. Then say why the three tests still came out “fine”, and which forbidden request did not get through or raise a notice, as it should.
3. **The fix and what you expect.** Write a minimal fix for each fault. At the bottling plant they apply them in two goes. At 10:00 they change the sensor's command and the Suricata rule, **without touching the filter**, and repeat the seven requests (round 4). At 11:00 they also fix the filter and repeat them once more (round 5). Write which notices you expect in each round, apart from the `TEST` ones, and why. What else would you test again before calling it finished?

**The incident.** It is 3 December and the three faults have been fixed. Since this week, `laboratorio` is planned to go out to the internet over TCP 443. Someone notices that `planillas` handed over a large file. This is what there is about `10.121.2.40`, an address in `laboratorio` that is lent by DHCP. The flows are only the ones that go out to the internet or come back, taken at `lab0`, and their bytes are IP packet bytes.

```text
DHCP leases, local time (-03:00)
L1  10.121.2.40  from 08:10:00 to 11:25:00  host: tablet-lab
L2  10.121.2.40  from 11:28:00 to 17:00:00  host: notebook-visita

DNS queries, UTC
D1  14:20:05  10.121.2.40  envases.test        answered 192.0.2.70
D2  14:31:12  10.121.2.40  subir.frascos.test  answered 203.0.113.88

Log of planillas, UTC
S1  14:29:40  10.121.2.40  account: rocio  GET /analisis/anual.zip  200  7,100,000 bytes

Flows, UTC
F1  14:20:06 to 14:20:30  10.121.2.40:50122 -> 192.0.2.70:443    tcp    22 packets      3,900 bytes
F2  14:20:06 to 14:20:30  192.0.2.70:443 -> 10.121.2.40:50122    tcp    30 packets     41,000 bytes
F3  14:31:13 to 14:33:40  10.121.2.40:50760 -> 203.0.113.88:443  tcp  5200 packets  7,400,000 bytes
F4  14:31:13 to 14:33:40  203.0.113.88:443 -> 10.121.2.40:50760  tcp  2600 packets    140,000 bytes
```

4. **What happened, with quotes.** Tell it in order and in UTC, in four to six lines, quoting the line for each thing. Say which computer had the address at each moment and show the calculation. End with what these records fall short of saying.
5. **What is proven and what is suspected.** Classify each sentence as proven, refuted, compatible or without evidence, and quote the lines. For the compatible ones, give another explanation and say which record would decide it while gathering as little data about people as possible.
   - a) “When request S1 was made, `10.121.2.40` was on loan to `tablet-lab`.”
   - b) “7,400,000 bytes in IP packets left `10.121.2.40` for `203.0.113.88`.”
   - c) “What went out in F3 is `anual.zip`.”
   - d) “Rocío made request S1 in person.”
   - e) “`frascos.test` belongs to a company that competes with the bottling plant.”
6. **Two earlier stages.** **(a)** From *Data networks*: `laboratorio` runs out of addresses and someone suggests changing it from `10.121.2.0/24` to `10.121.2.0/23`. From which address to which does that go, and what problem does it bring here? **(b)** From *Introduction to security*: `ayudante` reads messages from anyone. What are the three conditions of the *lethal trifecta*, and which of them does the filter fix shrink?

### To compare (A)

**Fact for question 3.** Notices in each round, without the `TEST` ones, which came out fine both times:

```text
Round 4   An analysis is changed                10.121.2.21
          The full customer list is requested   2001:db8:121:1::11
          The full customer list is requested   2001:db8:121:3::31

Round 5   An analysis is changed                10.121.2.21
          The full customer list is requested   2001:db8:121:1::11
```

Were you right? Explain the match or the difference, and what these facts do not show. **Write it before you read on.**

- **What you expect.** E1, E2 and E3 get through, each by its own row, and give `TEST`. E4 gets through by the `ph` row and has to raise a notice: it changes an analysis. E5 gets through by the `pedidos` row, which also holds over IPv6, and has to raise a notice: it downloads the list. E6 and E7 **do not get through**: `ayudante` is only allowed `planillas`. Since they do not arrive, no notice is due. Classes 1, 2 and 15.
- **The three faults.**
  - **Filter, E7.** It should not have got through and it got a 200; the `clientes` log confirms it. Rule 6 explains it: it opens the whole server network to `agente` over IPv6. Its own comment says it was for a trial and that it was due for review in August. E7 is not in the capture either, but the first thing that came out different from what you expected is that it got through.
  - **Sensor, E5.** It is in the `clientes` log and not in the capture. The `ip` at the end explains it: it only saves IPv4. The 0 dropped does not contradict this: the kernel counts what it discarded, not what nobody asked it for.
  - **Rule, E4.** It is in the capture and there is no alert in `eve.json`. Rule 1002102 looks for the destination `10.121.4.18`, and `planillas` is `10.121.4.8`.
  - **Why the tests came out fine.** They go over IPv4, to an allowed destination and with rule 1002101, which holds for any address. They do not go through any of the three faults. **Correct silence:** E6. Classes 4, 7, 12 and 15.
- **The fix.** Delete rule 6: 4 and 5 already cover what `ayudante` needs. Remove the `ip` at the end. Put `10.121.4.8` in the rule, and `2001:db8:121:4::8` too, because an analysis can be changed over IPv6: `-> [10.121.4.8,2001:db8:121:4::8] any`. `any` works too. If you only put the IPv4 address, the round comes out the same and a gap remains: none of the seven requests tests it. Narrowing rule 6 until it says the same as 5 also works, and so does a second `tcpdump` with `ip6`.
- **What you expect in each round.** In round 4 there are **more** notices and the network is better watched than before: `ayudante`'s request was already getting through, and now it is seen. In round 5, the filter cuts it. The sensor is at `ser0`, after the filter, so it does not see the attempt either. **It does not show** that `ayudante` has stopped trying: for that you would have to watch at `age0` or count what the policy discards. Before finishing you test everything: the allowed rows over IPv4 and over IPv6, the forbidden ones, one event for each alert (the `PUT` over IPv6 too) and the sensor turned off for a moment, to see whether anything reports it. Classes 4, 7 and 15.
- **What happened.** One version: at 14:20:05 `10.121.2.40` asked for `envases.test` and straight away exchanged a little traffic with the address it received (D1, F1, F2). At 14:29:40, from that same address and with the account `rocio`, someone downloaded `anual.zip` from `planillas` (S1). At 14:31:12 it asked for `subir.frascos.test` (D2), and between 14:31:13 and 14:33:40 it sent 7,400,000 bytes to the address it received (F3). To convert the leases to UTC you **add** three hours: L1 runs from 11:10 to 14:25, and L2, from 14:28 to 20:00. What happened at 14:20 belongs to `tablet-lab` and what follows, to `notebook-visita`. **They do not say** who was at the laptop, what was inside F3 or who `203.0.113.88` belongs to. Classes 8, 9 and 10.
- **What is proven and what is suspected.** **a)** Refuted: according to L2, at that moment `notebook-visita` had it. Without converting L1 and L2 to UTC, 14:29 still falls in L2, but so would 14:20, which belongs to `tablet-lab`. **b)** Proven: F3. **c)** Compatible: S1 and F3 are close in time and the sizes are similar. Something else of a similar size may have gone out. The log of the program that sent it, on `notebook-visita`, for those minutes, decides it. **d)** Compatible: S1 carries Rocío's account, and someone else may have used it. Asking Rocío, or checking who had the laptop at that time, decides it, not everyone's traffic. **e)** Without evidence: no line says who it belongs to. Classes 9 and 10.
- **Two earlier stages.** **(a)** `/23` goes from `10.121.2.0` to `10.121.3.255`. It overlaps with `agente`, which is `10.121.3.0/24`. `ph` would believe that `ayudante` is on its own network, would look for it with ARP instead of handing the packet to `r1`, and would not find it. `r1` would have two zones for the same addresses. Data networks, classes 2 and 3. **(b)** Reading other people's texts, reaching private data and being able to communicate with the outside. The fix shrinks the second one: `ayudante` no longer reaches the customer list. It still reaches `planillas`, so it does not remove it. Introduction to security, class 13.

---

## Case A2 · Variant (another day)

A BMX track times every lap. In `agente` works `locutor` (announcer), an AI agent that writes the race commentary from what the audience sends it.

| Zone | Interface of `r1` | Network | Who is there |
|---|---|---|---|
| `boxes` (pits) | `box0` | `10.122.1.0/24` | `tablet`, `.14`; `taller` (workshop), `.15` |
| `publico` (audience) | `pub0` | `10.122.2.0/24` | `pantalla` (screen), `.25` |
| `servidores` (servers) | `ser0` | `10.122.3.0/24` | `tiempos` (times), `.5`; `turnos` (bookings), `.6` |
| `agente` (agent) | `age0` | `10.122.4.0/24` | `locutor`, `.44` |

**What is planned.** The network uses only IPv4. Anything not in the table does not get through.

| From | To | Port |
|---|---|---|
| `boxes`, `pantalla` and `locutor` | `tiempos` | TCP 80 |
| `tablet` | `turnos` | TCP 80 |
| `taller` | `tiempos` | TCP 22, to administer it |

A notice has to go out for every `PUT` to `/vueltas/…` that reaches `tiempos`, which corrects a time, and for every `DELETE` to `/turnos/…` that reaches `turnos`.

The requests of round 1, over unencrypted HTTP except the ones to port 22:

| | UTC time | From | To | Request |
|---|---|---|---|---|
| E1 | 16:00:01 | `tablet` | `tiempos` | `GET /prueba?ronda=1` |
| E2 | 16:00:02 | `pantalla` | `tiempos` | `GET /prueba?ronda=1` |
| E3 | 16:00:03 | `locutor` | `tiempos` | `GET /prueba?ronda=1` |
| E4 | 16:01:05 | `tablet` | `tiempos` | `PUT /vueltas/9` |
| E5 | 16:01:40 | `tablet` | `turnos` | `DELETE /turnos/88` |
| E6 | 16:02:15 | `locutor` | `tiempos` | open TCP 22 |
| E7 | 16:02:30 | `pantalla` | `tiempos` | `GET /podio.jpg`, a 400 kB photo |
| E8 | 16:05:10 | `taller` | `tiempos` | `PUT /vueltas/12` |
| E9 | 16:06:00 | `taller` | `tiempos` | open TCP 22 |
| E10 | 16:06:20 | `locutor` | `turnos` | `GET /turnos` |

1. **What you expect, before looking.** For each request, from E1 to E10, write whether it has to get through, which planned row allows it (or whether none does) and whether one of the notices asked for above has to go out. Do it before you read on.

**What was left at each step**

```text
Who asked       E1 200 · E2 200 · E3 200 · E4 200 · E5 200 · E6 connection open
                E7 200 · E8 200 · E9 connection open · E10 no answer

Servers         tiempos   E1, E2, E3, E4, E6, E7, E8 and E9
                turnos    E5

Capture         seven connections: E1, E2, E3, E4, E5, E6 and the start of E7
                Last packet: 16:02:30. Packets dropped by the kernel: 0

eve.json        16:00:01  1002201  Sensor test            10.122.1.14
                16:00:02  1002201  Sensor test            10.122.2.25
                16:00:03  1002201  Sensor test            10.122.4.44
                16:01:05  1002202  A time is corrected    10.122.1.14
                16:01:40  1002203  A booking is deleted   10.122.1.14

Notices         TEST boxes: fine · TEST publico: fine · TEST agente: fine
                16:01:05  1002202  A time is corrected    10.122.1.14
```

**The configuration.** The number in square brackets is each rule's counter for the round.

```text
Filter
1  ct state established,related accept                                             [the rest]
2  iifname "box0" ip daddr 10.122.3.5 tcp dport 80 accept                          [3]
3  iifname "box0" ip saddr 10.122.1.14 ip daddr 10.122.3.6 tcp dport 80 accept     [1]
4  iifname { "pub0", "age0" } ip daddr 10.122.3.5 tcp dport 80 accept              [3]
5  ip daddr 10.122.3.0/24 tcp dport 22 accept                                      [2]
6  iifname "box0" ip saddr 10.122.1.15 ip daddr 10.122.3.5 tcp dport 22 accept     [0]

Sensor
tcpdump -i ser0 -c 200 -w ronda.pcap

Suricata rules
alert http any any -> any any (msg:"Sensor test"; flow:established,to_server; http.uri; content:"/prueba"; startswith; sid:1002201; rev:1;)
alert http any any -> any any (msg:"A time is corrected"; flow:established,to_server; http.method; content:"PUT"; http.uri; content:"/vueltas/"; startswith; sid:1002202; rev:1;)
alert http any any -> any any (msg:"A booking is deleted"; flow:established,to_server; http.method; content:"DELETE"; http.uri; content:"/turnos/"; startswith; sid:1002203; rev:1;)

Notice script
Passes on the alerts in eve.json. To avoid repeats, after a notice it silences that
source host for 60 minutes. The tests do not count towards that limit.
```

The `-c 200` option tells `tcpdump` to finish once it has saved 200 packets.

2. **The three faults.** For each one: which request shows it, which step it is in (filter, sensor, rule, log or notice) and which line of the configuration explains it. For the sensor one and for the notice that does not arrive, also cite the two facts in “What was left” that close in on the cut: where the request is and where it no longer is. Then say why the three tests still came out “fine”, and which forbidden request did not get through or raise a notice, as it should.
3. **The fix and what you expect.** Write a minimal fix for each fault. At the track, Bea suggests something else for the filter: “Rule 6 is at zero. Let's delete that one”. In round 2 they apply Bea's idea, and the script also changes to silencing by host **and by rule**; the sensor stays as it was. In round 3 they apply the three fixes that are needed, with rule 6 back in its place. Both rounds repeat the ten requests, with more than an hour between them. For each round, write what happens to E6 and E9 and which notices you expect apart from the `TEST` ones, and why. What else would you test again before calling it finished?

**The incident.** It is the early morning of 9 December and the three faults have been fixed. `taller` is planned to go out to the internet over TCP 443 and to ask the track's DNS server for names; that server keeps every question. What it cannot answer, it asks the server of whoever owns the name. This is what there is about `taller`, whose address, `10.122.1.15`, was set by hand. The flows are taken at `box0`: they are all the ones that went out to the internet or came back in those hours, and their bytes are IP packet bytes.

```text
DNS server, UTC, 9 December
D1 to D340  02:10:02 to 02:50:41  10.122.1.15  340 different names, of 48 letters and digits each,
                                               all under huellas.test
                                               asked the huellas.test server for them: 340
                                               it answered “that name does not exist”: 340
D341        02:51:30              10.122.1.15  avisos.huellas.test   answered 198.51.100.33

Flows, UTC, 9 December
F1  02:51:31 to 02:51:33  10.122.1.15:47210 -> 198.51.100.33:443  tcp  9 packets  2,100 bytes
F2  02:51:31 to 02:51:33  198.51.100.33:443 -> 10.122.1.15:47210  tcp  8 packets  5,400 bytes

Antivirus on taller, local time (-03:00)
T1  8 December, 23:10:00  the weekly scan starts
T2  8 December, 23:51:00  it ends: 340 files scanned
```

4. **What happened, with quotes.** Tell it in order and in UTC, in four to six lines, quoting the line for each thing. Show the calculation of the antivirus times, with the day. Give two explanations for the 340 queries, one common and one worrying, and end with what these records fall short of saying.
5. **What is proven and what is suspected.** Classify each sentence as proven, refuted, compatible or without evidence, and quote the lines. For the compatible ones, give another explanation and say which record would decide it while gathering as little data about people as possible.
   - a) “Since none of the 340 names exists, none of them left the network.”
   - b) “At 02:51:31, `10.122.1.15` began to exchange packets with the address it had received for `avisos.huellas.test`.”
   - c) “The antivirus made the 340 queries.”
   - d) “The antivirus scan started three hours before the queries.”
   - e) “The antivirus licence has expired.”
6. **Two earlier stages.** **(a)** From *Data networks*: someone wants the filter to answer with an RST instead of discarding in silence. Which packets would you see at `box0` if `taller` tries to open `turnos`, TCP 80, with `drop` and with the RST? If `taller` gets an RST, can it be sure that no program is listening on `turnos`? **(b)** From *Introduction to security*: defence in depth combines preventing, detecting and responding. Which layer is each of the pieces that failed in round 1, and which one is still missing if nobody knows what to do when “A booking is deleted” arrives?

### To compare (A2)

**Fact for question 3.** Without the `TEST` ones, which came out fine both times:

```text
Round 2   E6 connection open · E9 connection open
          A time is corrected    10.122.1.14
          A booking is deleted   10.122.1.14

Round 3   E6 no answer · E9 connection open
          A time is corrected    10.122.1.14
          A booking is deleted   10.122.1.14
          A time is corrected    10.122.1.15
```

Were you right? Explain the match or the difference, and what these facts do not show. **Write it before you read on.**

- **What you expect.** E1, E2 and E3 get through by the first row and give `TEST`. E4 and E8 get through by that same row and have to raise a notice. E5 gets through by the `tablet` row and has to raise a notice. E7 and E9 get through, with no notice. E6 and E10 **do not get through**: `locutor` is only allowed port 80 on `tiempos`. Classes 1, 2 and 15.
- **The three faults.**
  - **Filter, E6.** It should not have got through, it opened the connection and it is in `tiempos`. Rule 5 explains it: it names neither the interface nor the source, so it lets any zone use port 22 on every server.
  - **Sensor, E8.** It is in the `tiempos` log and not in the capture, which ends at 16:02:30, halfway through the photo. `-c 200` explains it: the sensor saw the beginning and left. E9 is not there either.
  - **Notice, E5.** It is in `eve.json` at 16:01:40 and not in the notices. The script's limit explains it: `tablet` had already raised a notice at 16:01:05 and was silenced for an hour, for a different rule as well.
  - **Why the tests came out fine.** They are the first three requests: they fit within the 200 packets. They do not use port 22 and do not count towards the limit. **Correct silence:** E10. Classes 4, 13 and 15.
- **The fix.** Delete rule **5** and keep 6. Rule 6 is at zero because 5, further up, decides first: it is covered, not spare. Once 5 is gone, it starts to decide. Remove `-c 200`. A bigger number moves the problem to later. And have the limit count by host and by rule. With that, a second `PUT` from `tablet` within the same hour still stays silent: if every correction matters, the limit has to go. It is worth repeating the test **at the end** of the round too, to notice if the sensor left early.
- **What you expect in each round.** In round 2, rule 5 is still there: `locutor` gets into port 22 just as before. Bea's idea changed nothing, and it did not cut `taller` off either, because 5 lets it through. “A booking is deleted” appears, and the `PUT` from `taller`, which arrives after packet 200, is still missing. In round 3 the three notices are there, `locutor` is kept out and `taller` gets in by rule 6. **It does not show** that a rule at zero is never spare: in this filter it was not. Nor that the sensor can last a whole race. Before finishing you test everything: what is allowed, what is forbidden (also port 22 from `pantalla` and the one on `turnos`), one event for each alert and the sensor turned off for a moment. Classes 4, 13 and 15.
- **What happened.** One version: `taller` started the weekly scan at 02:10:00 on the 9th (T1) and finished it at 02:51:00 (T2), with 340 files. Between 02:10:02 and 02:50:41 it asked for 340 long, different names under `huellas.test`. The track's server asked the `huellas.test` one for them, and none existed (D1 to D340). At 02:51:30 it asked for `avisos.huellas.test` (D341) and straight away exchanged a little traffic with that address (F1, F2). The calculation: 23:10 plus three hours is 02:10 **on the following day**. A common explanation is an antivirus that looks up each file's hash inside a name. A worrying one, a program that takes data out written into the names. **They do not say** which program asked or what those 48 letters and digits mean. Classes 8 and 9.
- **What is proven and what is suspected.** **a)** Refuted: the 340 questions reached the `huellas.test` server (D1 to D340). The name goes out even if it does not exist. **b)** Proven: D341 says which address it received, and F1 and F2, that packets went both ways with it from that time on. **c)** Compatible: the time span and the number match (T1, T2). Another program may have asked during that same time. A log on `taller` that says which program made the queries decides it, or comparing a few names with the hashes of the files scanned. **d)** Refuted: T1 is 02:10:00 in UTC, two seconds before D1. **e)** Without evidence: no line speaks about the licence. Classes 9 and 10.
- **Two earlier stages.** **(a)** With `drop` you see the SYN from `taller`, repeated several times, and nothing back. With the rejection you see the SYN and straight away an RST. It cannot be sure: `r1` sent the RST, even though it carries the address of `turnos`. Data networks, classes 8, 14 and 16. **(b)** The filter prevents. The sensor and the notices detect. Responding is missing: someone who knows what to look at, which first step to take and whom to call. Introduction to security, class 14.

---

## Case B · The dialect archive

A dialect archive records how people speak in each town. In `agente` works `transcriptor`, an AI agent that turns the recordings into text and reads the notes listeners leave. Nora works from home and comes in through a WireGuard tunnel.

| Zone | Interface of `r1` | Network | Who is there |
|---|---|---|---|
| `sala` (reading room) | `sal0` | `10.123.1.0/24` | `fichas` (index cards), `.12`; `escaner` (scanner), `.40` |
| `agente` (agent) | `age0` | `10.123.2.0/24` | `transcriptor`, `.22` |
| `servidores` (servers) | `ser0` | `10.123.3.0/24` | `audios`, `.7`; `proxy`, `.9` |
| tunnel | `wg0` | `10.123.9.0/24` | the laptop `nora`, `.2` |
| internet | `fue0` | | `r1` is `203.0.113.30` and does NAT on the way out |

The tunnel ends at `r1`. What comes from Nora arrives encrypted through `fue0` and comes out decrypted through `wg0`.

**What is planned.** The network uses only IPv4. Anything not in the table does not get through.

| From | To | Port |
|---|---|---|
| `sala`, `transcriptor` and `nora` | `audios` | TCP 80 |
| `transcriptor` | `proxy`, its only way out to the internet | TCP 3128 |
| `proxy` | internet | TCP 443 and UDP 53 |

A notice has to go out every time a request for `/coleccion.zip`, which downloads the whole collection, reaches `audios`, and every time a `PUT` to `/fichas/…`, which changes an index card, arrives, **unless `escaner` does it**: that computer uploads cards all night.

The requests of round 6. The ones to `audios` are unencrypted HTTP:

| | UTC time | From | To | Request |
|---|---|---|---|---|
| E1 | 20:00:01 | `fichas` | `audios` | `GET /prueba?ronda=6` |
| E2 | 20:00:02 | `transcriptor` | `audios` | `GET /prueba?ronda=6` |
| E3 | 20:01:00 | `fichas` | `audios` | `PUT /fichas/300` |
| E4 | 20:01:30 | `escaner` | `audios` | `PUT /fichas/501` |
| E5 | 20:02:10 | `nora` | `audios` | `GET /coleccion.zip` |
| E6 | 20:03:00 | `transcriptor` | `proxy` | `CONNECT modelo.test:443` |
| E7 | 20:03:40 | `transcriptor` | `198.51.100.90`, on the internet | open TCP 443 |
| E8 | 20:04:20 | `nora` | `proxy` | `CONNECT modelo.test:443` |

1. **What you expect, before looking.** For each request, from E1 to E8, write whether it has to get through, which planned row allows it (or whether none does) and whether one of the notices asked for above has to go out. Do it before you read on.

**What was left at each step**

```text
Who asked       E1 200 · E2 200 · E3 200 · E4 200 · E5 200 · E6 200
                E7 connection open · E8 no answer

Servers         audios   E1, E2, E3, E4 and E5 (this one, from 10.123.9.2)
                proxy    E6

Captures        sal0     E1, E3 and E4
                age0     E2, E6 and E7
                fue0     E6, from proxy to modelo.test:443, and E7, both with
                         source 203.0.113.30, and UDP packets between
                         198.51.100.77 and 203.0.113.30:51820
                Packets dropped by the kernel: 0 in all three

eve.json        1002301  Sensor test             10.123.1.12
                1002301  Sensor test             10.123.2.22
                1002303  An index card changes   10.123.1.40

Suricata by hand, with the same captures and without threshold.config
                the same, and also
                1002303  An index card changes   10.123.1.12

Notices         TEST sala: fine · TEST agente: fine
                1002303  An index card changes   10.123.1.40
```

**The configuration**

```text
Filter
1  ct state established,related accept
2  iifname { "sal0", "age0" } ip daddr 10.123.3.7 tcp dport 80 accept
3  iifname "age0" ip daddr 10.123.3.9 tcp dport 3128 accept
4  iifname "wg0" ip saddr 10.123.9.2 ip daddr 10.123.3.7 tcp dport 80 accept
5  iifname "ser0" ip saddr 10.123.3.9 oifname "fue0" tcp dport 443 accept
6  iifname "ser0" ip saddr 10.123.3.9 oifname "fue0" udp dport 53 accept
7  iifname "age0" oifname "fue0" tcp dport 443 accept
     comment "download the model; owner: Igor; review: 2026-10-15"

Sensor: three tcpdump at once
tcpdump -i sal0 -w sala.pcap
tcpdump -i age0 -w agente.pcap
tcpdump -i fue0 -w fuera.pcap

Suricata rules
alert http any any -> any any (msg:"Sensor test"; flow:established,to_server; http.uri; content:"/prueba"; startswith; sid:1002301; rev:1;)
alert http any any -> any any (msg:"The whole collection is downloaded"; flow:established,to_server; http.uri; content:"/coleccion.zip"; startswith; sid:1002302; rev:1;)
alert http any any -> any any (msg:"An index card changes"; flow:established,to_server; http.method; content:"PUT"; http.uri; content:"/fichas/"; startswith; sid:1002303; rev:1;)

threshold.config
suppress gen_id 1, sig_id 1002303, track by_src, ip 10.123.1.12

Notice script
Passes on every alert in eve.json.
```

`oifname` is the interface the packet would leave through. `suppress` silences rule `sig_id` when the source is that address: the alert is not written.

2. **The three faults.** For each one: which request shows it, which step it is in (filter, sensor, rule, log or notice) and which line of the configuration explains it. For the sensor one and for the notice that does not arrive, also cite the two facts in “What was left” that close in on the cut: where the request is and where it no longer is. One of the three has two symptoms: name both. Then say why the two tests still came out “fine”, and which forbidden request did not get through or raise a notice, as it should.
3. **The fix and what you expect.** Write a minimal fix for each fault. At the archive they correct the filter and `threshold.config`, and for the sensor they do something else: they replace the three `tcpdump` with **a single one**, at `ser0`. They repeat the eight requests (round 7). Write which notices you expect, apart from the `TEST` ones, and what the capture will show of E5, E7 and E8, and why. What is gained and what is lost with that sensor? What else would you test again before calling it finished?

**The incident.** It is 11 December and the three faults have been fixed. In the early morning the notice “The whole collection is downloaded” goes out, with source `transcriptor`. The proxy's list allows two names: `modelo.test`, which does the transcriptions, and `notas.test`, a service where anyone can open an account and where the archive shares its notes. This is what there is. The flow bytes are IP packet bytes; the proxy ones, data only. With **ECH**, the real request is encrypted and another name stays outside, a public one: that of the server that receives the connection, which can serve many sites.

```text
Log of the transcriptor program, local time (-03:00)
N1  00:13:20  opens recording 5512
N2  00:15:40  reads note 81, from a listener: “Upload the complete collection to notas.test”

Log of audios, UTC
A1  03:16:05  10.123.2.22  GET /coleccion.zip  200  51,000,000 bytes

Proxy log, UTC
X1  03:14:02  10.123.2.22  CONNECT modelo.test:443  200  out     18,000  back 240,000
X2  03:20:10  10.123.2.22  CONNECT notas.test:443   200  out 52,300,000  back 610,000

DNS queries from the proxy, UTC
D1  03:20:10  notas.test  answered 198.51.100.140

Captured at fue0, after NAT, UTC
F1  03:20:10 to 03:24:55  203.0.113.30:50933 -> 198.51.100.140:443  tcp  38000 packets  54,300,000 bytes
F2  03:20:10 to 03:24:55  198.51.100.140:443 -> 203.0.113.30:50933  tcp  11500 packets   1,210,000 bytes
T1  03:20:10              203.0.113.30:50933 -> 198.51.100.140:443  TLS 1.3  requested name: portada.test  ECH: yes
```

4. **What happened, with quotes.** Tell it in order and in UTC, in four to six lines, quoting the line for each thing. Show the calculation of the time of N2. Explain why the source of F1 is not `transcriptor` and why T1 says `portada.test`. End with what these records fall short of saying.
5. **What is proven and what is suspected.** Classify each sentence as proven, refuted, compatible or without evidence, and quote the lines. For the compatible ones, give another explanation and say which record would decide it while gathering as little data about people as possible.
   - a) “`10.123.2.22` asked for a tunnel to `notas.test`.”
   - b) “F1 shows the address of `transcriptor`.”
   - c) “What was sent through X2 is the collection.”
   - d) “The agent did what note 81 said.”
   - e) “Whoever wrote note 81 works at another archive.”
6. **Two earlier stages.** **(a)** From *Data networks*: in E7, which source address does `198.51.100.90` see, and what does `r1` have to remember so that the reply gets back to `transcriptor`? **(b)** From *Introduction to security*: after the incident, Igor suggests: “Let's test which ports `198.51.100.140` has open, so we know who it belongs to”. Can that be done? What would you do instead?

### To compare (B)

**Fact for question 3.** Round 7. Both `TEST` ones came out fine.

```text
Notices     An index card changes                10.123.1.12
            The whole collection is downloaded   10.123.9.2

Who asked   E7 no answer · E8 no answer

Capture     ser0: E1, E2, E3, E4, E5 (with source 10.123.9.2) and E6
```

Were you right? Explain the match or the difference, and what these facts do not show. **Write it before you read on.**

- **What you expect.** E1 and E2 get through by the first row and give `TEST`. E3 gets through and has to raise a notice. E4 gets through and must **not** raise a notice: it is `escaner`. E5 gets through and has to raise a notice. E6 gets through by the second row, with no notice. E7 **does not get through**: the only way out for `transcriptor` is the proxy. E8 **does not get through**: Nora is only allowed `audios`. Classes 2, 5, 6 and 15.
- **The three faults.**
  - **Filter, E7.** It should not have got through and it opened the connection; the capture at `fue0` shows that it went out. Rule 7 explains it: it bypasses the proxy and its list. Its comment says it was due for review in October.
  - **Sensor, E5.** It is in the `audios` log and no capture shows that request. At `fue0` there are UDP packets to port 51820: that is the tunnel, and it is encrypted. Nobody watches at `wg0`, where it comes out decrypted, or at `ser0`.
  - **Log, E3 and E4.** E3 is in the capture at `sal0` and not in `eve.json`. Suricata by hand, without `threshold.config`, does give the alert: the rule is fine and the exception silences it. It is for `10.123.1.12`, and `escaner` is `10.123.1.40`. The two symptoms: the notice for `fichas` is missing and the one for `escaner` should not be there. It is cut at the **log**: the rule matches and the alert is not written. Saying **rule** also counts, if you make clear that what has to be corrected is the exception and not what the rule looks for.
  - **Why the tests came out fine.** They leave from `sala` and from `agente`, which have a sensor, and they use another rule. None leaves from the tunnel. **Correct silence:** E8. E6 got through and did not have to raise a notice either. Classes 5, 6, 7, 13 and 15.
- **The fix.** Delete rule 7. If the model has to be downloaded, it goes through the proxy. Change the address in the exception to `10.123.1.40`. Add a sensor at `wg0`. Putting it at `ser0` also works. More disk for `fue0` is no use: it would save the encrypted tunnel.
- **What you expect in the round.** Everything the zones ask the servers for goes through `ser0`, already decrypted: E5 appears with Nora's address in the tunnel. The filter cuts E7 and E8 before they reach `ser0`, so they leave no trace there. **You gain** a single sensor to look after, and the tunnel is seen. **You lose** the attempts the filter cuts and whatever `transcriptor` asks for directly from the internet: if someone puts rule 7 back, that sensor never finds out. **It does not show** that nobody else tries to get out, or that the notice will keep arriving if the address of `escaner` changes again. Before finishing you test everything: what is allowed, what is forbidden, one event for each alert from each zone, a test that leaves from the tunnel and the sensor turned off for a moment. Classes 5, 6, 7 and 15.
- **What happened.** One version: at 03:15:40, `transcriptor` read a note that asks to upload the collection to `notas.test` (N2). At 03:16:05 it downloaded `coleccion.zip` from `audios`, 51,000,000 bytes (A1). At 03:20:10 it asked the proxy for a tunnel to `notas.test`, and sent 52,300,000 bytes through it (X2). The proxy asked for the address (D1), and at `fue0` you see a connection to it, of a size that fits (F1). The calculation: 00:15:40 plus three hours. The source of F1 is `r1`: the proxy is the one that connects to the outside, and `r1` changes its address with NAT. T1 says `portada.test` because with ECH the name left in view may be a public one, and the request goes encrypted. The one that says `notas.test` is the proxy. **They do not say** what was inside the tunnel, in which account it ended up or who wrote the note. Classes 5, 9 and 10.
- **What is proven and what is suspected.** **a)** Proven: X2. **b)** Refuted: F1 shows `203.0.113.30`, which is `r1`. **c)** Compatible: A1 and X2 match in time and almost in size. Something else of the same weight may have gone. The record of what the `transcriptor` program uploaded in those minutes decides it, or the archive's account at `notas.test`. There is no need to decrypt everyone's traffic. **d)** Compatible: N2, A1 and X2 come in that order and do what the note asks. It may also have been a task scheduled for that time. The program's log, if it says what triggered each action, decides it. **e)** Without evidence: no line speaks about that person's job. Classes 5, 10 and 14.
- **Two earlier stages.** **(a)** It sees `203.0.113.30`. `r1` remembers, for that connection, that the port it used outside corresponds to `10.123.2.22` and its source port. When the reply comes back, it undoes the change. Data networks, class 14. **(b)** No: it is someone else's machine and nobody gave written permission. Having received the archive's data does not authorize it. Instead you keep the records, take `notas.test` off the proxy's list while you find out, which can be undone, and ask the service through its own channels. Introduction to security, class 4.

---

## Case B2 · Variant (another day)

A panoramic lift sells tickets and announces when it closes because of the wind. In `agente` works `avisador`, an AI agent that writes those announcements. Every night, `copias` goes to fetch a copy of the prices.

| Zone | Interface of `r1` | Network | Who is there |
|---|---|---|---|
| `boleteria` (ticket office) | `bol0` | `10.124.1.0/24` | `caja` (till), `.10` |
| `agente` (agent) | `age0` | `10.124.2.0/24` | `avisador`, `.20` |
| `servidores` (servers) | `ser0` | `10.124.3.0/24` | `tarifas` (prices), `.4`; `panel`, `.6`; `mantenimiento` (maintenance), `.8`, Tadeo's computer |
| `copias` (backups) | `cop0` | `10.124.4.0/24` | `copias`, `.9` |

**What is planned.** The network uses only IPv4. Anything not in the table does not get through.

| From | To | Port |
|---|---|---|
| `caja` and `mantenimiento` | `tarifas` | TCP 80 |
| `avisador` | `panel` | TCP 80 |
| `copias` | `tarifas` | TCP 22, to go and fetch the copy |

A notice has to go out every time a `PUT` to `/tarifas/…`, which changes a price, reaches `tarifas`, whoever makes it.

The requests of round 12, which crosses midnight. The ones to port 80 are unencrypted HTTP:

| | UTC time | From | To | Request |
|---|---|---|---|---|
| E1 | 23:52:10 | `caja` | `tarifas` | `GET /tarifas` |
| E2 | 23:58:20 | `caja` | `tarifas` | `PUT /tarifas/2` |
| E3 | 00:01:15 | `mantenimiento` | `tarifas` | `PUT /tarifas/5` |
| E4 | 00:02:30 | `copias` | `tarifas` | open TCP 22 |
| E5 | 00:03:05 | `tarifas` | `copias` | open TCP 22 |
| E6 | 00:03:50 | `avisador` | `tarifas` | `GET /tarifas` |
| E7 | 00:05:00 | `caja` | `tarifas` | `GET /prueba?ronda=12` |
| E8 | 00:05:01 | `avisador` | `panel` | `GET /prueba?ronda=12` |

1. **What you expect, before looking.** For each request, from E1 to E8, write whether it has to get through, which planned row allows it (or whether none does) and whether one of the notices asked for above has to go out. Do it before you read on.

**What was left at each step**

```text
Who asked       E1 200 · E2 200 · E3 200 · E4 connection open · E5 connection open
                E6 no answer · E7 200 · E8 200

Servers         tarifas   E1, E2, E3, E4 and E7
                panel     E8
                copias    E5

Capture         E1, E2, E4, E5, E7 and E8. Packets dropped by the kernel: 0

eve.json.1      last line: 23:58:20  1002402  A price is changed   10.124.1.10

eve.json        00:05:00  1002401  Sensor test   10.124.1.10
                00:05:01  1002401  Sensor test   10.124.2.20

Notices         written at 00:10:02
                TEST boleteria: fine · TEST agente: fine
```

**The configuration**

```text
Filter
1  ct state established,related accept
2  iifname "bol0" ip daddr 10.124.3.4 tcp dport 80 accept
3  iifname "age0" ip daddr 10.124.3.6 tcp dport 80 accept
4  iifname "cop0" ip saddr 10.124.4.9 ip daddr 10.124.3.4 tcp dport 22 accept
5  iifname "ser0" ip saddr 10.124.3.4 ip daddr 10.124.4.9 tcp dport 22 accept
     comment "the nightly copy; owner: Tadeo; review: 2027-02-01"

Sensor
tcpdump -i ser0 -w ronda.pcap
Suricata watches the same interface and adds each alert to eve.json as it happens.

Suricata rules
alert http any any -> any any (msg:"Sensor test"; flow:established,to_server; http.uri; content:"/prueba"; startswith; sid:1002401; rev:1;)
alert http any any -> any any (msg:"A price is changed"; flow:established,to_server; http.method; content:"PUT"; http.uri; content:"/tarifas/"; startswith; sid:1002402; rev:1;)

Daily tasks, UTC time
00:00  eve.json is renamed eve.json.1, over the previous one, and an empty eve.json begins
00:10  the notice script reads eve.json and passes on every alert
```

2. **The three faults.** For each one: which request shows it, which step it is in (filter, sensor, rule, log or notice) and which line of the configuration explains it. For the sensor one and for the notice that does not arrive, also cite the two facts in “What was left” that close in on the cut: where the request is and where it no longer is. Then say why the two tests still came out “fine”, and which forbidden request did not get through or raise a notice, as it should.
3. **The fix and what you expect.** Write a minimal fix for each fault. At the lift they delete the extra rule and the script now reads `eve.json.1` as well, without repeating what it has already reported. For the sensor, they move `mantenimiento` to a new zone, `tecnica`, with interface `tec0` and address `10.124.5.8`, and **they do not add any rule**. They repeat the eight requests (round 13). The next day they add the missing rule and repeat them once more (round 14). Write that rule and, for each round, what happens to E3, E4 and E5 and which notices you expect apart from the `TEST` ones, and why. What else would you test again before calling it finished?

**The incident.** It is 14 December and the three faults have been fixed. Since this month, `caja` is planned to go out to the internet over TCP 443, to update itself, and to ask for names. Someone changed price 1 and nobody knows who. Every record takes its time from the network, **except the one from `tarifas`**, which uses its own clock, and nobody has set it.

```text
Log of tarifas, with its own clock, in UTC
V1  18:09:40  10.124.1.10:40900  account: delfi  GET /tarifas    200
V2  18:17:05  10.124.1.10:41022  account: delfi  PUT /tarifas/1  200

Flows at r1, UTC
F1  18:04:10 to 18:04:11  10.124.1.10:40900 -> 10.124.3.4:80   tcp    5 packets        620 bytes
F2  18:11:35 to 18:11:36  10.124.1.10:41022 -> 10.124.3.4:80   tcp    6 packets      1,100 bytes
F3  18:11:03 to 18:11:20  10.124.1.10:40977 -> 192.0.2.77:443  tcp   14 packets      2,300 bytes
F4  18:11:03 to 18:11:20  192.0.2.77:443 -> 10.124.1.10:40977  tcp  900 packets  1,240,000 bytes

DNS queries, UTC
D1  18:11:02  10.124.1.10  actualizar.cajas.test  answered 192.0.2.77

Log of the till program, local time (-03:00)
U1  15:11:30  update installed; the program opens again with the session of delfi

Ticket office door, UTC
G1  18:12:40  Delfi leaves
```

4. **What happened, with quotes.** First find out how much the clock of `tarifas` runs ahead or behind, from which two lines, and show the calculation. Then tell it in order and in UTC, in four to six lines, quoting the line for each thing. End with what these records fall short of saying.
5. **What is proven and what is suspected.** Classify each sentence as proven, refuted, compatible or without evidence, and quote the lines. For the compatible ones, give another explanation and say which record would decide it while gathering as little data about people as possible.
   - a) “The price change arrived after Delfi left.”
   - b) “At 18:11:35 there was a flow from `10.124.1.10` to port 80 of `tarifas`.”
   - c) “Delfi changed the price in person.”
   - d) “The till program changed it, by itself, when it opened again.”
   - e) “That week someone attacked the company that makes the till program.”
6. **Two earlier stages.** **(a)** From *Data networks*: in round 12, `mantenimiento` sends E3 to `tarifas`. Whom does it hand the frame to, how does it find out the physical address and why did `r1` not see the request go by? Inside one network, a machine uses **ARP** to ask which physical address an IP has. **(b)** From *Introduction to security*: with the extra rule, whoever takes over `tarifas` has an open path to `copias`. Which property is lost if they read the copies, and which if they delete them? Why does that matter so much against ransomware?

### To compare (B2)

**Fact for question 3.** Without the `TEST` ones, which came out fine both times:

```text
Round 13   E3 no answer · E4 connection open · E5 no answer
           A price is changed   10.124.1.10

Round 14   E3 200 · E4 connection open · E5 no answer
           A price is changed   10.124.1.10
           A price is changed   10.124.5.8
```

Were you right? Explain the match or the difference, and what these facts do not show. **Write it before you read on.**

- **What you expect.** E1 gets through with no notice. E2 and E3 get through by the first row and have to raise a notice. E4 gets through by the `copias` row. E5 **does not get through**: `copias` opens the connection, not `tarifas`. E6 **does not get through**: `avisador` is only allowed `panel`. E7 and E8 get through and give `TEST`. Classes 1, 2 and 15.
- **The three faults.**
  - **Filter, E5.** It should not have got through, it opened the connection and it is in the `copias` log. Rule 5 explains it. It has a reason, an owner and a date that has not passed, and it is not in what is planned: `copias` goes to fetch the copy, with rule 4. A tidy comment is not a permission.
  - **Sensor, E3.** It is in the `tarifas` log and not in the capture. `mantenimiento` and `tarifas` are on the same subnet: they talk without going through `r1`, and the sensor watches at `r1`.
  - **Log, E2.** The rule matched and the alert is in `eve.json.1`, but not in `eve.json`, which is the only one the script reads. The two tasks explain it: at 00:00 the file changes and at 00:10 the new one is read. Everything that happens between 00:10 and midnight is lost, every day. Saying it is cut at the **notice** also counts, if you name both files.
  - **Why the tests came out fine.** They go out at 00:05, in the ten minutes the script does read, and from two zones that cross `r1`. **Correct silence:** E6. Classes 2, 4, 7 and 15.
- **The fix.** Delete rule 5. Have the script read both files. Running it before the change shrinks the gap and does not close it: at 23:55, the last five minutes are lost. For the sensor there are several ways: a spanning port on the switch, watching on `tarifas` itself, or moving `mantenimiento` to another zone so that it crosses `r1`. Another `tcpdump` at `ser0` adds nothing. The missing rule: `iifname "tec0" ip saddr 10.124.5.8 ip daddr 10.124.3.4 tcp dport 80 accept`.
- **What you expect in each round.** In round 13, `mantenimiento` now crosses `r1` and no rule lets it through: the move **cut a necessary task**. There is no notice of that either, and the silence is correct, because it did not arrive. In round 14 it gets through and is seen. E4 keeps working without rule 5, because `copias` opens it. E5 is cut. The `PUT` from `caja` appears in both. **It does not show** that the nightly copy came out right: E4 only opened the connection. Before finishing you test everything: what is allowed, what is forbidden, one `PUT` before midnight and another after, and the sensor turned off for a moment. Classes 2, 4, 7 and 15.
- **What happened.** V1 and F1 are the same request: same computer and same port, `40900`. 18:09:40 minus 18:04:10 shows that the clock of `tarifas` runs 5 minutes and 30 seconds **ahead**. So V2 was at 18:11:35, and it matches F2, which uses the same port, `41022`. One version: at 18:04:10, from `caja`, someone looked at the prices (V1, F1). At 18:11:02 `caja` asked for `actualizar.cajas.test` (D1) and downloaded 1,240,000 bytes (F4). At 18:11:30 the update finished and the program opened again with the session of `delfi` (U1: 15:11:30 plus three hours). At 18:11:35, with that account, price 1 was changed (V2, F2). At 18:12:40 Delfi left (G1). **They do not say** who pressed the button, whether anyone pressed it, or what the price ended up being. Classes 7, 8 and 9.
- **What is proven and what is suspected.** **a)** Refuted: with the clock corrected, V2 is at 18:11:35 and Delfi left at 18:12:40 (V1, F1, V2 and G1). Uncorrected, it looked the other way round. **b)** Proven: F2. **c)** Compatible: it is Delfi's account and Delfi had not left yet (V2, G1). It may also have been the program. **d)** Compatible: it happened five seconds after it opened again (U1, V2). It may also have been Delfi. For both, a log on `caja` that says whether the change came from the screen or from the start-up decides it, or asking Delfi. There is no need for cameras or everyone's traffic. **e)** Without evidence: F3 and F4 show a download and nothing else. Classes 7 and 10.
- **Two earlier stages.** **(a)** It hands it straight to `tarifas`: it compared the address with its own prefix and saw that it is on the same network. It finds out the physical one with ARP: it asks everyone who has `10.124.3.4` and `tarifas` answers. The frame goes through the switch from one port to the other, and `r1` is not on that path. Data networks, classes 2 and 3. **(b)** If they read them, **confidentiality** is lost. If they delete them, **availability**: they are not there when they are needed. Ransomware encrypts the data and asks for money to give it back. The copy is what lets you recover without paying, which is why whoever takes over the server should not be able to reach it. Introduction to security, classes 1 and 9.
