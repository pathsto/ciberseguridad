---
original: 3d5358130654
---
# The host nobody wrote down

## Each source sees one part

`ss` works on hosts you can log in to. How do you find one you don’t even know exists? By comparing what’s on paper with what the network saw go by.

| Source | What it shows | What it misses |
| --- | --- | --- |
| The plan | What someone wrote down, up to the date it gives | Everything that changed later |
| The DHCP leases | Who asked for an address, and with which physical address | Hosts whose address was set by hand |
| The router’s neighbour table | Who the router talked to, or tried to, on that network | Whoever didn’t talk to it, and networks that aren’t its own |
| `ss` | What that host is waiting for | All the others |
| The connection attempts | What answers, seen from one place and at one moment | Whatever nobody tried |

A reminder of three terms. **DHCP** hands out IP addresses and lends them for a while: each loan is a lease. The **MAC address** is the physical one, the network card’s. To talk to a host on its own network, the router needs its MAC; it finds it out and keeps it in the **neighbour table**, which you view with `ip neigh`.

The last row of the table has a trap. If the addresses to test are copied from the plan, the test inherits its gaps: everything can come out fine without ever touching the host that’s missing.

## A case to complete

Fictional case. At the ringing station, the plan says:

| Host | Address | MAC |
| --- | --- | --- |
| `fichas` | 192.168.50.10 | 02:00:00:50:00:10 |
| `camara-1` | 192.168.50.31 | 02:00:00:50:00:31 |

The router keeps its leases in a text file, as `dnsmasq`, a widely used DHCP server, does. Each line has the expiry time in seconds, the MAC, the address, the name and an identifier:

```text
1796339520 02:00:00:50:00:31 192.168.50.44 camara-1 *
1796341100 02:00:00:50:00:a7 192.168.50.45 camara-2 *
```

And this is its neighbour table:

```text
192.168.50.10 lladdr 02:00:00:50:00:10 STALE
192.168.50.31 FAILED
192.168.50.44 lladdr 02:00:00:50:00:31 REACHABLE
192.168.50.45 lladdr 02:00:00:50:00:a7 REACHABLE
```

`lladdr` goes before the MAC. `REACHABLE` means it was confirmed very recently that the neighbour is there. `STALE`, that the entry is usable and hasn’t been confirmed for a while. `FAILED`, that it asked several times and nobody answered.

If you compare only the IPs, there are two extra ones: `.44` and `.45`. Compare the MACs:

- **`.44` has the MAC of `camara-1`.** It’s the camera on the plan, which got another address. That’s why `.31` shows as `FAILED`. The plan gets corrected.
- **`.45`…** Complete this one yourself, on paper, with a reason: is it a host on the plan? Which two sources show it? What does its name say?

## What the name doesn’t tell you

`camara-2` sounds like something someone bought and forgot to write down. It could be. But that name is usually sent by the host itself when it asks for the address; the router only uses another one if someone set it for that MAC. If it were called `impresora` (printer) or `vera`, the file would repeat it just the same.

The MAC is a better clue, because it usually stays fixed on the card. It isn’t proof of identity either: it can be changed, and many phones use a different one on each network.

So, faced with an extra host, what you write is: “there is a host with this MAC and this address, which isn’t on the plan; the leases and the neighbours show it”. It doesn’t say it’s an intruder or that it’s harmless. What comes next is finding out **what it is and whose it is**: ask the people who buy or connect things, and look for the switch port it’s plugged into. If nobody recognises it, disconnect it while you find out.

## Not being listed proves nothing either

`fichas` isn’t in the leases. Is it missing? No: its address was set by hand, as on many servers, and it never asked for one. It appears among the neighbours. A single source that doesn’t show a host isn’t enough to say it doesn’t exist.

> **Source:** keeping an up-to-date list of every device that can connect, to recognise illegitimate use, from point 7 of [Preventing lateral movement](https://www.ncsc.gov.uk/guidance/preventing-lateral-movement), from the UK’s NCSC, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), paraphrased. A neighbour’s states, from [ip-neighbour(8)](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html). The lease file, and where the name comes from, from [dnsmasq(8)](https://manpages.debian.org/trixie/dnsmasq-base/dnsmasq.8.en.html), options `--dhcp-leasefile`, `--dhcp-ignore-names` and `--dhcp-host`. Both manuals, links only. The case, the files and the table of sources are our own.
