---
original: 5badd18b8a62
---
# From packets to flows (8 min)

Saving every packet on a network takes up a lot of space, and it also keeps what nobody needs to read. A **flow** is the summary: instead of a hundred packets you get one line that says who sent to whom, when and how much.

Two packets go in the same flow if they match on five pieces of data and pass within the same period:

| Data | Example |
| --- | --- |
| Source address | `10.8.1.12` |
| Source port | `40950` |
| Destination address | `10.8.2.10` |
| Destination port | `8443` |
| Protocol | `tcp` |

Source and destination aren’t interchangeable. The reply leaves `10.8.2.10` and goes to `10.8.1.12`: it has the same two hosts and the same two ports, but swapped. That’s why it’s **another flow**. A conversation with traffic both ways gives at least two.

> **Reference only:** [RFC 7011](https://www.rfc-editor.org/rfc/rfc7011.html#section-2), §2, definitions of “Flow” and “Flow Key”, in English. Paraphrased. The RFC lets you choose other shared data; these five are the traditional example it gives, and the ones this stage uses.

## A worked case

**Fictional case.** A butterfly house has its work computers on the network `10.8.1.0/24` and its servers on `10.8.2.0/24`. On the router that joins them there’s a sensor: a program that notes down the packets that pass through there. It only sees what crosses that router, not what two hosts on the same network say to each other.

The office (`10.8.1.12`) queries the visitor log server (`10.8.2.10`). The sensor saw seven packets:

```text
 n  hora UTC      origen             destino            prot  flags    datos    IP
 1  13:10:01.000  10.8.1.12:40950    10.8.2.10:8443     tcp   SYN          0    60
 2  13:10:01.002  10.8.2.10:8443     10.8.1.12:40950    tcp   SYN+ACK      0    60
 3  13:10:01.003  10.8.1.12:40950    10.8.2.10:8443     tcp   ACK          0    52
 4  13:10:01.010  10.8.1.12:40950    10.8.2.10:8443     tcp   ACK        300   352
 5  13:10:01.012  10.8.2.10:8443     10.8.1.12:40950    tcp   ACK          0    52
 6  13:10:01.250  10.8.2.10:8443     10.8.1.12:40950    tcp   ACK        700   752
 7  13:10:01.251  10.8.1.12:40950    10.8.2.10:8443     tcp   ACK          0    52
```

The columns are the packet number, the time in UTC, source, destination, protocol, flags, bytes of data and bytes of the IP packet.

1. **Separate by direction.** Packets 1, 3, 4 and 7 go from the office to the visitor log. Packets 2, 5 and 6 come back.
2. **Count.** Four packets out and three back.
3. **Add up the bytes.** Out, 60 + 52 + 352 + 52 = 516. Back, 60 + 52 + 752 = 864.
4. **Fill in the times.** The start is the time of the first packet **in that direction**, and the end, that of the last.

That leaves two lines, with the nine fields used throughout the stage:

```text
inicio,fin,origen,puerto_origen,destino,puerto_destino,protocolo,paquetes,bytes
2026-11-04T13:10:01.000Z,2026-11-04T13:10:01.251Z,10.8.1.12,40950,10.8.2.10,8443,tcp,4,516
2026-11-04T13:10:01.002Z,2026-11-04T13:10:01.250Z,10.8.2.10,8443,10.8.1.12,40950,tcp,3,864
```

The fields are start, end, source, source port, destination, destination port, protocol, packets and bytes. Their names stay in Spanish because the files and programs use them that way.

The `Z` at the end means **UTC**, the reference time, the same all over the world. In Argentina, which is three hours behind, it was 10:10. Times are saved in UTC so you can compare logs from machines whose clocks are set to different zones.

## Which bytes to add up

The table has two size columns, and both tell the truth:

- **datos** (data) is what the program sent;
- **IP** is the whole IP packet: the data plus the headers, the information that IP and TCP or UDP add so that it arrives.

In this stage **you add up the IP column**. A packet with no data, such as an `ACK`, also travels and takes up 52 bytes. If you added only the data, the outbound flow would give 300 instead of 516.

With `tcpdump`, the program that reads captures, you have to look carefully at which is which. This is packet 4, read with `-v`, which adds the IP details:

```text
13:10:01.010000 IP (tos 0x0, ttl 64, id 4, offset 0, flags [DF], proto TCP (6), length 352)
    10.8.1.12.40950 > 10.8.2.10.8443: Flags [P.], …, length 300
```

The first `length`, in brackets, is the IP packet’s: 352. The last one is the data’s: 300.
