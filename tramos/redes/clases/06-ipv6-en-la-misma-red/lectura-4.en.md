---
original: ebaafd926aa8
---
# Without IPv4 and without NAT

## What doesn’t notice

If IPv4 is removed from the print shop, the IPv6 side stays the same. The link-local address, the advertisements, the search for neighbors and the IPv6 routes don’t use any IPv4 address. They’re two networks on the same cables.

And yet, on Monday there are complaints.

## The four places where IPv4 stays behind

What stops working is everything that had IPv4 **written down** somewhere. Look for it in four places:

| Where | Example | What you see without IPv4 |
| --- | --- | --- |
| An address set in a program | `caja` prints to `192.168.20.30` | there’s no route there |
| The name server | `caja` asks `192.168.10.53` for names | no name works, even if its machine has IPv6 |
| The name | `trabajos.imprenta.test` has only an A record | the name exists and there’s nowhere to go |
| The program that answers | it listens on `0.0.0.0:9100` | the request arrives and is rejected |

An **A record** gives a name an IPv4 address. An **AAAA** record gives it an IPv6 one. A name can have both. And which way you ask is another matter: you can ask a name server over IPv4 and have it answer with an IPv6 address, or the reverse.

These faults are in a line: each one hides the next. If the name server doesn’t answer, you never find out that the name is missing its AAAA. That’s why, after each repair, you have to look at **whether the symptom changed** and not only whether it works.

## Two different questions

In many IPv4 networks, machines have private addresses and the router swaps them for its own when they go out to the internet. That’s **NAT**. With IPv6 it usually isn’t needed: each machine can have an address of its own that is valid across the whole internet, and the router forwards without changing it.

That’s where the sentence shows up: “without NAT, we’re all exposed.” It mixes two questions:

1. **Can it be named from outside?** The address says that. With a global one, yes.
2. **Is whoever names it let in?** A **filter** decides that: a rule that says what gets through and what doesn’t.

There’s a reason for the confusion. A router that shares one address among several machines notes down the connections that go out. If something arrives from outside that isn’t noted down, it doesn’t know whom to give it to and it stops there. It looks like a filter, but it’s an effect of those notes. If the router translates one fixed address into another, without looking at anything else, what comes from outside gets in all the same, NAT and all.

A filter can do that same thing on purpose and without translating: let through the replies to what started inside and stop what starts outside. It works for IPv4 and for IPv6. But they’re **separate rules**: one that talks about IPv4 addresses says nothing about IPv6.

So a machine having a global address doesn’t mean it’s open. It doesn’t mean it’s closed either. You have to look at the IPv6 rules and test from outside your own network, on a machine of yours.

“It’s a very long address, nobody will guess it” isn’t a filter either. Trying every address in a `/64` network is far harder than in IPv4, but every server that machine connects to sees the address it used. And one set by hand, like `2001:db8:20::30`, is among the first anyone would try.

## Decide without help

Fictional case. At a school they turn IPv4 off one Saturday as a test. On Sunday, the internal page doesn’t open by its name. Someone types the IPv6 address in the browser and it opens. “Then the server and the network are fine; we have to turn IPv4 back on,” they conclude.

Before the check, write down what that attempt proves, which places in the table are ruled out and which aren’t. The reading doesn’t solve it.

## To take with you

- The same address can be written in many forms: before comparing, bring both sides to the fixed form.
- The machine builds the link-local address by itself and it works on its cable, with the interface. The global one needs a prefix and can cross routers.
- The final part can come from the MAC, from a hash or from chance. The current recommendation is that it shouldn’t come from the MAC; your machine may do something else.
- The absence of NAT says that a machine can be named. Whether anyone can get in, the filter says.

> **Source:** that translating doesn’t give security by itself, the example of the fixed translation and that a stateful filter gives the same protection, from §2.2 of [RFC 4864](https://www.rfc-editor.org/rfc/rfc4864.html); how hard it is to search through a `/64` network, from its §4.2. That the list of name servers holds IPv4 or IPv6 addresses, from [resolv.conf(5)](https://man7.org/linux/man-pages/man5/resolv.conf.5.html). The AAAA record, and that it doesn’t matter which version it’s asked for over, from §§1 and 2.1 of [RFC 3596](https://www.rfc-editor.org/rfc/rfc3596.html). All three are only linked. The case, the table of the four places and the reasoning are our own.
