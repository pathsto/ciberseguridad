---
original: 930883bf203d
---
# The way back is decided separately

## Two trips, not one

A `ping` sends a request and waits for a reply. The reply is a new packet: the plotter creates it, it leaves from `192.168.20.30` and goes to `192.168.10.20`. The plotter doesn’t “return” it the way it came. It looks at **its own** table, with the new destination, and chooses a row. Then `r2` and `r1` do the same.

| | Destination looked up | Tables that decide |
| --- | --- | --- |
| Way there | `192.168.20.30` | till, r1, r2 |
| Way back | `192.168.10.20` | plotter, r2, r1 |

Three consequences follow:

- That `r1` and `r2` know how to reach the workshop says nothing about whether they know how to reach the counter. They are different rows.
- The way there and the way back can use different paths, and that alone isn’t a fault. But it doesn’t always work: depending on the `rp_filter` setting, a Linux machine may discard a packet if the reply wouldn’t go out through the same interface it came in by.
- If the way back fails, the plotter **received** the request. It’s on and connected, and from the till it looks as if it were off.

## What silence says

A `ping` with no reply means one thing only: in that time, the till didn’t receive a reply. The request may have been lost, the reply may have been lost, or the plotter may not have replied because it’s off or because a filter ignores those requests. **The silence is the same in every case.**

Sometimes there isn’t silence, and it pays to read the message. If the route is missing on the till itself, the error shows up at once and nothing goes out. If it’s missing on a router, that router **may** report that there is no route, but it reports it **to whoever sent that packet**. On the way there, to the till. On the way back, the lost packet is the plotter’s, so the notice goes to the plotter and the till never finds out.

## The observation that separates them

You have to look somewhere else: at the destination’s interface. On the plotter, a capture with `tcpdump` while the till runs `ping` can show three things:

| At the plotter’s interface | What is ruled out | Where to go on |
| --- | --- | --- |
| The request doesn’t show up | That the problem is only on the way back | The way there: till, r1, r2, hop by hop |
| The request shows up and no reply goes out | A break on the way there | The plotter: its table, and whether it answers those requests |
| The request shows up and the reply goes out | The way there and an empty table on the plotter | The way back: the next hop it used, r2, r1 |

Each capture speaks about the interface where it was taken and about that moment. The request may also not show up because you looked at another interface. That’s why it helps to have alongside it a capture in which something **does** show up.

## Fixing one fault can reveal another

If the way there and the way back fail at the same time, repairing the way there changes nothing at the till: the silence goes on. It’s easy to conclude that the fix was wrong and undo it. The capture at the destination says something else: before, the request didn’t arrive, and now it does. That’s progress, even if the till can’t see it.

## To decide without help

Fictional case. From the till, the `ping` to the plotter gets no reply. From `r2`, the `ping` to the plotter works fine. “Then the plotter replies and the problem is between the till and r2,” someone says.

Before the check, write down what the `ping` from `r2` proves and what it doesn’t. Hint: look at which address the plotter replies to in each case and which row it would use. The reading doesn’t solve it.

## To take away

- Of the rows that cover the destination, the one with the longest prefix is used. The default route covers them all and loses to all.
- Each machine decides a single stretch, with its own table. A correct table isn’t enough if the router doesn’t forward.
- The way back is decided separately from the way there, with another destination and from the other end.
- A `ping` with no reply doesn’t say which of the two is missing. An observation at the destination does.

> **Source:** that a machine chooses the route by each packet’s destination address, from §3.3.4 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), by Larry Peterson and Bruce Davie. That a router without a route may report it, and that it reports it to the source of that packet, from “Destination Unreachable Message,” in [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html). `rp_filter`, from the [Linux kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html). All three are only linked. The case, the tables and the reasoning are our own.
