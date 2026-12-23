---
original: 0491df05a281
---
# Where the list comes from

## Two papers that don’t say the same thing

There are two sources for writing the list. The **task list** says what is needed. The **log** says what happened. Neither is enough alone:

| It’s in… | What it may be | What you do |
| --- | --- | --- |
| both | something necessary, with its exact name and port | allow it |
| only the log | a program that reports how it’s used, something nobody wrote down, something that shouldn’t be there | don’t allow it; ask |
| only the tasks | something that wasn’t due in those days | allow it; zero appearances don’t prove it’s unnecessary |

The most comfortable mistake is to copy into the list everything that shows up in the log. That approves whatever is there, including what you wanted to find.

Each line carries next to it the task that needs it. If tomorrow the task is gone, so is the line.

## Exact

A wildcard such as `*.barnices.example` allows every name that ends that way. If the supplier also has a forum where anyone writes, that gets in too. The same goes for the port: allowing `precios.barnices.example` on 8443 doesn’t call for allowing it on 443. NIST’s guide asks for rules as specific as possible, based on what the approved applications need.

Being exact has a cost: if the supplier changes a name, the task breaks and someone has to look into why. With a log of rejections, it’s found quickly. If the names change without notice and the supplier offers no fixed one, a wildcard can be accepted: with the reason written down, and after finding out who can create names under it.

## Why the address isn’t enough

A router can filter by address without help from a proxy. Why complicate things? Look at three requests from the kite workshop:

| Day | Name | Address that day |
| --- | --- | --- |
| Monday | `telas.example` | `203.0.113.40` |
| Wednesday | `telas.example` | `203.0.113.41` |
| Wednesday | `encuestas.example` | `203.0.113.40` |

On Monday someone writes in the filter “allow `203.0.113.40`, port 443, to download the fabric catalog.” On Wednesday two things happen:

- **The address changed.** The catalog is at another one and the filter cuts it off, though the task hasn’t changed. The owner of a name can change its address whenever they like, and that’s what DNS is for.
- **The address is shared.** `encuestas.example` (surveys) answers at the allowed address, and the filter lets it through. Many sites with different owners use the same company’s servers.

It fails both ways: it cuts off what’s necessary and opens what nobody approved. Allowing all of that company’s addresses fixes the first and makes the second worse.

The address does work when you control it and nobody shares it, like that of the workshop’s proxy and DNS server.

## The name doesn’t say everything either

The proxy believes the name it was asked for and connects to that server. It doesn’t see what is said inside the tunnel. If that server also serves other sites, the proxy can’t be sure which one the program talked to. The list of names is more precise than the list of addresses, but it doesn’t check what was done at the other end.

## To complete: the fabrics

The workshop writes its list. The task says: “On Mondays, download the catalog from `telas.example`, port 443.” Complete the last column:

| In the week’s log | Times | Does it go in the list? |
| --- | --- | --- |
| `telas.example:443` | 1, on Monday | yes: the task calls for it |
| `encuestas.example:443` | 1, on Wednesday | … |
| `telas.example:8080` | 1, on Tuesday | … |

> **Source:** specific rules based on what applications need, and a comment per rule, from §5.2.2 of NIST’s [SP 800-41](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), public domain. That one server can serve several names, from §7.2 of [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), and that the proxy forwards what goes through the tunnel without interpreting it, from its §9.3.6; it’s only linked. The cases and the tables are our own.
