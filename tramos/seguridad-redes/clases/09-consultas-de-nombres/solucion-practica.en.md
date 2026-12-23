---
original: 2cfc7f991cd4
---
# A reference solution

The output comes from the lab. If yours says something else, yours is what counts: write it down and look for the cause.

## 1. What the guide asks for and what’s in the files

- **Are current queries enough?** No. The guide asks to capture “both current and historical DNS traffic”, so that you can investigate afterwards.
- **What are they matched with?** With the history of assignments, “such as a Dynamic Host Configuration Protocol (DHCP) lease history”. The current list won’t do: you need to know who had the address at each moment.
- **What is always logged?** The queries and answers for domains that the DNS service classified as malicious or unauthorized. Entries for known, safe domains can be removed before sending the log for analysis, but the guide recommends keeping a complete one.
- **Two hosts, one address:** `10.7.1.34`, by the `equipo` column and by the `mac`, which changes. **One host, two addresses:** `reparto`, which has the same `mac` in P3 and in P7.
- **The prediction.** What has to be checked is whose `10.7.1.34` was at the time of the query, not at the time of the warning.

**What this doesn’t show:** that the leases are complete. A host with an address typed in by hand doesn’t appear.

## 2. Seven matches and a round

`C05` is from 11:20:02 UTC. P3 runs from 07:52:48 to 12:31:05, local time: from 10:52:48 to 15:31:05 UTC. The query falls inside, so it was `reparto`. P6, the one for `tablet-ventas`, starts at 16:10:12 UTC, almost five hours later.

```text
C05 P3 203.0.113.80 F07 con
C01 P2 198.51.100.21 F01 con
C07 P1 203.0.113.80 ninguno
C09 P4 192.0.2.77 F19 sin
C10 P3 ninguna ninguno
C11 P6 192.0.2.44 F22 con
C14 P2 198.51.100.90 ninguno
```

- **C01.** The answer brought two addresses and the connection went to the second. Whoever looks only for the first finds `F09`, 43 minutes later. `check.sh` accepts it too, because it’s a later connection from the same host, but the first one is `F01`.
- **C07.** There are flows towards `203.0.113.80`, and none comes from `10.7.1.40`.
- **C09.** Three packets out, 180 bytes and nothing back. It’s an attempt.
- **C10.** `NXDOMAIN`: with no address there’s no flow to look for. At 14:50:09 UTC, `10.7.1.34` still belonged to `reparto`.
- **C11.** The same name as `C02` and the same source address, with another host: by then it was `tablet-ventas`. `F03` is earlier than this query.
- **C14.** `despacho` connected to that address (`F26`). `oficina`, which is the one that made this query, didn’t.

**The three sentences:**

- `C07`: “`agente` asked for `premio-sifones.example` and the sensor didn’t see it try to connect afterwards.” It isn’t known why it asked. One possible explanation is that it read a message with that link.
- `C09`: “`despacho` asked for `turnos-camion.example` and tried to connect, and the sensor saw no reply.” It isn’t known why.
- `C14`: “`oficina` asked for `hielo-seco.example` and the sensor didn’t see it try to connect.”

`C07` and `C14` have the same shape: a question with no attempt. `C09` goes one step further: there was an attempt and there was no reply.

**Round 3:**

```text
C104 P101 192.0.2.131 ninguno
C106 P104 ninguna ninguno
C107 P108 203.0.113.149 F109 con
C108 P106 192.0.2.56 F111 con
C109 P107 198.51.100.207 ninguno
```

The trap is `C109`. There’s a connection between `10.7.1.39` and `198.51.100.207`, `F103`, but it’s from the morning, when the address belonged to `laboratorio`. The query was made by `notebook-3`. In `C104` there’s a similar one: the connection exists and it’s from another address, `10.7.1.86`.

## 3. The timeline of the warning

Seven records are enough. You may have more, and for the leases the other end is fine too:

```text
hora,registro,que_muestra
01:10:04,P1,"agente receives 10.7.1.40 and has it until the evening"
10:52:48,P3,"reparto receives 10.7.1.34, and has it until 15:31:05"
11:20:02,C05,"10.7.1.34 asks for premio-sifones.example and receives 203.0.113.80"
11:20:03,F07,"10.7.1.34 sends 18 packets to 203.0.113.80"
11:20:03,F08,"22 packets come back, 21,480 IP bytes"
12:40:15,C07,"10.7.1.40 asks for the same name"
16:10:12,P6,"10.7.1.34 goes to tablet-ventas, until 20:40:30"
```

P1 started on the 17th at 22:10:04 local, which in UTC is already 01:10:04 on the 18th. The warning arrived at 16:00 local, 19:00 UTC: inside P6.

**A possible paragraph for the manager:**

> Two hosts asked for `premio-sifones.example`: `reparto`, at 8:20, and `agente`, at 9:40, local time. `reparto` connected one second later to the address it received, and traffic went both ways for 38 seconds. We saw no connection from `agente`. The sales tablet has the address `10.7.1.34` today, but at that time `reparto` had it: none of these logs links the tablet to the warning, so there’s no reason to wipe it. We don’t know who was using `reparto`, what was seen or whether a password was typed. The first thing is to check `reparto`, which now uses the address `10.7.1.35`, and to ask whoever had it.

**What this doesn’t show:** that `reparto` opened precisely that site. There’s at least one other name on `203.0.113.80`. What makes `premio-sifones.example` more likely is the query one second earlier.

## 4. Connections with no question

```text
sueltos F13 F15 F20
```

