---
original: 1a71f9187618
---
# How far did it get?

In the other classes you knew where to look: it was in the title. Not here. A message appears and you have to decide where to start.

A request for a page goes through several stages, always in the same order: finding the address, choosing which way it goes out, crossing the routers, opening the connection, checking the certificate if it’s HTTPS and only then asking. An error message tells you which one it stopped at. That’s enough to stop checking the earlier ones.

## What has already happened and what is still in doubt

| What you see | What has already happened | What is still in doubt |
| --- | --- | --- |
| `NXDOMAIN` | a DNS server answered that the name doesn’t exist | whether that’s true now or it’s a stored copy |
| *Network is unreachable* | nothing went out: your machine has no route | everything else |
| *Host unreachable* | someone, already on that address’s network, asked for it and nobody answered | whether the machine is off or the address is a different one |
| no reply | nothing for certain | whether the way there was lost, the way back was lost or someone dropped it |
| connection refused | something answered no | **who** answered |
| certificate rejected | the connection opened and the other side speaks TLS | whether it’s the server you wanted |
| `404` or `403` | all of the above, and a program read the request | what that program decided and why |
| `502` | an intermediary answered | what is going on between it and the server |

*Host unreachable* shows up in many Linux programs as `No route to host`. Don’t confuse that text with *Network is unreachable*: in the first there was a route and the last step failed.

One row misleads more than the others: **connection refused**. It seems to say “the server is there and doesn’t want to.” All it says is that a refusal came back. It may have been sent by the machine you were looking for, by another one that has that address or by a filter along the way.

## A worked case

Fictional case. In a watchmaker’s shop, the counter computer requests `http://taller.relojes.test:8081/`, which is on another network. (`taller` is the workshop.)

**First message:** the name couldn’t be resolved, and `dig` gives `NXDOMAIN`. A query went out and came back, so DNS works. The record is missing. Someone adds it.

**Second message:** `No route to host`, after a few seconds. In the capture, the *Host unreachable* notice comes from the router that is on the workshop’s network.

Did the change make things worse? No. Now the name has an address, the packet went out and reached the last router. That router asked over ARP who has the address, and nobody answered. Two causes remain: the workshop machine is off, or the address in the new record is mistyped.

Restarting DNS or checking the certificate is no use here: the request has already got past the first and hasn’t reached the second yet. What separates the two causes is comparing the address in the record with the one the machine itself shows. If it’s off, compare it with the network plan.

At the watchmaker’s it was the latter: the record said `.18` and the machine is `.81`.

## What a message keeps quiet

- **It tells the last thing, not everything.** A name can have an IPv6 address and an IPv4 one. Many programs try one and, if it fails, the other. If both fail, some show a single error. And if the second works, they show none: the first is still broken and nobody finds out.
- **It doesn’t say who is speaking.** To find out, compare the address that answered with the plan and, if you can, capture on the machine you were looking for. If you see nothing come in there, someone else answered.
- **A copy doesn’t look like a copy.** A resolver that stores an old address hands it over just like a new one. You can tell from the TTL, which keeps going down.

## To complete

Fictional case. From an ice cream shop, `https://stock.helados.test/` gives “the certificate has expired.” Someone suggests checking, in this order: the DNS record, the router’s rule for TCP 443 and the certificate’s date.

Which two items on the list have already been answered, at least in part, and why? What does the person who says “then DNS is fine” still not know? Write it down before you go on.

> **Source:** that TCP answers with a RST to a segment that belongs to no connection, from §3.5.2 of [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html), which is only linked. The rest reviews classes 4, 5, 8, 11, 12 and 13. The tables and the cases are our own.
