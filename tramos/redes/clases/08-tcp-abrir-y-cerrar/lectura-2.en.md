---
original: 3413c4ce0168
---
# Accepted, refused or no answer

## Three endings for the same `connect`

The studio calls `connect` and sends a SYN. One of three things can happen:

| What comes back | `connect` | Python shows |
| --- | --- | --- |
| A SYN+ACK | finishes without an error | nothing: it goes on to the next line |
| An RST | fails at once | `ConnectionRefusedError` |
| Nothing | waits | `TimeoutError`, when the time runs out |

**Accepted.** There was a socket in `LISTEN` and both directions of the path work: the SYN arrived and the SYN+ACK came back.

**Refused.** The SYN reached a host where nobody’s listening on that port. Its kernel answers with an **RST**. It’s the general rule: if a segment arrives for a connection that doesn’t exist, it’s answered with an RST. Look at what that proves, if there are no filters along the way: the host is on and **the way there and the way back both work**. A refusal is an answer.

**No answer.** Nothing came back. The kernel keeps trying by itself for a while and then gives up. On Linux, with the usual values, it takes about two minutes. That’s why the program sets its own limit with `settimeout`.

Sometimes there’s a fourth result, `Network is unreachable` or `No route to host`: there’s no route on your own host, the host you want is on your network and nobody answered for it, or an ICMP notice arrived. It’s about the path or a missing host, not the program.

## A filter can pass itself off as anyone

A filtering device can answer with an RST, or discard silently, even if the program is open. If there may be one in between, “refused” says that *someone* refused, and nothing more.

## When the way back is missing

The SYN+ACK is a new packet, from the library to the studio. In class 4 you saw that the way back is decided separately: it uses the tables at the other end. Suppose the library is missing that route:

```text
studio                        r1                      library
   |------- SYN ------------->|------- SYN ------------->|   it arrived
   |                          |                          |   it has no route to answer
   |   (silence)              |                          |
```

The library’s program is open, the host is on and the SYN **arrived**. At the studio there’s only silence. If the library were unplugged, `r1` would ask for it, get no answer and could tell the studio, over ICMP, that the host isn’t there (*Host unreachable*). That notice tells the two cases apart, if it arrives. If it doesn’t, they look the same.

And if the port were closed as well? The RST is also a packet and also needs a route. **With no way back there’s no refusal**: there’s silence. A timeout doesn’t tell an open program from a closed one.

## What `ss` shows at each end

At the studio, while it waits, there’s a connection in `SYN-SENT`. That only says that the SYN left and nothing came back.

At the library, you’d expect to see `SYN-RECV`. It may or may not show up:

- **If the library has no route at all to the studio**, Linux discards the attempt without storing it. `ss` shows `LISTEN` and nothing else, just as if the SYN hadn’t arrived.
- **If it has a route, but the answer gets lost further on**, the SYN+ACK leaves and `SYN-RECV` shows up. If a router reports over ICMP that there’s no route, Linux deletes that attempt.

So seeing `SYN-RECV` proves that the SYN arrived. **Not seeing it doesn’t prove that it didn’t.** What settles it is a capture on the library’s interface: there you see the SYN come in, even if the kernel discards it afterwards.

## To complete

Four attempts, no filters. Fill in what’s missing before the check:

| At the library | Way back | The studio sees | `ss` at the studio, meanwhile |
| --- | --- | --- | --- |
| The program is listening | works | … | `ESTAB` |
| Nobody’s listening | works | refused, because… | nothing: the attempt is already over |
| The program is listening | missing | … | … |
| Nobody’s listening | missing | … | … |

Which two rows can’t be told apart from the studio? What would you look at, and on which host?

> **Source:** when an RST is sent in reply, from §3.5.2 of [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html). How long Linux keeps trying, from `tcp_syn_retries` in the [kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html): 131 seconds with the default values of the newest kernel. That the attempt is discarded if there’s no route to answer, from the function `tcp_conn_request` in [net/ipv4/tcp_input.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/tcp_input.c), and that an ICMP notice deletes it, from `tcp_v4_err` and `tcp_req_err` in [net/ipv4/tcp_ipv4.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/tcp_ipv4.c), version 6.12. That a router can report that there’s no route, from “Destination Unreachable” in [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html). Links only. The case, the diagram and the tables are our own.
