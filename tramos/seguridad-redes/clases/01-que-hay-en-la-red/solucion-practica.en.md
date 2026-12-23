---
original: 417cd598e90b
---
# Solution: the trout farm inventory

**Fictional case.** Your words and the order of your lines may be different.

## 1. What each option shows

| Option | The manual | What it asks for |
| --- | --- | --- |
| `-l` | *Display only listening sockets (these are omitted by default)* | Only the ones that wait |
| `-t` | *Display TCP sockets* | The TCP ones |
| `-u` | *Display UDP sockets* | The UDP ones |
| `-n` | *Do not try to resolve service names* | The port as a number |
| `-p` | *Show processes using sockets* | Each one’s program |

- **Without `-l`** you get the open connections, and the ones that wait are missing. A service nobody is talking to at that moment wouldn’t show: exactly the one you’re looking for.
- **Without `-n`**, `ss` swaps the number for the name that machine has on file for the port: `ssh` for 22, `http-alt` for 8080. It’s the customary name, not the name of the program that’s there.
- **Without `sudo`** you see your `python3`, and the place for `sshd`, which belongs to another user, is empty. Port 22 still appears. If you predicted the whole line would be missing, that’s the difference that matters: the program is missing, not the service.
- With `--bind 127.0.0.1`, your 8080 is local. In listing A it says `0.0.0.0`: it could be reached from another host.

## 2. Who is on the network

The prediction: the leases show whoever asks for an address. Those with one set by hand don’t appear. The plan alone doesn’t tell you which ones they are; it’s reasonable to expect the servers and the router not to be there.

| MAC, the ending | Plan | Leases | Neighbours |
| --- | --- | --- | --- |
| `:01` router | .1 | — | — |
| `:10` sondas | .10 | — | .10 |
| `:20` archivos | .20 | — | .20 |
| `:30` balanza | .30 | — | .30 |
| `:41` sensor-1 | .41 | .41 | .41 |
| `:42` sensor-2 | **.42** | **.46** | **.46** |
| `:9c` | **—** | **.57** | **.57** |

- **Not on the plan:** `:9c`, at 192.168.60.57. `dhcp.leases` and `vecinos.txt` show it.
- **Has an out-of-date fact:** `sensor-2`. Its MAC is on the plan and now it has .46. The .42 entry says `FAILED` because nobody uses it any more.
- The router isn’t in `vecinos.txt` because it’s the one looking: the table is its own. It isn’t missing.

About the host at .57:

| Proven | Not known |
| --- | --- |
| A host with that MAC asked for an address and the router lent it .57 | What it is, whose it is and who connected it |
| Very shortly before, the router had confirmed it was there | What services it has |
| The leases list it as `sonda-nueva` (new probe) | Whether it’s a probe |

The name is split: that it’s listed that way is proven; that it’s a probe isn’t. It’s useful for knowing who to ask first: Hugo looks after the probes.

## 3. The inventory

```text
router   | udp/53   | red   | T7    | Irma
router   | tcp/53   | red   | T7    | Irma
router   | udp/67   | red   | T7    | Irma
router   | tcp/22   | red   | T6    | Irma
sondas   | tcp/22   | red   | T6    | Hugo
sondas   | tcp/1883 | red   | T2    | Hugo
sondas   | tcp/8080 | red   | T3    | Hugo
sondas   | tcp/5432 | local | T4    | Hugo
archivos | tcp/22   | red   | T6    | Irma
archivos | tcp/445  | red   | T1    | Irma
archivos | tcp/21   | red   | nadie | Irma
archivos | tcp/631  | local | nadie | Irma
balanza  | tcp/22   | red   | T6    | Celia
balanza  | tcp/5000 | red   | T5    | Celia
```

The findings:

```text
equipo sin plano | 192.168.60.57 | dhcp.leases | vecinos.txt
servicio sin uso | archivos | tcp/21 | ss/archivos.txt | intentos.txt
cambió de dirección | sensor-2 | 192.168.60.46
```

Where it’s easy to go wrong:

- **`archivos` tcp/21** says `*`: it accepts IPv4 and IPv6. It’s `red`.
- **`archivos` tcp/445** and **`balanza` tcp/5000** name an address on the network. It isn’t “all of them”, and they can be reached just the same.
- **`balanza` tcp/5000** is used once a month. That’s not much, and it’s a task.

