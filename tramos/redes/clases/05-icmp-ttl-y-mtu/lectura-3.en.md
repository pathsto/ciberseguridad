---
original: 68f8656fba2d
---
# When the notice doesn’t arrive

## A notice gets lost too

A notice is one more packet. It can be missing for several reasons:

- **The machine doesn’t send it.** A filter prevents it, or it has already sent too many. Routers may limit how many notices they send, and Linux does.
- **A filter discards it on the way.**
- **It has no way back.** The machine that sends it needs a route to the source, and may not have one.

And **nobody sends a notice** about a lost notice: answering one error notice with another is forbidden, so that they don’t multiply. That’s why silence identifies nothing. An absent machine, a missing route, the TTL, the size, a filter or a lost reply can all look the same.

A notice that does arrive says more, but it isn’t signed proof: it can be forged. If the decision matters, look for another observation that agrees.

## The black hole

At the clinic, someone gave `r1` a filter that discards ICMP notices “for security” and lets `ping` through. Look at what happens when `recepcion` uploads an X-ray:

1. The program opens the TCP connection. Those are small packets: they get through.
2. It sends the data in packets of 1500, with DF. They don’t fit in 1400: `r1` discards them.
3. `r1` should report “MTU 1400.” The filter doesn’t let the notice out.
4. `recepcion` never finds out. It sends packets of the same size again, and they are lost again.

The upload stands still, with no error saying why. This is called a **black hole**. It’s hard to find because what people usually try first, an ordinary `ping` or opening the connection, works. If the filter discarded all ICMP, `ping` would get no reply either, but the connection would still open and large packets would still be lost.

Some systems can detect it and shrink without anyone telling them, but it’s better not to count on that. The right thing is **not to block all ICMP**: let through at least the notices that a packet doesn’t fit. For IPv6, RFC 4890 lists the ones that must not be discarded, and *Packet Too Big* is among them.

## Reading a traceroute

Linux’s `traceroute` uses the TTL on purpose. It sends probes with TTL 1, then 2, then 3. Each router where one runs out sends a notice, and so shows its address. It sends three per hop, and prints an asterisk for each one that got no answer in time.

This output **isn’t from `traceroute`**: it was calculated by `avisos.py`, the program from the practice, with `redes/clinica-placas-calla.txt`. It has the same shape, without the times.

```text
 1  192.168.50.1
 2  10.5.0.2
 3  * * *
 4  * * *
```

It goes on the same way up to hop 8, where the program stops. Is `placas` down? In that network, the `ping` from `recepcion` to `placas` **gets a reply**. What `placas` doesn’t do is send notices, and `traceroute`’s UDP probes expect exactly that from the destination: “there is nobody on that port.”

| What you see | What it supports | What it doesn’t support |
| --- | --- | --- |
| An address | A probe reached that machine and its notice came back | That the way back is the same path |
| Asterisks at one hop, and others answer after it | Some probes went on past it; that hop’s notices are missing | That the machine is down |
| Asterisks from one hop to the end | From there on, no notice came back | That the fault is at the last one that answered, or at the next |
| An address with `!H`, `!N` or `!F` | That machine sent a notice about the host, the network or the size | The underlying cause |

A single asterisk, next to two answers, is one unanswered probe. It may be a limit on notices, and it isn’t enough to talk about losses.

Besides, `traceroute` shows only the way there, and two probes can take different paths. With another kind of probe the output may change, because filters don’t treat them all alike.

## To decide without help

Fictional case. From `recepcion` to `placas`, a `ping` with DF and 1372 bytes of data always gets a reply. With 1373, never, and no notice appears. Someone says: “1373 is too much for `ping`. Use a normal one, that works.”

Before the check, write down what you know about the path, which machine should have sent a notice and what you would change. The reading doesn’t solve it.

## To take away

- From a notice you read who sends it, to whom and what it says. It goes to the source of the discarded packet.
- With no route you look at a table; with an absent machine you look on the destination’s side.
- The MTU counts the IP headers. In IPv4 the router splits if there is no DF; in IPv6, never.
- Silence doesn’t say the cause. And without the size notices, small things get through and large ones disappear.

> **Source:** that a router may limit the notices and when they aren’t sent, from §§4.3.2.7 and 4.3.2.8 of [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html). The Linux limit, `icmp_ratelimit`, and that a reported MTU can be forged, from the [kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html). The black hole and the blocking of all ICMP, from §§2.1 and 3 of [RFC 2923](https://www.rfc-editor.org/rfc/rfc2923.html) and §1 of [RFC 8201](https://www.rfc-editor.org/rfc/rfc8201.html), which also says that there is another way to discover the MTU. The notices that must not be discarded in IPv6, from §4.3.1 of [RFC 4890](https://www.rfc-editor.org/rfc/rfc4890.html). How `traceroute` works, from [traceroute(8)](https://man7.org/linux/man-pages/man8/traceroute.8.html). All of that is only linked. The case, the calculated output and the table are our own.
