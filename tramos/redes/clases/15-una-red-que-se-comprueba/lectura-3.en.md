---
original: 5817c940905d
---
# Testing what has to fail

## A “no” that proves nothing

Row 8: guests don’t open the saw’s panel. Someone tests from a customer’s phone and it doesn’t open. Is the row met?

We don’t know yet. A request that **works** proves quite a lot: there was a path, someone was listening and nobody stopped it. One that **doesn’t work** can have many causes, and the rule is only one of them:

- `sierra` has no route to reply to the `invitados` network;
- the router doesn’t forward that address family;
- the panel is off, or listens only on IPv4;
- the phone has no IPv6 address.

In all four cases the test says “it doesn’t open,” even if the rule is wrong, or doesn’t exist. And the day someone repairs the route, the panel is left open. **One fault can hide another.**

## The control test

The question that separates the causes is: **does the same request work without the rule?** The same one: same source, same destination, same port, same family. On an isolated test network you remove the rules, try, load them again and try once more.

| Without rules | With rules | What you can say |
| --- | --- | --- |
| works | doesn’t work | the filter stopped it |
| doesn’t work | doesn’t work | nothing about the rule: something else has to be repaired first |
| works | works | the row isn’t met |

Between the two attempts, change nothing else. If you also turned on the server, you don’t know which of the two changes made the difference. And this is done **only on your test network**: on a network in use, removing the filter to test it leaves it open.

The workshop’s case, calculated with `red.py`: without rules, `clienta` (the customer) opens TCP 8080 on `sierra`; with rules, it gets no reply.

## What each way of failing says

What whoever makes the request sees is already a clue:

- **No reply.** It waits until the timeout. That’s what a `drop` produces, and so does a missing return route.
- **Refused.** Someone answered no. It may be the server, because nobody is listening on that port: then the request **arrived** and the filter let it through. Or it may be the router, if the rule says `reject` instead of `drop`.

To see which one it is, you look at **both interfaces** of the router:

| On the incoming one | On the outgoing one | What it says |
| --- | --- | --- |
| the request | nothing | it didn’t cross the router |
| the request | the request, with no reply | it crossed: the filter didn’t stop it |
| the request and a refusal | the request and a refusal | it reached the server, which said no |
| the request and a refusal | nothing | it didn’t cross, and the router answered no |
| the request | the request and the reply | it crossed, and what was stopped was the way back |
| nothing | nothing | it didn’t reach the router: the problem is before it |

Careful with the first row. “It didn’t cross” isn’t the same as “the rule dropped it”: a router that doesn’t forward IPv6 looks the same. The captures say **where** the request stopped; the control test, whether it was **because of the filter**.

## A “yes” isn’t good for the other side either

- Testing from `trabajo` proves nothing about `invitados`. They are different rules.
- Testing from the router doesn’t test `forward`: what it creates goes out through another chain.
- Testing over IPv4 doesn’t test IPv6.
- `banco` being able to open something on `sierra` doesn’t say whether `sierra` can open something on `banco`.
- One table of rules accepting a packet isn’t the last word either: an `accept` decides within its chain, and another chain in the same place can drop the packet afterwards. A `drop` is final.

That’s why the test is done row by row, from the source the row states. And that’s why each one should keep four things: the exact request, what was expected, what was seen and the control test.

## To decide without help

Fictional case. A botanical garden has the same three networks. Its table says `invitados` doesn’t reach `riego` (irrigation), TCP 5000, over IPv6. Someone tests from a phone on `invitados`: no reply. They write down “met.” On the same sheet, two lines further down, it says that from `trabajo`, over IPv6, `riego` doesn’t answer either, and that “someone should look into it.”

Before the check, write down: what connection there may be between the two lines, which test you would do first and what you would change on the sheet. The reading doesn’t solve it.

## To take with you

- First the table, then the rules. Without a table there is nothing to compare with.
- A row can be tested, says who starts and is good for one address family at a time.
- The guide supports the general “no” and the way to restrict. The “yes” is supported by a need.
- Before believing a block, check that the path works without the rule.
- Your project is going to have rows this example doesn’t. A router that hands out DHCP and IPv6 advertisements receives other requests.

> **Source:** that a machine answers with a refusal if nobody listens on the port, from §3.5.2 of [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html), which is only linked; that the default reply of `reject` is an ICMP notice, and that an `accept` may not be final while a `drop` is, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html), which is only linked. The cases and the tables are our own; the workshop’s results were calculated by `red.py`.
