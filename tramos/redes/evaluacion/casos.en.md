---
original: 20e101178af0
---

# Cases to validate yourself in Data networks

Two cases, each with its variant. All of them are **fictional** and none comes from the classes: they mix what you saw throughout the stage. No case tells you which class applies. Choosing it is part of the work.

**They are solved on paper.** The plans, rules and captures are **prepared**: we wrote them for the case and they do not come from a network we built. The captures are condensed, with one packet per line. You do not need to open a terminal or touch a real network. The machines in the cases double the wait between one repeat and the next; others may repeat at other moments. The addresses are private or reserved for documentation, and the names end in `.test`.

## How to use them

1. **Answer.** Choose a case (A or B) and answer it **without notes, without searching and without help**, in writing or out loud while recording yourself. Keep what you answered, including the calculations. Allow between 45 and 70 minutes to answer and about 20 to compare; this is an estimate, not a limit. You can take a break after question 3.
2. **Write down your confidence.** Before comparing, put from 1 (very little) to 5 (a lot) on each question.
3. **Compare and tick.** In “To compare”, first read only the new fact for question 5. Stop there and write whether you were right, why, and what that fact does not show. Then read the rest and tick the [checklist](lista.md) with your sentence or calculation next to each box.
4. **Another day, the variant.** Without looking at the earlier work, solve the variant of the same case (A2 or B2) and repeat steps 2 and 3. The way the parts relate to each other changes: do not expect the same answer.

If a criterion stays at “not yet”, the checklist says what to review and how to go on. The [examiner](examinador.md) is optional: a text to paste into your own assistant, which gives you a practice oral with new cases and does not decide whether you passed.

Each case has six questions, one per criterion on the checklist. Anything you need that was not covered in the classes is explained in the case.

**To read the rules.** They belong to the router's `forward` chain. They are read from top to bottom, the first one that matches decides and, if none matches, the `drop` policy discards without telling anyone. Every router in this kit keeps track of the connections it has let through.

---

## Case A · The cellar warning

A cheese dairy watches the temperature of its cellar. `sonda` measures it. Two screens, `tablero` and `visor`, each open a TCP connection to `sonda` when they are switched on and leave it open. They send nothing else: they wait. When the temperature goes out of range, `sonda` sends a 48-byte warning over each open connection. While it receives no warnings, the screen says “No warnings”, and nothing else.

| Network | Prefix | Router | Who is there |
|---|---|---|---|
| `sala` | `172.30.8.0/23` | `r1`, `172.30.8.1` | `tablero`, `172.30.8.40`; `visor`, `172.30.9.25` |
| `cava` | `172.30.10.0/25` | `r1`, `172.30.10.1` | `sonda`, `172.30.10.90` |

The machines use `r1` as their router and have the right address and prefix. What is planned is a single row: **`sala` opens connections to `sonda`, TCP 8600. Nothing else crosses.**

The rules on `r1`, with a `drop` policy:

```text
1  ct state established,related accept
2  iifname "sala" ip saddr 172.30.8.0/24 ip daddr 172.30.10.90 tcp dport 8600 accept
```

`r1` is configured to forget a connection after 600 seconds without a single packet. If a packet that is not a SYN belongs to a connection it has already forgotten, it treats the packet as new.

Today both screens were switched on at 05:30. The log on `sonda` says it sent three warnings: at 05:33, at 05:40 and at 06:12. `tablero` showed the first two. `visor` showed none. During the third, someone was capturing TCP 8600 on both interfaces of `r1`. This is **everything** seen between 06:12:00 and 06:12:10. The sequence numbers are relative to the start of each connection.

```text
Capture 1, on r1, interface cava
06:12:00.000  172.30.10.90:8600 > 172.30.8.40:51844  [P.]  seq 97:145, ack 1, 48 bytes
06:12:00.200  172.30.10.90:8600 > 172.30.8.40:51844  [P.]  seq 97:145, ack 1, 48 bytes
06:12:00.600  172.30.10.90:8600 > 172.30.8.40:51844  [P.]  seq 97:145, ack 1, 48 bytes
06:12:01.400  172.30.10.90:8600 > 172.30.8.40:51844  [P.]  seq 97:145, ack 1, 48 bytes
06:12:03.000  172.30.10.90:8600 > 172.30.8.40:51844  [P.]  seq 97:145, ack 1, 48 bytes
06:12:06.200  172.30.10.90:8600 > 172.30.8.40:51844  [P.]  seq 97:145, ack 1, 48 bytes

Capture 2, on r1, interface sala
06:12:02.000  172.30.9.25:40112 > 172.30.10.90:8600  [S]  seq 0, 0 bytes
06:12:03.000  172.30.9.25:40112 > 172.30.10.90:8600  [S]  seq 0, 0 bytes
06:12:05.000  172.30.9.25:40112 > 172.30.10.90:8600  [S]  seq 0, 0 bytes
06:12:09.000  172.30.9.25:40112 > 172.30.10.90:8600  [S]  seq 0, 0 bytes
```

