---
original: 4c5264437b4c
---
# What is lost and what a flow doesn’t say (8 min)

A flow is a sum, and from a sum you can’t get back to what was added. Look at these two mornings of the same host:

| | Packets it sent, in IP bytes | Line that remains |
| --- | --- | --- |
| Monday | 60, 500, 500, 500 | 4 packets, 1,560 bytes |
| Tuesday | 390, 390, 390, 390 | 4 packets, 1,560 bytes |

If they started and ended at the same time, the lines are the same and the mornings aren’t. The summary lost the size of each packet, the order, the TCP flags that our format doesn’t keep and all the content.

That’s why there are sentences a flow can’t support, even if they sound good:

- “It uploaded a 6 MB file.” 6 MB went by in IP packets. That also includes headers, and there may be data that was sent twice.
- “The transfer finished properly.” There’s no field that says so.
- “Teresa did it.” There’s an address. Who was using that computer is another piece of data.

A flow having no content doesn’t make it harmless either: saying who each host talked to, and at what time, already tells quite a lot about a person. You keep what some question needs, and for a period you’ve decided on.

## When nobody answers

In a connection attempt with no reply there’s an outbound line, with one or a few 60-byte packets, and **none coming back**. That says that no reply passed by the sensor’s location. It doesn’t say why: the server may be off, a filter may be dropping the packet without notice or the reply may be coming back another way.

Our summary, moreover, keeps only TCP and UDP: if a router reported over ICMP that it couldn’t find the host, or a filter reported over ICMP that it was rejecting the request, that notice isn’t here.

It’s different from a **rejection**. If the host is on but no program is serving that port, it usually answers with an `RST`, and that packet leaves its own line coming back.

A single line says little. Many together have a **shape**, and you see the shape by counting distinct values in each field:

| Question | Field |
| --- | --- |
| How many hosts are trying? | `origen` (source) |
| Towards how many hosts? | `destino` (destination) |
| Towards how many services? | `puerto_destino` (destination port) |

`puerto_origen` (source port) is left out: the system picks an almost always new one for each connection, so it changes in any series.

**Fictional case.** At a print shop, a log shows this in the early hours, with nothing coming back:

```text
inicio,fin,origen,puerto_origen,destino,puerto_destino,protocolo,paquetes,bytes
2026-11-05T05:00:01.200Z,2026-11-05T05:00:01.200Z,10.5.1.30,41200,10.5.2.11,9100,tcp,1,60
2026-11-05T05:00:02.210Z,2026-11-05T05:00:02.210Z,10.5.1.30,51877,10.5.2.12,9100,tcp,1,60
2026-11-05T05:00:03.190Z,2026-11-05T05:00:03.190Z,10.5.1.30,38014,10.5.2.13,9100,tcp,1,60
2026-11-05T05:00:04.220Z,2026-11-05T05:00:04.220Z,10.5.1.30,60341,10.5.2.14,9100,tcp,1,60
```

One source, four destinations and a single destination port. The shape is “one host looks for the same service on several”.

## The shape isn’t the intent

Going through hosts or ports to see which ones answer is called **scanning**, and NIST’s guide SP 800-94 names it among what can be detected from unusual flows. The same guide warns that a change with no bad intent can also set off an alarm.

At the print shop, the shape allows at least three stories:

- a program that looks for printers at 5:00 UTC, as it does every day;
- someone at the shop taking an inventory;
- an outside program exploring the network.

The lines are compatible with all three. To tell them apart you need **another piece of data**: whose `10.5.1.30` is, which program opened those connections, whether it was planned and whether it happened on other nights. Until you have it, the sentence that holds is: “`10.5.1.30` tried to reach port 9100 on four hosts and the sensor saw no replies”.

> **Source:** the usual fields of a flow, the detection of scanning and the warning about changes with no bad intent come from [SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), §§6.1.1, 6.2.3.1 and 6.2.3.2, by Karen Scarfone and Peter Mell, NIST, public domain in the United States. Changes: a summary in our own words and our own cases.

## Takeaways

- A flow joins the packets in **one direction** that share addresses, ports and protocol. What comes back is another one.
- The silence you choose changes how many flows there are, not how many packets or bytes. Always write it down.
- Two tools can give a different number of lines for the same packets, and both be right.
- You count the shape of a series. You find out the cause and the intent with another piece of data.
