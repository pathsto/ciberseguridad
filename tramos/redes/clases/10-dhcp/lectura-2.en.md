---
original: 98ab20b1b23d
---
# With an address, but no way out

## What comes in the reply

Having an address isn’t enough to use the network. The OFFER and the ACK carry several settings, and each one answers a different question:

| Setting | Where it comes | What the machine uses it for |
| --- | --- | --- |
| Address | `yiaddr` field (“your address”) | To say who it is |
| Mask | option 1 | To know who is on its network. `255.255.255.0` is the prefix `/24` |
| Router | option 3 | To know who to hand whatever goes to another network. It’s its *default gateway* |
| DNS servers | option 6 | To know who to ask which address a name has |
| Duration | option 51 | To know how long it can use the address |
| Server | option 54 | To know who gave it the address |

The address is always in the same place in the message. The rest are **options**: a list in which each item states its code, how many bytes the value takes and the value. For example, this router, in hexadecimal:

```text
03   04   0a 28 00 01
│    │    └── the value: 10.40.0.1
│    └─────── the value takes 4 bytes
└──────────── option 3: router
```

The length counts the bytes in the value, not the items: with two routers, it says `08`. The list ends with an `ff` byte. If an option isn’t there, that setting **wasn’t delivered**, and the message carries no error.

## A worked case: which setting failed

Back to the clinic. The network is `10.40.0.0/24` and its router is `10.40.0.1`. `recepcion` received `10.40.0.114/24`. It prints on `10.40.0.30`. It can’t reach appointments, at `10.40.7.20`, or `203.0.113.50`, an outside site, even when using the number.

1. **Did it receive anything?** Yes: it has an address on this network. The exchange finished and the server works.
2. **Does it reach a neighbor?** Yes, it prints. The address and the mask are good enough for that. The mask may still be wrong.
3. **Does it reach another network by number?** No, none. Getting out takes one more setting: the router. **That’s where the problem is.**
4. **What about DNS?** You can’t tell yet. With no way out, a name fails too, even if the DNS server replies correctly.

What’s left is to look at which router it received. There are three cases:

- **It didn’t receive one.** There’s no route: the program sees an error right away.
- **An address no one has.** It asks with ARP, no one answers and it fails after a while.
- **The address of a machine that isn’t a router.** The machine receives the packets and doesn’t forward them. It usually looks like a long wait.

The third one is easy to cause. `dnsmasq`, a widely used DHCP server, delivers **its own address** as the router unless you write another one. When it runs on the router, that works. If it runs on another machine, you have to tell it which one is the router.

## Two symptoms you shouldn’t mix up

“There’s no internet” can be two very different things:

| | It received nothing | It received a wrong setting |
| --- | --- | --- |
| Address | None, or a `169.254.x.x` one | One on this network |
| Neighbors | Usually can’t reach those with addresses on this network | Usually reaches them |
| In a capture on the client | A DISCOVER that repeats, with no ACK | The complete exchange |
| Where to go next | Whether the request reaches the server, and whether it has addresses left | What each option in the ACK says |

`169.254.0.0/16` is a special range. Some machines give themselves an address from it when no one delivers one. It lets them talk to other machines on the same cable that do the same, and no router forwards it. No server handed it out: it says that the machine didn’t get its configuration, not why.

## Fill in the rest: the distribution company

Fictional case. The network is `10.60.4.0/23`, from `10.60.4.0` to `10.60.5.255`. The router is `10.60.4.1` and the DNS server is `10.60.4.9`, which doesn’t forward packets. There’s a printer at `10.60.5.70`, an invoice server at `10.60.20.8`, which is in another network, and an outside site. Three machines received this:

| Machine | Address | Router | DNS | Can’t reach… because… |
| --- | --- | --- | --- | --- |
| `ventas` (sales) | `10.60.4.71/23` | `10.60.4.1` | `10.60.4.9` | It reaches everything |
| `compras` (purchasing) | `10.60.4.72/23` | `10.60.4.9` | `10.60.4.9` | The invoices and the site, because… |
| `reparto` (delivery) | `10.60.4.73/16` | `10.60.4.1` | `10.60.4.9` | … |

Fill in the two that are missing. For `reparto`, first write which addresses it believes are on its network, and then compare that with each destination.

> **Source:** the fields and the options, from §§2 and 4.3.1 of [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html) and §§3.2, 3.3, 3.5, 3.8, 9.2 and 9.7 of [RFC 2132](https://www.rfc-editor.org/rfc/rfc2132.html). What `dnsmasq` delivers by default, from `--dhcp-option` in [dnsmasq(8)](https://manpages.debian.org/trixie/dnsmasq-base/dnsmasq.8.en.html). The `169.254.0.0/16` range, from §§1, 2.6.2 and 2.7 of [RFC 3927](https://www.rfc-editor.org/rfc/rfc3927.html). The error when there is no route, from [ip-route(8)](https://man7.org/linux/man-pages/man8/ip-route.8.html). All of that is only linked. The cases and the tables are our own.