And two `ss` outputs, at 06:12:05. On an open connection, `Send-Q` is the number of bytes sent that the other side has not acknowledged yet.

```text
On sonda
State   Send-Q  Local               Peer
LISTEN  128     0.0.0.0:8600        0.0.0.0:*
ESTAB   48      172.30.10.90:8600   172.30.8.40:51844

On tablero
State   Send-Q  Local               Peer
ESTAB   0       172.30.8.40:51844   172.30.10.90:8600
```

At the dairy they propose:

- Beto: “`tablero` is connected, `ss` says so. The problem is `sonda`.”
- Carmen: “Have `r1` accept everything that comes from `cava`: `iifname "cava" accept`.”
- Dami: “Restart the screens every morning.”

1. **The planned path.** Which network is each screen on? Work out the prefix. Follow the SYN from `visor` and the 05:40 warning to `tablero`: who the frame is handed to and which rule on `r1` decides each one.
2. **What the evidence shows.** What does each capture say and where was it taken? What do the `48` and the `ESTAB` in the `ss` outputs show, and what does the `ESTAB` on `tablero` not prove? Separate what can be seen from what you deduce.
3. **Where it breaks.** Both screens say the same. How far does the thing each one is missing get? Which stretch or machine is ruled out, and with which observation?
4. **Two causes and one test.** The 06:12 warning did not appear on `tablero`. Compare at least two causes and say which observation separates them, with the result each would give. Why did the 05:33 and 05:40 ones arrive? What fact is missing to prove it?
5. **A change and a prediction.** At 08:00 they change only rule 2, which now says `172.30.8.0/23`, and restart the programs on both screens. They will send one test warning at 08:05 and another at 08:40, and no others. Before reading “To compare”, write down which screen will show each one, and why. Then say what other change is needed.
6. **Only what was planned.** Say what each proposal achieves and what it does not, and what it lets through that it should not. Write the minimum permission that meets the whole planned row: where from, where to and which port. Which test has to keep failing after the fix, and with which control do you know it fails because of the filter?

### To compare (A)

**New fact, also prepared.** Both screens connect at 08:00:30. The 08:05 warning appears on both. The 08:40 one, on neither. At 09:00 they change the program on `sonda`: it now sends a short “still here” message over each connection every 5 minutes. They restart everything, and a test warning at 09:45 appears on both.

Were you right? Explain the match or the difference, and what these facts do not show. **Write it before reading on.**

- **The planned path.** `172.30.8.0/23` goes from `172.30.8.0` to `172.30.9.255`: both screens are on `sala`. `sonda` is on another network, so `visor` hands the frame to `r1`, with the physical address of `r1` and the IP of `sonda`. It is a new SYN and rule 2 would be the one for it. But that rule says `/24`, which ends at `172.30.8.255`: `172.30.9.25` is left out and the policy decides. The 05:40 warning goes the opposite way, from `sonda` to `r1` and from `r1` to `tablero`. Rule 1 decides it, because it belongs to a connection that `tablero` opened and `r1` remembered. Classes 2, 3, 4 and 14.
- **What the evidence shows.** Capture 1: `sonda` sends the third warning (bytes 97 to 144; the first two took up 1 to 96) and repeats it five times, with a wait that doubles: 0.2, 0.4, 0.8, 1.6 and 3.2 seconds. No acknowledgement comes back. Capture 2: `visor` asks to open and repeats the SYN after 1, 3 and 7 seconds. The `48` agrees: it is one unacknowledged warning. On `sonda` there is no line for `visor`. The `ESTAB` on `tablero` says that **it** has not learned of any close. It does not prove that the path still works: on a silent connection, one end does not notice that the middle has stopped passing traffic. Classes 8, 9 and 16.
- **Where it breaks.** Both breaks are at `r1`, in opposite directions. The warning for `tablero` comes in through `cava` and does not go out through `sala`. The SYN from `visor` comes in through `sala` and does not go out through `cava`. `visor` never had a connection, and its screen says “No warnings” all the same. `sonda` is ruled out for the third warning: it sent it, and you can see it on `cava`. So is the cable between `visor` and `r1`: its SYN arrives. Classes 15 and 16.
- **Two causes and one test.** The same symptom could come, among others, from `r1` discarding the warning or from the program on `tablero` being stuck. The capture on `sala` separates them: with the program stuck you would see the warning go out towards `tablero`, and also the acknowledgement come back, since the system sends it and not the program. Nothing goes out. That leaves `r1`. The cause that fits is the forgetting. Between 05:30 and 05:33, 3 minutes went by, and until 05:40, another 7: less than 10. Between 05:40 and 06:12, 32 went by: `r1` forgot the connection at 05:50. The warning is not a known reply, so rule 1 does not apply. Nor does it come from `sala`, so rule 2 does not either. **What is missing** is seeing it forget: the list of connections on `r1` before 06:12 (`conntrack -L`) or a log of what the policy discarded. Classes 9, 14 and 16.
- **A change and a prediction.** With the rule corrected, `visor` connects. At 08:05 less than 5 minutes have gone by since they opened: the warning reaches both. At 08:40, 35 have gone by: it reaches neither. Fixing the first fault on `visor` exposed the second, which `tablero` already had. The other change has to stop 600 seconds going by in silence, or stop it mattering: a periodic message from either side, TCP keepalives at intervals under 10 minutes, a longer time before forgetting, or having the screens ask now and then. With the longer time you have to choose a number, and it can happen again. It **does not show** what `r1` did inside, or that the screens would tell you if `sonda` were switched off: “No warnings” does not tell a quiet cellar from a dead connection. Classes 9, 14 and 16.
- **Only what was planned.** Beto relies on an output that does not prove that, and capture 1 shows that `sonda` did send. Carmen's proposal would get the warnings to `tablero`, and does not repair `visor`. It also lets any machine on `cava` start any connection towards `sala`, and that is not in the table. A smaller version (`ip saddr 172.30.10.90 tcp sport 8600`) opens less, but whoever sends chooses the source port, so it is not only what was planned either. Dami's renews the connections and lasts until the first 10 minutes of silence. The minimum permission: `iifname "sala" ip daddr 172.30.10.90 tcp dport 8600 accept`. With `ip saddr 172.30.8.0/23` it is just as good. One thing that has to keep failing, for example, is `visor` opening TCP 22 on `sonda`. The control: the same request from `cava` itself, to know something listens there, or the two captures, where the SYN comes in through `sala` and does not go out. A test that starts on `cava` also counts. Classes 14 and 15.

