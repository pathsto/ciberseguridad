---
original: 4326413d359d
---
# Closing takes steps too

## Each side closes its own

A connection is two counts, one in each direction, and each is closed separately. When the studio calls `close`, its kernel sends a **FIN**: “I won’t send any more”. The library may still have something to say. We go on with the case from the first reading:

| n | From | Type | `seq` | `ack` | Studio ends up in | Library ends up in |
| --- | --- | --- | --- | --- | --- | --- |
| 8 | studio | FIN+ACK | 1010 | 5011 | `FIN-WAIT-1` | `CLOSE-WAIT` |
| 9 | library | ACK | 5011 | 1011 | `FIN-WAIT-2` | `CLOSE-WAIT` |
| 10 | library | FIN+ACK | 5011 | 1011 | `TIME-WAIT` | `LAST-ACK` |
| 11 | studio | ACK | 1011 | 5012 | `TIME-WAIT` | nothing |

**The FIN takes up a number too.** The studio sends it with `seq 1010` and the library acknowledges with 1011. Sometimes segments 9 and 10 travel as one: the count is the same.

Between 9 and 10 there can be a millisecond or a week. Number 9 is sent by the library’s kernel, by itself. **Number 10 leaves when the library’s program closes**, and nobody else can decide that.

## How the program finds out

`recv` returns zero bytes, `b""` in Python. It isn’t an error or an empty message: it means that the other side has finished sending and you’ve read everything. From then on, it’s your program’s turn to close.

## `TIME-WAIT`: the wait of the one that closed first

In a close like this one, whoever sends the first FIN also sends the last ACK. And it can’t know whether that ACK arrived. So its kernel keeps the connection a while longer, in `TIME-WAIT`, even if the program has already ended. It’s good for two things:

- **Answering again** if the last ACK got lost and the other side repeats its FIN.
- **Letting delayed segments die out**, so that none of them lands in a new connection with the same addresses and ports.

What if both close at the same time? The two FINs cross on the way. Each side acknowledges the other’s FIN and neither knows whether its last ACK arrived: so **both** end up in `TIME-WAIT`.

On Linux it lasts about 60 seconds. It’s normal and goes away by itself. A client that opens three connections per second, and closes first, always has about 180 in `TIME-WAIT`, and isn’t losing anything.

It has one annoying consequence. If the one that closed first was the **server**, the `TIME-WAIT` stays on its side, with **its** port. If you restart it within that minute, `bind` fails: `Address already in use`. The fix is for the server to **always** ask for `SO_REUSEADDR` before `bind`: that way the port can be used again even if there’s a `TIME-WAIT` left. On Linux both have to have asked for it, the program that left that connection and the one starting now. Adding it after the first failure doesn’t save that restart: you have to wait.

## `CLOSE-WAIT`: your program still has to close

`CLOSE-WAIT` is on the other side: the one that **received** the FIN. It means that the other end has already closed and that your kernel is waiting for **your program** to call `close`. It has no time limit: it can last as long as the process does.

A connection in `CLOSE-WAIT` for an instant is normal. Many of them, not going down, are a fault in the program running **on that same host**. Each one takes up a descriptor, like an open file nobody closes, and the process has a maximum. When it reaches it, it can’t accept any more clients. Restarting the program clears them, and they pile up again: the fix is to close on every path through the code, also when something fails.

| | `TIME-WAIT` | `CLOSE-WAIT` |
| --- | --- | --- |
| Who has it | The one that closed first, or both if they closed at the same time | The one that received the close |
| What it’s waiting for | Time to pass | Its program to close |
| If they pile up | There are many short connections | A `close` is missing |

## Closing abruptly

Not every close is orderly. If a program calls `close` with received data it hasn’t read, its kernel sends an RST, to say that something was lost. The other side sees `Connection reset by peer`. With an RST there’s no FIN, no `CLOSE-WAIT` and no `TIME-WAIT`: the connection is deleted on the spot.

The same happens if a host loses power and comes back on. It no longer remembers the connection, and the other side never found out. When that side sends it something, the earlier rule applies: a segment for a connection that doesn’t exist gets an RST.

## You decide

Fictional case. In a school canteen, the till’s program talks to the storeroom’s. At the storeroom there are 300 connections in `CLOSE-WAIT`. At the till, 40 in `TIME-WAIT`. Someone suggests finding out why the till isn’t closing.

Before the check, write down in which of the two programs you’d look for the fault and which part of those numbers is normal. The reading doesn’t solve it.

## To take with you

- The `ack` says which byte is expected. A SYN and a FIN take up one number each; an ACK on its own, none.
- `connect` finishing without an error is up to the kernel on the other side, not its program.
- With no filters in between, a refusal proves that something went there and came back. Silence doesn’t even say whether the SYN arrived or whether the port is open.
- `TIME-WAIT` goes away by itself. `CLOSE-WAIT` goes away when the program on that host closes.

> **Source:** the steps of the close and its states, from §3.6 and figures 12 and 13 of [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html); what `TIME-WAIT` is for, from its §§3.3.2 and 3.4.1 and from §5.2.3 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/tcp.html), by Larry Peterson and Bruce Davie; the RST for unread data, from §3.6.1 of the RFC, and the host that lost its memory, from §3.5.1. The 60 seconds, from `TCP_TIMEWAIT_LEN` in [include/net/tcp.h](https://github.com/torvalds/linux/blob/v6.12/include/net/tcp.h), version 6.12. What receiving zero bytes means, from Python’s [sockets guide](https://docs.python.org/3/howto/sockets.html). `SO_REUSEADDR`, from the last example in the [socket documentation](https://docs.python.org/3/library/socket.html#example); that both have to ask for it, from `inet_bind_conflict` in [inet_connection_sock.c](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/inet_connection_sock.c), and we checked it in the practice. Links only. The case and the tables are our own; the numbers were checked by `tcp.py`.
