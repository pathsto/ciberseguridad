---
original: 425c9d6b18fe
---
# Solution: three captures from the kite workshop

The output is real. The lab produced it on December 23, 2026, with Python 3.14.3 on macOS. The captures were built by a program: the result shows how to read them, not how a network behaved.

## 1. The causes and the measures

- **§2.2:** handing out IPv4 addresses by DHCP. The text talks about a DHCPv4 server that doesn’t belong.
- **§2.3:** that there were few reports of cases on purpose, if any, and that accidental ones were very common. It’s from February 2011.
- **§3.2:** on those without switches that can be managed.
- **§3.6:** because identifying yourself doesn’t prevent a configuration mistake. Someone logs in with their user and turns on the Internet sharing feature anyway.
- **§3.7:** the allowed address can become out of date. The host rejects the new router, and there’s no longer a way to tell it over the network.
- **§3.8:** which advertisements are fine: from which source, with which prefix or both.

## 2. An address that changes MAC

The packets that decide:

```text
 2  09:00:00.001  00:00:5e:00:53:10 > 00:00:5e:00:53:20
    ARP respuesta: 192.168.70.10 está en 00:00:5e:00:53:10
 5  09:00:41.200  00:00:5e:00:53:30 > ff:ff:ff:ff:ff:ff
    ARP pregunta: ¿quién tiene 192.168.70.1? Pregunta 192.168.70.30, que está en 00:00:5e:00:53:30
 7  09:05:06.000  00:00:5e:00:53:31 > ff:ff:ff:ff:ff:ff
    ARP aviso para todos: 192.168.70.30 está en 00:00:5e:00:53:31
 8  09:08:32.400  00:00:5e:00:53:77 > ff:ff:ff:ff:ff:ff
    ARP aviso para todos: 192.168.70.10 está en 00:00:5e:00:53:77
 9  09:08:33.000  00:00:5e:00:53:20 > 00:00:5e:00:53:77
    192.168.70.20 > 192.168.70.10  ping, pedido
10  09:08:34.100  00:00:5e:00:53:10 > ff:ff:ff:ff:ff:ff
    ARP aviso para todos: 192.168.70.10 está en 00:00:5e:00:53:10
13  09:09:00.700  00:00:5e:00:53:77 > ff:ff:ff:ff:ff:ff
    ARP pregunta: ¿quién tiene 192.168.70.1? Pregunta 192.168.70.10, que está en 00:00:5e:00:53:77
14  09:09:01.000  00:00:5e:00:53:20 > 00:00:5e:00:53:77
    192.168.70.20 > 192.168.70.10  ping, pedido
```

**The complete table** has seven rows: 1, 2, 5, 7, 8, 10 and 13. Rows 1, 2, 5, 7 and 10 match. **8 and 13** don’t.

**The two addresses.** `.30` goes from `:30` to `:31`, and the list had it planned: new card on March 3. `.10` goes from `:10` to `:77`, and no one wrote it down. That the change to the `plotter` matches the plan doesn’t prove who made it; it only says there’s no contradiction.

**Packet 6** asks whether anyone uses `.30`, from `0.0.0.0`. Whoever asks has no address yet and doesn’t say it’s theirs.

**What is proven:**

- `:77` said twice that it has `.10` (8 and 13), once as an announcement and once inside a question.
- `mesa` sent `:77` two pings meant for `.10` (9 and 14). In the capture, no reply to those two appears.
- `:10` kept talking after the first announcement (10 and 12).

**Two explanations:** another host has the same address by mistake, or someone is using it on purpose. A simple card replacement isn’t enough, because of packet 10: the card on the list is still on the network. If you wrote that `planos` could have a second card no one wrote down, that also counts; the list says it has only one, and the list may be wrong.

**The fact that separates them:** which switch port `:77` came in on, which host is there, how its address is set and who turned it on. Another ARP message doesn’t help.

## 3. One offer and one advertisement too many

**What’s expected:** server `192.168.70.2`, router `192.168.70.1`, DNS `192.168.70.2`, and sent by `:02`.