---

## Case A2 · Variant (another day)

In a wine shop, `caja` and `pizarra` connect to the orders program, on `pedidos`, TCP 7350. Today both show “No connection to orders”. Yesterday they worked.

| Network | Prefix | Routers | Who is there |
|---|---|---|---|
| `salon` | `10.66.16.0/21` | `r1`, `10.66.16.1`; `r2`, `10.66.16.2` | `caja`, `10.66.21.12`; `pizarra`, `10.66.18.30` |
| `deposito` | `10.66.40.0/24` | `r1`, `10.66.40.1`; `r2`, `10.66.40.2` | `pedidos`, `10.66.40.14` |

**Both routers are joined to both networks.** Until yesterday `r2` was used. It will be removed at the end of the month, so last night they changed the DHCP for `salon`: from today it hands out `r1` as the router. `r2` is still on. The configuration of `pedidos` was set by hand and nobody touched it. Its routing table:

```text
10.66.40.0/24   connected
0.0.0.0/0       via 10.66.40.2
```

What is planned is a single row: **`salon` opens connections to `pedidos`, TCP 7350. Nothing else crosses.** The rules, with a `drop` policy on both routers:

```text
On r1
1  ct state established,related accept
2  iifname "salon" ip saddr 10.66.20.0/22 tcp dport 7350 reject with tcp reset
3  iifname "salon" ip daddr 10.66.40.14 tcp dport 7350 accept

On r2
1  ct state established,related accept
2  iifname "salon" ip daddr 10.66.40.14 tcp dport 7350 accept
```

Rule 2 on `r1` dates from when visitors used that range. Visitors now have another network. `r1` and `r2` tell each other nothing: each one remembers only the connections it saw go by.

Someone captures TCP 7350 on two machines, at the same time, and asks both screens to try again. This is everything seen in 5 seconds. In capture 1 each line starts with the physical addresses, from whom to whom. The ones on the `deposito` network are: `00:00:5e:00:53:12`, `r1`; `00:00:5e:00:53:22`, `r2`; `00:00:5e:00:53:4e`, `pedidos`.

```text
Capture 1, on pedidos
10:20:00.000  ..:53:12 > ..:53:4e  10.66.18.30:45210 > 10.66.40.14:7350  [S]   seq 5000
10:20:00.000  ..:53:4e > ..:53:22  10.66.40.14:7350 > 10.66.18.30:45210  [S.]  seq 900, ack 5001
10:20:01.000  ..:53:12 > ..:53:4e  10.66.18.30:45210 > 10.66.40.14:7350  [S]   seq 5000
10:20:01.000  ..:53:4e > ..:53:22  10.66.40.14:7350 > 10.66.18.30:45210  [S.]  seq 900, ack 5001
10:20:03.000  ..:53:12 > ..:53:4e  10.66.18.30:45210 > 10.66.40.14:7350  [S]   seq 5000
10:20:03.000  ..:53:4e > ..:53:22  10.66.40.14:7350 > 10.66.18.30:45210  [S.]  seq 900, ack 5001

Capture 2, on caja
10:20:02.000  10.66.21.12:39004 > 10.66.40.14:7350  [S]   seq 7100
10:20:02.001  10.66.40.14:7350 > 10.66.21.12:39004  [R.]  seq 0, ack 7101
```

