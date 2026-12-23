---
original: 58424684fce9
---

# To compare · Reduce what a compromised host can reach without stopping the work

**Open it once your work is finished.** It has the solution from the start, one part at a time. Compare each one before you move on to the next.

It is for validating your work without an agent. Also for checking what one answered you.

## 1. What is there

- **The host nobody wrote down** is the one at 10.91.10.77, with the MAC ending in `53:7c`. It has a lease without a name (B5) and appears in the capture (C2, C3 and C4). Today: find which switch port it is on, go and see it, and disconnect or isolate it while you find out whose it is.
- **The two services that are extra:** 8088 on `pedidos`, a panel from 2023 (A4), and 873 on `copias`, `rsync` (A16 and A17). Ask Iris whether anyone uses them, and turn them off. A rule on `r1` does not replace that: the other servers on the same subnet would still get there.
- **The one that cannot be reached from another host:** 5432 on `pedidos` (A3) or 631 on `dibujos` (A11). They listen on 127.0.0.1, which is the host itself.

## 2. The advertisement

**Proved:** the MAC `53:7c` sent a router advertisement with a prefix that is not the factory’s (C2). `ventas` used an address with that prefix and sent that MAC the start of a connection (C3), and an answer came back (C4).

**Not proved:** which host it is, whose it is, whether it was on purpose or whether anyone read anything.

**Two explanations:** someone plugged in a router or a laptop that shares its connection, without knowing what they were doing; or someone put it there so that the traffic goes through it. **The fact that helps separate them** is the switch port where that MAC is, which leads to the host. Also, who was in the office on Tuesday the 11th at 16:42.

**One measure:** that the switch accepts router advertisements only from the port of `r1`. It does not cover ARP, or an advertisement the switch does not recognize. Isolating ports, watching for changes or leaving `agente` alone on its subnet are valid too, with what each one leaves out.

**Why it matters for the proxy:** what `agente` sends through that other router does not go through `r1`. Neither the proxy’s list nor the filter sees it.

**Objective 1 is “achieved”** if you have the host with its two lines, the two services and the one that listens only on its own host, and if you separated what is proved about the advertisement from what is not.

## 3. How far you can get today

| Host | From `agente` | Why |
| --- | --- | --- |
| `ventas`, `diseno`, `admin` | directly | Same subnet: `r1` does not see that traffic |
| `pedidos`, `dibujos` | directly | D4 |
| `copias` | directly, over IPv6 | D3 says `ip saddr` and `ip daddr`: it only looks at IPv4. Over IPv6 the packet carries on and D4 accepts TCP 22 |
| `telar` | not reachable | No rule lets anything into `taller` |

That is six out of seven. `copias` can also be reached through `pedidos`, `dibujos` or `admin`. The host without a name can be reached too: it is on the same subnet.

**The connection that gets through:** from `agente` to `2001:db8:91:30::33`, TCP 22. D4 accepts it. The zero on D3 does not prove that the agent has not reached `copias`: it proves that nothing has matched that rule since May 3.

**Objective 2 is “achieved”** if the seven are right and if for `copias` you said that it is reached directly and over IPv6.

## 4. The plan

One that meets the conditions:

```text
zone desk: ventas, diseno
zone agent: agente
zone admin: admin
zone workshop: telar
zone servers: pedidos, dibujos
zone backups: copias
```

| Rule | Port | Reason | Owner | Review |
| --- | --- | --- | --- | --- |
| `ventas` -> `pedidos` | TCP 443 | T1 | Lidia | 2027-11-15 |
| `agente` -> `pedidos` | TCP 443 | T2 | Lidia | 2027-08-16 |
| `diseno` -> `dibujos` | TCP 445 | T3 | Omar | 2027-11-15 |
| `telar` -> `dibujos` | TCP 445 | T4 | Rosa | 2027-11-15 |
| `admin` -> `pedidos`, `dibujos` and `copias` | TCP 22 | T6 | Iris | 2027-11-15 |
| `copias` -> `pedidos` and `dibujos` | TCP 22 | T7, it goes and fetches it | Iris | 2027-11-15 |

T5 needs no rule: `pedidos` and `dibujos` are in the same zone.