```text
 3  09:00:00.019  00:00:5e:00:53:88 > 00:00:5e:00:53:20
    192.168.8.1 > 192.168.8.23  DHCP OFFER xid 51a0c7e2, para 00:00:5e:00:53:20, dirección 192.168.8.23, servidor 192.168.8.1, router 192.168.8.1, dns 192.168.8.1
 8  09:01:35.021  00:00:5e:00:53:88 > ff:ff:ff:ff:ff:ff
    192.168.8.1 > 255.255.255.255  DHCP OFFER xid 0b3f9d14, para 00:00:5e:00:53:11, dirección 192.168.8.24, servidor 192.168.8.1, router 192.168.8.1, dns 192.168.8.1
12  09:03:00.030  00:00:5e:00:53:21 > ff:ff:ff:ff:ff:ff
    0.0.0.0 > 255.255.255.255  DHCP REQUEST xid 7c22e8a9, pide 192.168.8.25, al servidor 192.168.8.1
```

**3 and 8 contradict the list.** 2 and 7 are from the expected server, for two different hosts.

**Who chose whom:**

- `mesa` chose `reparto` (4), and the ACK can be seen (5).
- `costura` did too (9 and 10).
- `catalogo` chose `192.168.8.1` (12). The ACK can’t be seen.

**The offer that can’t be seen.** `catalogo` asks for an address that someone must have offered it. That reply was only for it, and the switch didn’t deliver it to `mesa`. We don’t know either whether it received the ACK: it may be working with that data or not. You have to look there.

- **It is proven:** that `:88` offered addresses to two hosts (3 and 8) and that `catalogo` chose that server (12).
- **Two explanations:** a home router, or a laptop sharing its Internet connection, connected by mistake; or a device put there on purpose so that the others go out through it.
- **The fact:** which port `:88` is on, what device it is and who connected it.

**The advertisement:**

```text
 5  09:00:00.120  00:00:5e:00:53:88 > 33:33:00:00:00:01
    fe80::200:5eff:fe00:5388 > ff02::1  anuncio de router: prefijo 2001:db8:99::/64, sirve como router 1800 s
 6  09:00:00.400  00:00:5e:00:53:20 > 33:33:ff:35:d2:1f
    :: > ff02::1:ff35:d21f  pregunta quién tiene 2001:db8:99:0:77e1:c4b:9a35:d21f (comprueba que esté libre)
 7  09:00:06.000  00:00:5e:00:53:20 > 00:00:5e:00:53:88
    2001:db8:99:0:77e1:c4b:9a35:d21f > 2001:db8:500::5  ping, pedido
```

**The one that doesn’t belong is 5.** `router` (2 and 8) and `respaldo` (3) are on the list and advertise the expected prefix.

- **It is proven:** that `:88` announced itself as a router (5), that `mesa` built an address with that prefix (6) and that it sent an outgoing packet through `:88` (7). No reply can be seen.
- **Two explanations:** the same two. Another one that counts: a cable joined this network to another.
- **The fact:** the same. Also, which prefix that device advertises in its configuration.

**What they have in common:** the MAC `:88`. §2.2 says that the Internet sharing feature usually brings a DHCP server too. That makes it plausible. It doesn’t prove it: a MAC can be copied. Finding the device confirms it.

```text
== casos
bien     arp: coincide
bien     dhcp: coincide
bien     anuncios: coincide
Capturas: 3 de 3
Todo bien
```

## 4. A network you don’t know

It changes with every run, so there’s no fixed answer. What confuses people most:

- **The camera** changes its card, and that’s planned.
- **An offer that copies the server’s address.** The IP matches; the MAC and the router it hands out don’t.
- **An advertisement with another prefix that comes from a router on the list.** The contradiction is in the prefix, and the MAC to write is that router’s.

## 5. Following the cable and choosing

**`:77`, on port 7.** It’s the computer that acted as `planos` until January, with the same address set by hand. It started at 09:08, and Ramiro says he turned it on to look for a design. The mistake is the explanation that’s left, with three facts that agree: the old configuration, the start time and Ramiro’s account. Nothing supports the other one. It’s fixed by turning it off or giving it another address.

**`:88`, on port 8.** It’s a home router. We know what it is and that it does both things. **We don’t know who plugged it in or what for**: a mistake is still the most plausible explanation, and the fact doesn’t rule out the other one. It’s disconnected anyway, what was found is saved, and the configuration left on `catalogo` and on `mesa` is checked.