And `ss` on `pedidos`, at 10:20:02:

```text
State     Local              Peer
LISTEN    0.0.0.0:7350       0.0.0.0:*
SYN-RECV  10.66.40.14:7350   10.66.18.30:45210
```

At the wine shop they propose:

- Fabi: “`caja` gets a refusal that comes from `10.66.40.14`. The orders program is closed.”
- Gael: “Set the policy on `r2` to `accept` until it is removed.”
- Hebe: “Have DHCP hand out `r2` again.”

1. **The planned path.** Which network is each screen on, and which of the two falls in `10.66.20.0/22`? Do the calculations. Follow the SYN from `pizarra` and the SYN+ACK that answers it: which machine each one hands the frame to.
2. **What the evidence shows.** What does each capture say? The RST claims to come from `10.66.40.14`: who sent it, and which fact tells you? Say something that one of the outputs does not prove. Separate what can be seen from what you deduce.
3. **Where it breaks.** Both screens say the same. How far does each one's attempt get? Which stretch or machine is ruled out, and with which observation?
4. **Two causes and one test.** `pizarra` receives nothing. Compare at least two causes and say which observation separates them, with the result each would give. Why did it work yesterday with the same `r2`? What fact is missing to prove it?
5. **A change and a prediction.** At 11:00 they delete only rule 2 on `r1`. At 11:10, in addition, they change the default route on `pedidos` to `10.66.40.1`. Before reading “To compare”, write down what will happen to each screen after each change, and what a capture on `caja` will show at 11:05, and where your prediction comes from.
6. **Only what was planned.** Say what each proposal achieves and what it does not, and what it lets through that it should not. What changes if rule 2 on `r1` is deleted: does it allow anything that was not planned? Write down what stays allowed: where from, where to and which port. Which test has to keep failing at the end, and with which control?

### To compare (A2)

**New fact, also prepared.** At 11:05, both screens still say “No connection to orders”. The capture on `caja`:

```text
11:05:00.000  10.66.21.12:39020 > 10.66.40.14:7350  [S]   seq 2600
11:05:01.000  10.66.21.12:39020 > 10.66.40.14:7350  [S]   seq 2600
11:05:03.000  10.66.21.12:39020 > 10.66.40.14:7350  [S]   seq 2600
```

At 11:12, both screens connect.

Were you right? Explain the match or the difference, and what these facts do not show. **Write it before reading on.**

