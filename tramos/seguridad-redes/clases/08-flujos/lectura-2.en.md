---
original: a7f241aebfaf
---
# How much silence closes a flow (8 min)

The five shared pieces of data aren’t enough. A program may use the same ports today and tomorrow, and you don’t want a single line that starts on Monday and ends on Thursday. Time is missing: **if too long goes by without packets, the flow is closed** and the next packet opens another one.

How long is too long? You choose. In this class we call it **silence**; in programs it usually appears as *inactivity timeout*. The rule is: a flow is closed when **more** seconds than the chosen number went by between two of its packets.

## A worked case

**Fictional case.** A water meter sends 60-byte packets, always with the same five pieces of data, at these times:

```text
09:00:00   09:00:10   09:00:20   09:01:05   09:01:15
```

The gaps are 10, 10, 45 and 10 seconds.

| Chosen silence | Which gaps exceed it | Flows | Total packets | Total bytes |
| --- | --- | --- | --- | --- |
| 5 s | All four | 5 | 5 | 300 |
| 30 s | The one of 45 | 2: one of 3 packets and another of 2 | 5 | 300 |
| 60 s | None | 1 | 5 | 300 |

The three rows count the same packets. **The silence changes how many lines they’re spread over, not the sum.** That’s why adding up packets and bytes works as a check: if the total is off, you’re missing a packet or counted one twice.

There’s no one right number for everything:

- **Too short:** it breaks up a conversation that only paused.
- **Too long:** it joins different things and hides the break. With 60, the meter’s 45-second gap can’t be seen.

It helps to ask which gaps are normal on that network and which ones you want to notice. And you always write down the number you chose: without it, “there were 300 flows” can’t be compared with anything.

Programs may close a flow for other reasons: memory fills up, or it has been open so long that it’s worth writing a partial line. This class’s script uses only the silence.

> **Reference only:** [RFC 5470](https://www.rfc-editor.org/rfc/rfc5470.html#section-5.1.1), §5.1.1, “Flow Expiration”, in English. Paraphrased; the case and the numbers are our own.

## Another tool, other lines

**Zeek** is a free program that watches traffic and writes logs. The one for connections is called `conn.log`. It doesn’t write one line per direction: it joins both. It calls whoever started the *originator* (`orig`), and whoever answers, the *responder* (`resp`).

This is a line from the example in its documentation, with some of the fields:

```text
ts            2020-06-05 14:39:59.305988 UTC
duration      0.06685
id.orig_h     192.168.4.76     id.orig_p   36844
id.resp_h     192.168.4.1      id.resp_p   53
proto         udp
orig_pkts     2                orig_ip_bytes   118     orig_bytes   62
resp_pkts     2                resp_ip_bytes   197     resp_bytes   141
```

`orig_ip_bytes` and `resp_ip_bytes` add up IP packets, as we do. `orig_bytes` and `resp_bytes` add up only the data.

In our format, that’s two flows. Complete the second one:

| origen | puerto_origen | destino | puerto_destino | protocolo | paquetes | bytes |
| --- | --- | --- | --- | --- | --- | --- |
| 192.168.4.76 | 36844 | 192.168.4.1 | 53 | udp | 2 | 118 |
| ______ | ______ | ______ | ______ | udp | ______ | ______ |

Write it down before going on. You’ll use it in the check.

There are two more differences worth having at hand when you compare:

- **Zeek has its own silence.** Unless someone changes it, it closes a UDP exchange after 1 minute without packets and a TCP one after 5.
- **`duration` doesn’t always reach the last packet.** In a TCP connection that closes properly, it leaves out the final `ACK`, although it does count it in the packets and the bytes.

> **Source:** the line is from [conn.log](https://docs.zeek.org/en/master/reference/logs/conn.html), Zeek documentation, by the Zeek Project, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: a selection of fields, a different layout and the time on a single line.
>
> **Reference only:** the [field reference](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) and the [default timeouts](https://docs.zeek.org/en/master/scripts/base/init-bare.zeek.html), in English.