**The attempts.** The refusals from 5432 and 631 agree with `ss`: they wait only on the machine itself. The one that seems contradictory is **`sondas` tcp/1883**: it listens at `0.0.0.0` and didn’t answer from the office. Two explanations:

1. The router drops what goes from the office to that port.
2. A filter on `sondas` itself drops it.

First, the same port from `balanza`, which is on the same subnet as `sondas`: that request doesn’t go through the router. If it doesn’t answer, the router doesn’t explain that second silence, and a filter on `sondas` is left as the suspect. If it answers, which is what you’d expect because the sensors already send it readings, both explanations are still open: a filter on `sondas` can accept the shed and drop the office. To separate them, repeat the attempt from the office while you watch on `sondas`, with `tcpdump`, whether the request arrives. If it doesn’t arrive, it was cut earlier, on the way. If it arrives and `sondas` doesn’t answer, the cut is on `sondas`. If you only suggested `balanza`, that’s a good first step: look at what it leaves unanswered. It’s `red` anyway: the sensors get there, and another host in the shed can try. The program having closed between 09:09 and 09:30 doesn’t explain it: if nobody is listening, you’d expect a refusal, not silence.

**What wasn’t tried.** The router’s two UDP services, because the attempts were TCP. And three hosts: the two sensors and the one at .57. The addresses came from the plan, and .57 couldn’t appear: whoever ran the test didn’t know it existed.

**The other unused service** is `archivos` tcp/631. Only a program on that host can reach it, so it isn’t exposed. It’s worth turning off too; it goes later.

**The sensors.** You still need to know what services they have and whether they get updates. You ask Hugo and look at the device’s manual. Until then they go in the inventory as “services: not found out”, not as “none”.

## 4. A new network

Each network is different and `check.sh` compares with its files. In all of them:

- the service that isn’t needed may have a modern name, and the one used once a month, an old one: `tareas.txt` decides;
- there’s a service in use that doesn’t answer from the office: it’s `red` anyway, because of the address where it listens;
- two addresses aren’t on the plan: one belongs to a thermometer that’s written down, and the MAC shows it.

## 5. What to do with each thing

**1. The FTP service on `archivos`** (`vsftpd`, tcp/21).

1. I ask Irma: “What is the FTP on `archivos` for? Does anyone need it, even once a year?”.
2. If it isn’t needed, I note how things are today, the date and how to go back.
3. `sudo systemctl disable --now vsftpd`
4. On `archivos`, `sudo ss -ltunp`: 21 must not appear. From the office, I now expect a refusal.
5. To go back: `sudo systemctl enable --now vsftpd`. If nobody complains after a while, uninstall it.

If your plan starts with the command, it’s missing the most important part: the list may be incomplete. If it checks only from the office, silence doesn’t distinguish “turned off” from “filtered”.

**2. The host at .57.** Today I ask Hugo about having connected a probe, and to show it to me: the device’s MAC has to be `:9c`. If nobody recognises it, I look for its port on the switch and disconnect it while we find out. That it’s called `sonda-nueva` doesn’t change the step.

**3. The amateur radio club.** None of the three statements holds up.

- **“3000 is nothing to worry about.”** `grafana` listens at `*`. The silence was seen from the office: `antena` and any other host on that subnet don’t go through the router to get there. And no task uses it.
- **“The urgent thing is to turn off rsync.”** It has a task: the copy from `antena`. Once a month is still using it. Turning it off cuts the copy, and perhaps nobody notices until a copy is needed. What’s true is that it can be reached from the office and only `antena` needs it: it’s a candidate for a rule.
- **“The hosts are the ones on the plan.”** DHCP doesn’t show anyone who set their address by hand. Among the neighbours there’s a MAC that isn’t on the plan, `:e1`, at .66. Here only one source shows it, and that’s enough to know it was there very recently.

What I’d do, in order:

1. Find out what .66 is, and ask Noe about `grafana`. Both today: there’s an unknown host on the same subnet as a service that may not be needed.
2. If `grafana` isn’t needed, turn it off and look at `ss` on `bitacora`.
3. Keep rsync and think of a rule so that only `antena` reaches it.
4. Keep SSH, which is used, and redis, which is local and used.

You can put `grafana` first and .66 after it, if you explain why. What can’t go first is turning off rsync.

**What would change my mind:** that Noe uses `grafana` and forgot to say so; that the copy from `antena` is already done some other way; or that `:e1` is the new network card of a host on the plan.