**Each measure, with both devices still plugged in:**

| | ARP from `:77` | DHCP from `:88` | Advertisement from `:88` |
| --- | --- | --- | --- |
| Isolating the three desk ports, 7 and 8 | Stops it toward all three | Stops it toward all three | Stops it toward all three |
| Accepting DHCP and advertisements from the expected port | Nothing | Stops | Stops |
| Monitoring | Warns | Warns | Warns |

Isolating doesn’t stop what goes to the ports that aren’t isolated. The ARP message and the advertisement, which go to everyone, still reach `planos` and the others. An offer from `:88` would also reach a host on those ports that asked for an address.

**A choice that works:** `dhcp solo desde: 2`, `anuncios solo desde: 1, 9`, `vigilar: si`.

```text
Qué pasa con cada contradicción:
  vigilada   ARP, desde el 7: llega a mesa, costura, catalogo, y hay alguien mirando
  frenada    DHCP, desde el 8: no llega a mesa, costura, catalogo
  frenada    anuncio, desde el 8: no llega a mesa, costura, catalogo
El trabajo:
  sigue todo
Todo bien
```

It costs keeping the list of ports up to date. It doesn’t depend on where the device is plugged in: on any port that isn’t 1, 2 or 9, it’s stopped. And someone has to read the ARP notices.

**Others that work:**

- `aislar: 4, 5, 7, 8, 10`, with nothing else. It stops all three toward the desks. If the device moves to a port that isn’t isolated, such as 3 or 6, it no longer covers it. And `:77` still reaches the router and the servers.
- Isolating and also filtering. It covers more, and there are two lists to maintain.
- Only `vigilar: si`. It cuts nothing off and stops nothing: it’s worth it if someone can go right away. The calculation assumes that the program sees the message. An offer to a single host, like the one `catalogo` received, may not be seen from where it monitors.

**The ones that don’t:**

- Filtering DHCP and advertisements, without monitoring: the ARP from `:77` arrives and no one finds out.
- `anuncios solo desde: 1`: it also stops `respaldo`, which is on the list.
- Isolating 6 too: `mesa` and `costura` lose the `plotter`. Or 3, and they lose `planos`.
- Isolating only 7 and 8: they stop talking to each other and still reach everyone else.

## 6. The tram museum

**The verdict:**

1. **Wrong.** It carries `:01`, which is the MAC of `router` on the list. What doesn’t match is the prefix.
2. **Wrong.** It came in on port 1. That filter lets it through.
3. **Unsupported.** It fits the data: same port, and `:09` didn’t appear again. It also fits with someone having plugged another host in there.
4. **Correct.** It came in on port 8, with another MAC and another router.
5. **Wrong.** It asked for `.50`, which is the one `:02` offered. Both offers name the same server, so the requested address decides.
6. **Unsupported.** Copying the server’s address may be on purpose, or come from an old machine that used to be the server. The packet doesn’t say.

**The three contradictions:**

| | Proven | Two explanations | Fact that separates them |
| --- | --- | --- | --- |
| **3** | From port 3, `:19` claims to have `.9` | New card in `entradas`; another host in its place | `ip link` on `entradas` |
| **4** | A prefix from another network came out through the router’s port | Someone configured that router interface wrongly; the router carries both networks over the same cable, and the switch, which separates them by configuration (VLANs), was set up wrongly and mixed them | The router’s configuration and the switch’s, and what changed on Thursday |
| **7** | On port 8 there’s something that offers addresses with another router | An old server turned on by mistake; one put there on purpose | What’s on port 8, its configuration and who turned it on |

**The measures.** For 7, accepting DHCP only from port 2: it doesn’t cover a mistake by `reparto`. For 4, the filter by port is no use, because it comes from the expected place. Some switches also compare the prefix; if the museum’s can’t, that leaves monitoring the advertisements, which warns and doesn’t stop.

**Which one first.** You can defend 7: the next host that asks may go out through a router no one knows. Also 4: an advertisement reaches everyone at once. What doesn’t hold up is starting with 3 because “a MAC changed”: it’s the one with the simplest explanation, and it’s checked in a minute. The list is a year old, and correcting it is part of the job.

**What this data doesn’t show:** that anyone read someone else’s traffic, or what happened with the hosts other than `boleteria`.