**The count from `agente`:** `pedidos`, directly, over TCP 443. `dibujos`, through `agente -> pedidos -> dibujos`. Nobody else: no rule goes out from the servers zone. With these tasks you cannot go below two.

**Four tests:** these have to get through: `agente` to `pedidos`, TCP 443, and `copias` to `dibujos`, TCP 22. These have to fail: `agente` to `2001:db8:91:30::33`, TCP 22, and `agente` to `pedidos`, TCP 22.

**To check yours,** do these four things:

1. For each task, mark the zone in common or the rule. T6 is three connections and T7, two.
2. From `agente`, add the hosts in its zone and the destinations of each rule. Repeat with each new host.
3. Next to each rule, list all the pairs it lets through. Each one has to be a task.
4. See that each one has a reason, an owner and a date no later than May 13, 2028.

**Others that meet the conditions too:** one zone per host, with one more rule for T5; `admin` and `copias` in the same zone; `diseno` and `telar` together.

**These do not:**

| Plan | What happens |
| --- | --- |
| `pedidos` and `dibujos` open the backup towards `copias` | `agente -> pedidos -> copias` remains |
| `copias` in the servers zone | The same path, without any rule |
| `agente` with `ventas` | `ventas` can be reached, and no task asks for it |
| `telar` in the zone of `dibujos` | `agente -> pedidos -> dibujos -> telar` remains |
| `desk -> servers`, TCP 443 and 445 | `ventas` reaches `dibujos` and `diseno` reaches `pedidos`: nobody asks for it |
| Removing every rule to or from `copias` | It cannot be reached, and there is no new backup either |

**Objective 3 is “achieved”** if you passed the four checks and your tests match your rules.

## 5. The way out for `agente`

```text
name server: r1
correo.bufandas.example     443     I1
api.mirlo.example           443     I2
cotizar.lanas.example       8443    I3
actualiza.equipos.example   443     I4
tarifas.fletes.example      443     I5
```

The one most often missed is the last: it is due on the 1st, and the week in section E runs from the 3rd to the 9th.

**What is left out:**

- **E5.** It shows that `agente` asked the proxy for that name and that about 212 MB went up, once. It does not show what it was, who wanted it or whether it was an attack. It has to be looked into today.
- **E6.** It asked an outside server for names, without going through the one on `r1`. It does not show which program it was.
- **E7.** A direct connection to an address. The name is not known. E6 and E7 also show that having a proxy does not force anyone to use it.

**The new requests:**

| Request | What happens |
| --- | --- |
| a) `cotizar.lanas.example:443` | The proxy stops it: the name is there, with another port |
| b) `tarifas.fletes.example:443` | It gets through |
| c) `correo.bufandas.example.subidas.example:443` | The proxy stops it: it is another name, under `subidas.example` |
| d) UDP 203.0.113.53:53, direct | The filter on `r1` stops it. The proxy never hears about it |

**What is still open,** for example: a message convinces the agent to answer a stranger with data from other orders. It goes out through `correo.bufandas.example`, which is allowed. The proxy sees that name, the port and how many bytes went up, and not the text or who it goes to. **A limit:** that the agent’s mail account can only save drafts. Another way is to put a short piece of data in a name and ask the server on `r1` for it, which looks it up outside. That is limited if that server answers only the names on its list.

**Objective 4 is “achieved”** if the list has those five and no more, if the four requests are right and if your limit changes what the host or the account can do.

## 6. How to go on

- **All four objectives “achieved”:** the challenge is complete. Keep your work.
- **Any “not yet”:** fix it and repeat the part it belongs to. If you had to copy the solution, close it and write it again another day, without looking.
- **If an agent told you something else,** look up the line in `salidas.txt` or follow the path in your plan. What is there is what counts.

**What this does not show:** that a router has those rules loaded. The plan’s count was checked with a program that follows written zones and rules, not on a network.

> **Source:** the case, the plan and the output are our own. That `ip saddr` compares the IPv4 source address, and `ip6 saddr`, the IPv6 one, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). Accepting advertisements only from the expected port, from §3 of [RFC 6104](https://www.rfc-editor.org/rfc/rfc6104.html). Link only for both.