- **The planned path.** `10.66.16.0/21` goes from `10.66.16.0` to `10.66.23.255`: both are on `salon`. `10.66.20.0/22` goes from `10.66.20.0` to `10.66.23.255`: `caja` falls inside and `pizarra` does not. The SYN from `pizarra` goes to `r1`, which accepts it with rule 3 and hands it to `pedidos`. For `pedidos`, `10.66.18.30` is on another network, so it answers through its default route: `r2`. The way there and the way back use different routers. Classes 2, 3 and 4.
- **What the evidence shows.** Capture 1: the SYN from `pizarra` arrives from the physical address of `r1`, and `pedidos` answers towards that of `r2`. In those 5 seconds **nothing** from `caja` appears. Capture 2: `caja` sends a SYN and receives an RST. Since that SYN did not reach `pedidos`, `pedidos` did not send the RST, even though it carries its address. Rule 2 on `r1` does exactly that, and `r1` is the router `caja` uses: that it was `r1` is deduced from both things together. The numbers in the RST do not help: `seq 0` and an `ack` of the SYN plus one are what anyone's would have. `ss` confirms it: the program is listening. Capture 1 does not prove that the reply to `pizarra` left `r2`: it shows only that `pedidos` sent it there. Classes 3, 8 and 16.
- **Where it breaks.** The attempt from `caja` ends at `r1`, on the way there. The one from `pizarra` reaches `pedidos` and breaks on the way back, after leaving towards `r2`. That is why `ss` shows it as `SYN-RECV`: `pedidos` answered and is waiting for the last step. For `pizarra`, the way there is ruled out, and so is `pedidos`, which answered. Classes 8 and 16.
- **Two causes and one test.** The silence at `pizarra` could come from the SYN not arriving, from `pedidos` not answering or from the reply getting lost. The capture on `pedidos` rules out the first two. What is left is why it gets lost. The rules give one cause: `r2` never saw the SYN, so to it that SYN+ACK does not belong to a known connection, rule 1 does not apply and it discards it. Yesterday it worked because the way there also went through `r2`. **What is missing** is a capture on both interfaces of `r2`: if the SYN+ACK comes in through `deposito` and does not go out through `salon`, `r2` stopped it; if it does not come in, it was lost earlier; if it goes out, you have to keep looking on `salon`. Classes 4, 14 and 16.
- **A change and a prediction.** Without rule 2, the SYN from `caja` passes with rule 3 and reaches `pedidos`. The reply leaves through `r2` and gets lost, just like the one for `pizarra`. `caja` goes from refusal to silence, and nothing changes on the screen. It is not a step back: now it gets further. With the route through `r1`, the way there and the way back go through the same router and both connect. In the opposite order, at 11:00 `pizarra` would have connected and `caja` would have gone on being refused. It **does not show** what `r2` did with the replies: only that avoiding it was enough. Classes 4, 14 and 16.
- **Only what was planned.** Fabi confuses the address the RST carries with who sent it. Gael's proposal removes the discard on `r2`, but accepts everything that crosses there, and `caja` is still refused. Hebe's **works** for both without touching anything else, once the machines on `salon` renew: it is valid as a temporary fix, and it expires at the end of the month along with `r2`. Deleting rule 2 allows nothing outside the table: `caja` is on `salon`, and rule 3 already names the destination and the port. Changing the route on `pedidos` only for `10.66.16.0/21` also counts. One thing that has to keep failing, for example, is `pizarra` opening TCP 22 on `pedidos`. The control: the same request from `deposito`, or seeing on `r1` that the SYN comes in and does not go out. Classes 14 and 15.

---

## Case B · Exactly eight seconds

At a sailing school, the students' records are at `https://fichas.vela.test/`. The page opens fine, but from `aula` it is slow. It takes the same time every time.

| Network | IPv4 | IPv6 | Who is there |
|---|---|---|---|
| `aula` | `192.168.84.0/24` | `2001:db8:84::/64` | `puesto`, `192.168.84.70` and `2001:db8:84::70` |
| `servicios` | `192.168.93.0/24` | `2001:db8:93::/64` | `nombres`, the DNS, `192.168.93.6`; `fichas`, `192.168.93.20` and `2001:db8:93::20` |

`r1` joins the two networks and has the address ending in 1 on each. What is planned:

| From | To | Protocol and port | Over |
|---|---|---|---|
| `aula` | `nombres` | UDP and TCP 53 | IPv4 |
| `aula` | `fichas` | TCP 443 | IPv4 **and** IPv6 |

Nothing else crosses. The rules on `r1`, in an `inet` table, with a `drop` policy:

```text
1  ct state established,related accept
2  iifname "aula" ip daddr 192.168.93.6 meta l4proto { tcp, udp } th dport 53 accept
3  iifname "aula" ip daddr 192.168.93.20 tcp dport 443 accept
```

There are also ICMPv6 rules that play no part in the case. The DHCP for `aula` hands out two name servers, in this order: `192.168.93.5` and `192.168.93.6`.

How `puesto` behaves: it asks the first name server and, if it gets no answer within 5 seconds, it asks the second. The program that opens the page tries IPv6 first and, if it has not connected within 3 seconds, goes on with IPv4. Its log, from just now:

```text
name resolved          5.006 s
connection open        8.008 s
certificate accepted   8.020 s
page complete          8.061 s
```

Two captures of the same request, with everything seen on ports 53 and 443 until the connection opened. Time is counted from the start.

```text
Capture 1, on puesto
0.000  192.168.84.70:40100 > 192.168.93.5:53    A? fichas.vela.test.
0.000  192.168.84.70:40100 > 192.168.93.5:53    AAAA? fichas.vela.test.
5.005  192.168.84.70:41200 > 192.168.93.6:53    A? fichas.vela.test.
5.005  192.168.84.70:41200 > 192.168.93.6:53    AAAA? fichas.vela.test.
5.006  192.168.93.6:53 > 192.168.84.70:41200    A 192.168.93.20
5.006  192.168.93.6:53 > 192.168.84.70:41200    AAAA 2001:db8:93::20
5.007  [2001:db8:84::70]:50010 > [2001:db8:93::20]:443   [S]
6.007  [2001:db8:84::70]:50010 > [2001:db8:93::20]:443   [S]
8.007  192.168.84.70:50020 > 192.168.93.20:443  [S]
8.008  192.168.93.20:443 > 192.168.84.70:50020  [S.]
8.008  192.168.84.70:50020 > 192.168.93.20:443  [.]

Capture 2, on r1, interface servicios
5.005  192.168.84.70:41200 > 192.168.93.6:53    A? fichas.vela.test.
5.005  192.168.84.70:41200 > 192.168.93.6:53    AAAA? fichas.vela.test.
5.006  192.168.93.6:53 > 192.168.84.70:41200    A 192.168.93.20
5.006  192.168.93.6:53 > 192.168.84.70:41200    AAAA 2001:db8:93::20
8.007  192.168.84.70:50020 > 192.168.93.20:443  [S]
8.008  192.168.93.20:443 > 192.168.84.70:50020  [S.]
8.008  192.168.84.70:50020 > 192.168.93.20:443  [.]
```

