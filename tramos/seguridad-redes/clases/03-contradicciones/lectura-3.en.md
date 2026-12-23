---
original: 4c51e5b5a95b
---
# Isolating, accepting from one port only, or monitoring

## Three different measures

Finding the host fixes today’s case. For the next one there are three measures, and each covers something different:

| Measure | What it does | What it lets through | What it requires |
| --- | --- | --- | --- |
| **Isolating ports** | Two isolated ports don’t talk to each other. It works for all three protocols | Whatever goes to or comes from a port that isn’t isolated, such as a server’s or a printer’s | Knowing who needs to talk to whom |
| **Accepting only from the expected port** | The switch drops DHCP offers and router advertisements that come in on another port | ARP, and mistakes by the real server or router | A switch that allows it, and an up-to-date list of ports |
| **Monitoring changes** | A program compares what it sees with what came before or with a list, and sends a notice | Everything: it stops nothing | Someone who reads the notice and knows what to do |

## What they look like

**Isolating.** On a switch built with Linux, a *bridge*, each port is an interface. This command isolates the one called `eth3`:

```sh
bridge link set dev eth3 isolated on
```

`bridge link set` changes a port, `dev eth3` says which one and `isolated on` isolates it. An isolated port only communicates with ports that aren’t. On a switch you buy, the option is in its control panel, under whatever name the manufacturer gave it. You don’t need to run this for the class. The command comes from the Debian 13 manual: it wasn’t tested on a machine.

**Accepting only from the expected port.** For advertisements it’s called **RA-Guard**; for DHCP, *DHCP snooping*. In its simplest form you choose the allowed ports and the rest is dropped. You have to include everyone who belongs: if there’s a backup router and no one writes down its port, the day it’s needed its advertisements won’t arrive.

**Monitoring.** `arpwatch` is a program that records which MAC each IP uses. When it changes, it writes `changed ethernet address`. If it goes back to the previous one, `flip flop`. The notice says that the pair changed. It doesn’t say why.

## Where the limit is

- The switch’s filter only sees what goes through it.
- Having RA-Guard doesn’t prove that it recognizes every advertisement. In 2014, RFC 7113 described versions that didn’t and asked for them to be fixed. You can ask the manufacturer whether they follow it.
- Whoever monitors from one computer doesn’t see what the switch delivers only to another. No notices doesn’t prove that nothing happened.
- All three depend on the list. If it’s old, the filter cuts off what’s needed and the monitoring warns about what’s fine.

They can be combined. A filter for DHCP and advertisements, plus monitoring for ARP, covers all three with little work.

## To decide without help

Fictional case. A chess club has six computers, a printer and a router that also hands out addresses, all on the same switch. One computer started offering addresses that don’t belong. Someone isolates all eight ports “so that it doesn’t happen again.”

Before the check, write what stops working, which ports you’d isolate and what your choice still doesn’t cover. The reading doesn’t solve it.

## To take with you

- ARP, DHCP and router advertisements accept an answer without checking who sends it.
- A contradiction with the list proves that something doesn’t match. It doesn’t prove an attack.
- The fact that separates two explanations comes from somewhere else: the switch port, the host itself or the change log.
- Each measure covers a part. Before choosing, look at what still happens and what work you cut off.

> **Source:** `isolated`, from [bridge(8)](https://manpages.debian.org/trixie/iproute2/bridge.8.en.html). RA-Guard by port, and that it only works if the messages go through the switch, from §§2 and 3 of [RFC 6105](https://www.rfc-editor.org/rfc/rfc6105.html). The versions that didn’t recognize every advertisement, from §1 of [RFC 7113](https://www.rfc-editor.org/rfc/rfc7113.html). The similarity with DHCP and the other measures, from §§3 and 5.2 of [RFC 6104](https://www.rfc-editor.org/rfc/rfc6104.html); that an advertisement sent to a single host may not be seen, from §5.1. The notices, from [arpwatch(8)](https://manpages.debian.org/trixie/arpwatch/arpwatch.8.en.html). All of them are linked, not copied. The table and the case are our own.
