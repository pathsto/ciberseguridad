---
original: 4e950da341e2
---
# It got lost, but what got lost?

## What UDP doesn’t promise

UDP sends separate messages and keeps track of none of them. Each one:

- **Can be lost.** A device along the way discards it, or the socket’s queue is full. UDP doesn’t send it again or give notice.
- **Can be repeated.** The network can deliver two copies of the same datagram, the second one much later.
- **Can arrive in another order.** Two datagrams can take different times, and the second can arrive first.

And the checksum? It detects damaged data. A datagram that fails the sum is discarded silently: for the program, it’s one more loss. It numbers nothing, so it’s no use for seeing gaps, copies or disorder.

Inside your machine it’s hard to see any of this. That a thousand messages to `127.0.0.1` arrive in order says nothing about how the program will behave on a network.

If the program needs any of this, it has to do it itself. The first thing anyone thinks of is retrying.

## Two stories, the same screen

The counter sends `2 pizzas`, waits a second, gets nothing and sends the same thing again.

**A. The request got lost.**

```text
counter                            kitchen
   |---- 2 pizzas ------X             |   never finds out
   |     (timeout)                    |
   |---- 2 pizzas ------------------->|   notes it: 1 so far
   |<--- noted -----------------------|
```

**B. The reply got lost.**

```text
counter                            kitchen
   |---- 2 pizzas ------------------->|   notes it: 1 so far
   |             X------- noted ------|
   |     (timeout)                    |
   |---- 2 pizzas ------------------->|   notes it: 2 so far
   |<--- noted -----------------------|
```

In A, two pizzas come out. In B, four. Cover the kitchen’s column and compare what the counter sees: a send, silence, another send, “noted”. It’s the same. **The client can’t tell them apart**, and waiting longer doesn’t fix it: it changes how often it happens, not what’s known when it does.

So, after a silence, there are two ways to go:

- **Don’t retry:** the order may be left undone.
- **Retry:** the order may be done twice.

## Making repetition harmless

Sometimes repeating makes no difference. A message like “the price of the mozzarella is 9000” leaves the same state whether it’s applied once or three times. An operation like that is called **idempotent**. “Raise the price by 500” isn’t. When you can choose, it’s better to design messages of the first kind. They aren’t magic either: if an old copy arrives after a new price, it overwrites it.

“Note down 2 pizzas” isn’t idempotent. There, the server needs to recognize the copies:

1. The client gives each order an **identifier**, and chooses it **only once**, when the order is born. The retry carries the same one.
2. The server keeps which identifiers it has already handled and **what it answered**.
3. If a known one arrives, it doesn’t note it again, but it does answer again.

Point 3 has two halves. If the server discards the copy and stays quiet, the client still knows nothing.

Comparing the text doesn’t work: two customers can order `2 pizzas` a minute apart, and that’s four pizzas. Neither does the source port: if the counter’s program closes and opens again, it may leave from another one.

## How far the fix goes

With an identifier and memory, each order is done **at most once**. That isn’t the same as “exactly once”: if all the attempts are lost, it’s done zero times. And it depends on three things:

- **The server’s memory.** If it restarts and only kept it in the process, it forgets everything. The next retry looks new to it.
- **How long it remembers.** There’s no maximum time for an old copy to turn up. RFC 8085 recommends coping with those that arrive within two minutes.
- **The identifier not repeating** between different orders, nor between two clients.

And if you use TCP, which does resend what gets lost? It helps with losses along the way, but if the connection breaks before the reply, the client is back in the same doubt. That’s why this will also be useful with other protocols.

## You decide

A fictional plant nursery controls its watering over UDP. Two messages are being discussed: `regar 5`, which waters five more minutes, and `regar hasta 10:35`, which stays open until that time. Before the check, think about which one you’d retry without an identifier and what would have to happen for it to go wrong anyway.

## To take with you

- A port identifies a place of delivery on a host, for one protocol. It doesn’t identify a program or prove who’s sending.
- A send that finishes without an error only says that your system accepted it.
- Silence doesn’t say what failed. A refusal says something about one earlier send, not about all of them.
- A retry without an identifier can execute twice. With an identifier and memory, at most once.

> **Source:** what UDP doesn’t guarantee, from [RFC 768](https://www.rfc-editor.org/rfc/rfc768.html) and §3.3 of [RFC 8085](https://www.rfc-editor.org/rfc/rfc8085.html), which is also where the two minutes come from; the queue filling up, from [§5.1 of Computer Networks: A Systems Approach](https://book.systemsapproach.org/e2e/udp.html); discarding by checksum, from §4.1.3.4 of [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html). Identifiers, “at most once” and idempotent, from [§5.3](https://book.systemsapproach.org/e2e/rpc.html) of the same book, by Larry Peterson and Bruce Davie. They are only linked. The cases and the diagrams are our own.