At the school they propose:

- Iris: “The `fichas` server is slow. It has to be replaced.”
- Juani: “Delete the AAAA record for `fichas.vela.test`.”
- Kim: “Have `r1` accept all the IPv6 that comes in through `aula`.”

1. **The planned path.** If everything worked as the table says, which packets would cross `r1` to open the page, in what order, and which rule would decide each one? Who does `puesto` hand the frames for `nombres` to, and why?
2. **What the evidence shows.** Where do the 8 seconds go? Do the calculation with the log. What does capture 2 show that you did not know from capture 1, and what does it not prove? Separate what can be seen from what you deduce.
3. **Where it breaks.** There is more than one wait. How far does the thing being waited for get in each one? Which stretch or machine is ruled out, and with which observation?
4. **Two causes and one test.** The IPv6 SYN gets no answer. Compare at least two causes and say which observation separates them, with the result each would give. What fact is missing to promise that a single change repairs it?
5. **A change and a prediction.** They correct only the DHCP, which now hands out `192.168.93.6` and nothing else, and restart `puesto`. Before reading “To compare”, write down how long the connection will take to open and where the number comes from. Also write how long it would take if they had repaired only the IPv6 part instead.
6. **Only what was planned.** Say what each proposal achieves and what it does not, and what it lets through that it should not. Write the minimum rule that is missing. Which test has to keep failing afterwards, and with which control?

### To compare (B)

**New fact, also prepared.** With the DHCP corrected and `puesto` restarted:

```text
name resolved          0.002 s
connection open        3.004 s
page complete          3.058 s
```

Then they add a rule for IPv6 on `r1`, without touching anything else:

```text
name resolved          0.002 s
connection open        0.004 s
page complete          0.057 s
```

Were you right? Explain the match or the difference, and what these facts do not show. **Write it before reading on.**

- **The planned path.** `puesto` compares the destination with its prefix: `192.168.93.6` is not in `192.168.84.0/24`, so it hands the frame to `r1`. The A and AAAA questions to `nombres` cross (rule 2), and their answers (rule 1). Then the IPv6 SYN towards `fichas`, which is in the table and **has no rule**: rule 3 says `ip daddr`, which is IPv4 only. If it connects over IPv6, IPv4 is not needed. Classes 3, 4, 6, 11 and 14.
- **What the evidence shows.** It takes 5.006 seconds to get the name and 3.002 more to connect: 5.006 + 3.002 = 8.008. From there to the complete page, 0.053 seconds. The two long stretches match the two waits on `puesto`: 5 and 3. Capture 1 shows what left `puesto` and what got no answer. Capture 2 adds that neither the questions to `.5` nor the IPv6 SYNs went out towards `servicios`. That `r1` discarded them is deduced: neither capture looks at its `aula` interface. Nor does capture 2 prove that `fichas` works over IPv6. Classes 9, 11 and 16.
- **Where it breaks.** Both waits break before `servicios`. The first is for a name server that appears neither in the plan nor in the rules. The second, for the version of the protocol that is missing from the rules. They do not hide each other: they add up, because one starts when the other ends. `fichas` is ruled out as the cause of the delay: over IPv4 it answered in a millisecond. Classes 11 and 16.
- **Two causes and one test.** That silence could come from the missing rule, from `r1` not forwarding IPv6 or from `fichas` not answering over IPv6. Capture 2 rules out the third as the cause of this silence: the SYN never went out towards `fichas`. A capture on the `aula` interface of `r1` would say whether the SYN got that far: if it does not arrive, the problem is earlier. That the rule is missing can be read in the list. **What is missing** is knowing whether, with the rule in place, the rest works: whether IPv6 forwarding is turned on at `r1`, and whether `fichas` listens on `[::]:443` and knows the way back to `2001:db8:84::/64`. So far nobody has seen that. Classes 6, 14, 15 and 16.
- **A change and a prediction.** Without the wait for the name, the 3 seconds of IPv6 remain: about **3**. The other way round, repairing only IPv6, the 5 for the name would remain: about **5**. With both, almost nothing. If you predicted 8 because “the cause was the other one”, that is the idea of the case: two waits that add up are repaired separately and each fix removes its own. The second result shows that forwarding and `fichas` did work over IPv6. It **does not show** that the other machines on `aula` are fine already: each one keeps the old servers until it renews. Classes 10, 11 and 16.
- **Only what was planned.** Iris's idea has no support: the server answered the SYN in a millisecond and delivered the page in 53. Juani's removes the 3 seconds and leaves the 5, and the IPv6 row of the table is still not met: it hides the fault. It may help while the rule is being corrected. Kim's removes the 3 seconds and lets `aula` reach any port on any machine on `servicios` over IPv6. The minimum rule: `iifname "aula" ip6 daddr 2001:db8:93::20 tcp dport 443 accept`. One thing that has to keep failing, for example, is TCP 22 on `fichas` **over IPv6**. The control: that TCP 443 works along the same path, and that 22 answers from `servicios`. Allowing `192.168.93.5` repairs nothing: the name server is `.6`. Classes 14 and 15.

