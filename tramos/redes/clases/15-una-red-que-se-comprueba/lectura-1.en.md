---
original: 2339af4235b2
---
# The table first

## Three networks and a router

Fictional case. A carpentry workshop with a shop front has three small networks, joined by a router:

| Network | IPv4 | IPv6 | Who is on it |
| --- | --- | --- | --- |
| `trabajo` (work) | `10.51.10.0/24` | `2001:db8:51:10::/64` | `banco`, the workshop’s computer |
| `servicios` (services) | `10.51.20.0/24` | `2001:db8:51:20::/64` | `sierra`, the saw’s web panel, and `nombres`, the DNS |
| `invitados` (guests) | `10.51.30.0/24` | `2001:db8:51:30::/64` | the phones of people who are waiting |

Separating them doesn’t protect anything yet. A router passes packets from one network to another: that’s its job. There is a separation only once someone decides **what can talk to what** and the router enforces it.

The usual thing is to open the rules file and start writing. The problem shows up later: nobody can say whether a rule is right, because there is nothing to compare it with. That’s why the order is the other way round: first a table in plain language, then the rules and, at the end, one test per row.

## A worked case

| # | From | To | Protocol and port | Over | Allowed? | Why |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `trabajo` | `sierra` | TCP 8080 | IPv4 and IPv6 | yes | whoever is cutting checks on the panel how much is left |
| 2 | `trabajo` | `nombres` | UDP and TCP 53 | IPv4 and IPv6 | yes | the machines use names, not addresses |
| 3 | `invitados` | `nombres` | UDP and TCP 53 | IPv4 and IPv6 | yes | the same |
| 4 | `trabajo` | the router | TCP 22 | IPv4 and IPv6 | yes | it’s administered from there |
| 5 to 7 | each network | the router | neighbor messages | IPv6 | yes | without this, IPv6 doesn’t work |
| 8 | `invitados` | `sierra` | TCP 8080 | IPv4 and IPv6 | **no** | the saw can be stopped from the panel |
| 9 | `invitados` | the router | TCP 22 | IPv4 and IPv6 | **no** | no visitor administers the router |
| 10 | `sierra` | `banco` | TCP 22 | IPv4 and IPv6 | **no** | a panel has nothing to start |
| — | everything else | | | | **no** | nobody asked for it |

Neighbor messages are the ones IPv6 uses to find out the physical address of the machine next door, the job ARP does in IPv4. If the router drops them, no other row works over IPv6.

Look at how it’s made:

- **Each row says who starts.** Row 1 lets `banco` open a connection to `sierra`. The reply comes back over that same connection and isn’t another row. Row 10 is another question: whether `sierra` can **start** one with `banco`. Row 1 working says nothing about row 10.
- **Each row can be tested.** It has a source, a destination, a protocol and a port. “Guests shouldn’t be a nuisance” is an intention: there is no request that puts it to the test.
- **Each address family is a separate test.** Row 1 is two tests, one over IPv4 and another over IPv6. Row 2 is four.
- **Each reason is something the workshop needs.** “Because DNS uses port 53” explains the number, not the permission.

## The rows that say no

If everything else is forbidden, why write rows 8, 9 and 10? Because a general ban doesn’t test itself. Those rows pick the requests that would do the most harm and turn them into a test with an expected result. The ones worth writing:

- what someone has already tried or asked for;
- what holds personal data or moves a machine;
- what sits next to something allowed: the same server from another network, the same path in the other direction;
- the router itself, which is a destination too.

## What the table can’t say

`banco` and another computer in the workshop are on the **same** network. Their packets go straight across, without passing through the router, so no row of this table can allow or stop them. If two machines have to be kept apart, they go on different networks, or each one carries its own filter.

And there is a decision hidden in the word “from.” A row’s source is **the interface the request comes in on**, not the address the packet states. Your router sets the interface. The source address is written by whoever sends.

> **Source:** that only what is necessary is allowed, and to the machines that need it, from §4.1 of NIST’s [SP 800-41](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), which is in the public domain; that DNS lookups can go over UDP or TCP, from its §4.1.3. What neighbor messages do and how they relate to ARP, from §3 of [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861.html); that the router must not drop them, from §4.4.1 of [RFC 4890](https://www.rfc-editor.org/rfc/rfc4890.html). Both are only linked. The case and the table are our own.