| Flow | Explanations that still stand | Data that would separate them |
| --- | --- | --- |
| F13, `visita` to `192.0.2.53`, port 853 | Encrypted DNS with a server the host has configured by its address; another program using that port | The host’s DNS settings, and who `192.0.2.53` belongs to |
| F15, `visita` to `203.0.113.80`, port 443 | It asked over encrypted DNS, four seconds earlier; it had the answer stored | The host’s own history or cache |
| F20, `despacho` to `198.51.100.44`, port 443 | Answer stored since yesterday; an address built into a program; encrypted DNS over port 443 | The queries from the 17th, and which program opened that connection |

- **`F09`** goes to `198.51.100.20`, which `oficina` received in `C01` 43 minutes earlier. The TTL was 3600, one hour: it could still use it. One question, two connections.
- **`F15`** doesn’t let you name the site. On `203.0.113.80` there’s `premio-sifones.example` and also `catalogo-vidrio.example` (`C06`), and there may be more. What holds is: “`visita` exchanged data with `203.0.113.80`, and we don’t know which name it asked for.”
- **If the answer was in the cache:** you can see the connection and you can’t see a new question. The name may be in an older query, as with `F09`, or in a log you no longer have.
- **If it used encrypted DNS with another server:** you can see the connection to that server, and you can’t see which name it asked for or what the answer was. If it’s over port 443, besides, the connection looks like any other.

**What this doesn’t show:** that there’s DNS in `F13`. 853 is the usual port, not a proof.

## 5. A burst and a series of long names

```text
rafaga P6
largos P1
```

The burst started at 17:12:05 UTC, 14:12:05 local: `10.7.1.34` was already `tablet-ventas`. The long series came from `agente`.

| | Burst | Long names |
| --- | --- | --- |
| What’s odd about it | 36 different names in 36 domains, meaningless, in 84 seconds, and none exists | 24 different names under a single domain, each with a 40-character label made of 0 to 9 and a to f |
| An ordinary cause | A program that uses random names to test whether the network makes up answers, or a resolver that blocks names and answers that they don’t exist | An antivirus that looks up each file’s hash. A SHA-1 hash is written with exactly 40 of those characters |
| A worrying cause | A program that generates names until it hits its owner’s | Data leaving piece by piece, written in the names |
| The first piece of data | Which program asked, on `tablet-ventas` | Which program asked, on `agente`, and who owns `fichas.example` |
| If it were the ordinary one | A known program, and the same shape on other hosts that have it | An installed antivirus with that service in its documentation. The labels are hashes of files on the host |
| If it were the worrying one | A program nobody installed, and new names every day. Perhaps one that does exist, with a connection right after | A domain nobody recognizes, and labels that don’t match any file |

Your causes may be different. They’re good if they explain the numbers and if the data you ask for would give a different result in each case. Chromium’s test, for example, isn’t enough: it asks for three names, and here there are 36.

- **`127.0.0.2`** isn’t for connecting: it’s an answer with an agreed meaning, such as “this hash is on my list”. That’s how, for example, the service linked in reading 3 answers.
- **Did nothing leave?** That doesn’t hold for the long one. If the resolver asked outside, the owner of `fichas.example` received the 24 whole names, whether they’re hashes or pieces of something else. In the burst questions went out too, to the servers that answered that those names don’t exist. What changes is that there isn’t a single owner there gathering the pieces.

**What this doesn’t show:** which of the two columns happened. With these files it can’t be known.

## 6. The snail farm

| | Verdict | Why |
| --- | --- | --- |
| 1 | It’s wrong | The only flow towards `192.0.2.120` is iii, from 15:20:31 UTC, 12:20:31 local. At that time the address belonged to `notebook-visita` |
| 2 | It holds | Query 3 and lease b |
| 3 | It’s wrong | iii is three packets out and there’s no way back. Nothing arrived from that address |
| 4 | Evidence is missing | No table shows which other servers `sala-cria` talked to |
| 5 | Evidence is missing | You can see what was asked, not which program it was |
| 6 | Evidence is missing | The queries before 11:00 UTC were deleted, and a host with encrypted DNS wouldn’t appear |
| 7 | It’s wrong | Flows i and ii are from 12:10 **UTC**, 9:10 local. At 12:10 local, 15:10 UTC, there are none |
| 8 | It holds | Query 2, lease a, flows i and ii |

- **Point 4.** Two more explanations: `sala-cria` asked before 11:00 UTC and kept the answer, because that name’s TTL is one day; or the program has the address built in. What would separate them is that host’s other flows, which you weren’t given, and the program’s settings.
- **Point 5.** In the burst there were 36 different names in 36 domains. Here it’s **one** name, from the farm’s own network, repeated every 30 seconds. It looks more like a program searching for a host whose name changed.
- **Point 1, rewritten:** “`empaque` asked for `recetas-mar.example` at 8:58, local time, and the sensor didn’t see it connect to the address it received.”

## The sums from the readings

**Block 2, the candle workshop.** K7 runs from 15:45:00 to 21:00:00 UTC. 15:20:10 UTC falls in K4: `pedidos` asked. 16:20:10 UTC falls in K7: `horno-2` asked. Without converting, 15:20 seems to fall in K7, and the first question would be blamed on `horno-2`.

**Block 3, the 200 names.** Not having connected to anyone isn’t enough to close the case: if the resolver asked outside, the names have already reached the owner of `respaldo.example`. They may be a backup that uses that service, an antivirus or data leaving. The first piece of data is which program made the queries and who owns that domain.