---

## Case B2 · Variant (another day)

A bookbinding workshop takes orders at `https://encargos.tapas.test/`. From the street it opens. From inside, on `banco` and on `ventas`, the browser waits and says “took too long to respond”.

| Network | Prefix | Router | Who is there |
|---|---|---|---|
| `taller` | `192.168.150.0/24` | `r1`, `192.168.150.1` | `banco`, `192.168.150.21`; `web`, `192.168.150.80` |
| `mostrador` | `192.168.151.0/24` | `r1`, `192.168.151.1` | `ventas`, `192.168.151.30` |
| `fuera` | | `r1`, `203.0.113.118` | internet |

There is no IPv6. For everyone, DNS says that `encargos.tapas.test` is `203.0.113.118`, the public address of `r1`. `r1` changes the **destination** of whatever arrives at that address on TCP 443, wherever it comes in, and puts `192.168.150.80`. It does not change the source. It does this before looking at the rules. For the replies that **go through it**, it undoes the change.

The rules on `r1`, with a `drop` policy:

```text
1  ct state established,related accept
2  iifname { "fuera", "taller" } ip daddr 192.168.150.80 tcp dport 443 accept
3  iifname { "taller", "mostrador" } oifname "fuera" accept
```

In rule 2, someone added the `"taller"` part yesterday to see whether `banco` would open the page. It changed nothing. What is planned: **`fuera`, `taller` and `mostrador` open the page on `web`, TCP 443; `taller` and `mostrador` go out to the internet. Nothing else crosses.**

Three TCP captures, while `banco` and `ventas` try once each. This is everything seen in the first 2 seconds:

```text
Capture 1, on banco
0.000  192.168.150.21:52100 > 203.0.113.118:443   [S]   seq 4000
0.001  192.168.150.80:443 > 192.168.150.21:52100  [S.]  seq 701200300, ack 4001
0.001  192.168.150.21:52100 > 192.168.150.80:443  [R]   seq 4001
1.000  192.168.150.21:52100 > 203.0.113.118:443   [S]   seq 4000
1.001  192.168.150.80:443 > 192.168.150.21:52100  [S.]  seq 716825300, ack 4001
1.001  192.168.150.21:52100 > 192.168.150.80:443  [R]   seq 4001

Capture 2, on r1, interface mostrador
0.000  192.168.151.30:47000 > 203.0.113.118:443   [S]   seq 6200
1.000  192.168.151.30:47000 > 203.0.113.118:443   [S]   seq 6200

Capture 3, on r1, interface taller
0.000  192.168.150.21:52100 > 203.0.113.118:443   [S]   seq 4000
0.000  192.168.150.21:52100 > 192.168.150.80:443  [S]   seq 4000
1.000  192.168.150.21:52100 > 203.0.113.118:443   [S]   seq 4000
1.000  192.168.150.21:52100 > 192.168.150.80:443  [S]   seq 4000
```

The certificate on `web` is valid for `encargos.tapas.test` and for no other name or address. At the workshop they propose:

- Lu: “There is an RST in the capture on `banco`. `web` is refusing.”
- Mora: “Use `https://192.168.150.80/` from inside.”
- Nico: “Have `r1` accept everything that comes in through `mostrador`.”

1. **The planned path.** Follow the SYN from `banco` and the reply from `web`: who each one hands the frame to, and why. Which addresses does the packet carry before and after `r1`? Do the same with the SYN from `ventas`, up to the rule that decides it.
2. **What the evidence shows.** What does each capture say? Who sends the RST and why? What is absent from capture 3, and what does that tell you? Say something that one of the captures does not prove. Separate what can be seen from what you deduce.
3. **Where it breaks.** Both browsers say the same. How far does each one's attempt get? Which stretch or machine is ruled out, and with which observation?
4. **Two causes and one test.** Compare at least two causes for the message on `ventas` and say which observation separates them, with the result each would give. What fact is missing to promise that, once that is fixed, `ventas` will open the page?
5. **A change and a prediction.** The internal DNS now says that `encargos.tapas.test` is `192.168.150.80`, only for `taller` and `mostrador`. Nobody touches `r1`. Before reading “To compare”, write down what will happen on `banco` and on `ventas`, and what a capture on the `mostrador` interface will show, and where your prediction comes from. Then say what other change is needed.
6. **Only what was planned.** Say what each proposal achieves and what it does not, and what it lets through that it should not. Write what rule 2 should become with the internal DNS already changed, without permissions that are not used. Which test has to keep failing at the end, and with which control?

### To compare (B2)

**New fact, also prepared.** With the new answer for the name, and after closing and opening both browsers, `banco` opens the page. `ventas` is still waiting. On `r1`, interface `mostrador`:

```text
0.000  192.168.151.30:47010 > 192.168.150.80:443  [S]   seq 3100
1.000  192.168.151.30:47010 > 192.168.150.80:443  [S]   seq 3100
```

Then they change rule 2 so that it names `mostrador`, and `ventas` opens the page.

Were you right? Explain the match or the difference, and what these facts do not show. **Write it before reading on.**

- **The planned path.** `203.0.113.118` is not in `192.168.150.0/24`: `banco` hands the SYN to `r1`. `r1` changes the destination to `192.168.150.80`, rule 2 accepts it and it goes back out **through the same interface**, still with `192.168.150.21` as its source. `web` sees a source on its own network and answers `banco` directly, without going through `r1`. Nobody undoes the change. The SYN from `ventas` also goes to `r1` and also has its destination changed, but it comes in through `mostrador`. Rule 2 does not apply. Nor does rule 3, because it is going to `taller` and not to `fuera`. The policy decides. Classes 3, 4 and 14.
- **What the evidence shows.** Capture 1: `banco` spoke to `203.0.113.118` and `192.168.150.80` answers. It has no connection with that address, so the RST is sent by **`banco` itself**: it is the source of that packet, in a capture taken on it, and its `seq` is the `ack` it had just received. Then it repeats the SYN, because what it was waiting for did not arrive. Capture 3: the SYN from `banco` appears twice, before and after the change of destination. The reply from `web` is absent, because it did not go through `r1`. So is the SYN from `ventas`. Capture 2: `ventas` asks and nothing comes back. That a rule stopped it is deduced: the capture alone does not say why. Classes 8, 14 and 16.
- **Where it breaks.** The attempt from `banco` reaches `web`, and the reply reaches `banco`, which does not recognize it. The one from `ventas` goes into `r1` and does not come out. The two faults are in different places and give the same message. `web` is ruled out: it answered with a SYN+ACK. Classes 14 and 16.
- **Two causes and one test.** The message on `ventas` could come from `r1` discarding it, or from the same thing happening to it as to `banco`. The capture on `taller` separates them: with the `banco` problem you would see the SYN from `ventas` going out towards `web`, and you do not. Besides, `web` would have to answer it through `r1`, because it is on another network. **What is missing** is seeing that the way back works: that `web` has `r1` as its router. The page opening from the street makes that likely, because those replies also leave its network. Classes 4, 14 and 16.
- **A change and a prediction.** With the internal address, `banco` and `web` talk directly on their network and the addresses match: it opens. The certificate is valid, because the name requested did not change. `ventas` now asks for `192.168.150.80`, and rule 2 still does not name `mostrador`: silence again, with another destination in the capture. The second change is the rule. In the opposite order, `ventas` would have opened the page first, through the public address, because its reply does go through `r1`. It **does not show** that an inside machine that has the old address stored, or that uses another DNS, will open the page. Classes 11, 13 and 14.
- **Only what was planned.** Lu sees an RST and does not look at who sends it. Mora's proposal opens the connection from `banco` and the certificate fails, because it does not cover that address; asking people to ignore it is worse than the fault. From `ventas` it does not even connect. Nico's would let `ventas` open the page and lets `mostrador` reach everything on `taller`. Rule 2 becomes `iifname { "fuera", "mostrador" } ip daddr 192.168.150.80 tcp dport 443 accept`: with the internal DNS, `banco` does not cross `r1`, and the `"taller"` part is not needed. **Other repairs count:** having `r1` also change the source of what goes from `taller` to `web` makes the reply come back through it. There `"taller"` is used, and `web` no longer sees who is asking. Or moving `web` to a network of its own, with its own rules. One thing that has to keep failing, for example, is `ventas` opening TCP 22 on `web`. The control: the same request from `banco`, which does not cross `r1`, or the two captures on `r1`. Classes 13, 14 and 15.
