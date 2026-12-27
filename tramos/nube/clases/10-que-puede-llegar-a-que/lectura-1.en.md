---
original: b86862a8c035
---
# Address, route and permission (8 min)

In the cloud there is no cable to follow by hand. A machine, its network and its filters exist because someone wrote them in a configuration. That has an advantage: if you have the file, you can predict what reaches what without trying anything.

Two networking ideas you will use:

- A **prefix** such as `10.50.1.0/24` is a range: the addresses that start with `10.50.1.`. And `0.0.0.0/0` is **any** address, those on the internet and those in your network too.
- A **stateful** filter remembers connections. If it let one start, it lets its replies through.

## The three questions

A **subnet** is a range of addresses in your network. Each machine is in one and has a private address, which works inside. To know whether a connection gets there, ask in this order:

| Question | When it is missing |
| --- | --- |
| **Is there an address?** | One end is on the internet and the machine has no public address |
| **Is there a route?** | None of the machine's routes contains the address of the other end |
| **Is there permission?** | A firewall rule rejects it, or none allows it and the default is to reject |

A **route** says which way out leads to a range. In this class, each route says which subnets it is valid in. In Google the table belongs to the whole network, and some routes apply only to certain machines. A **firewall rule** says what is allowed or rejected.

The route is also needed to reply. If someone on the internet writes to you and your machine has no route to the outside, the reply doesn't get back and the connection doesn't open.

## A solved case

**Fictional case.** A marina has two machines:

| Machine | Address | Public | Subnet |
| --- | --- | --- | --- |
| `amarras`, the booking site | `10.50.1.10` | `198.51.100.80` | `muelle` |
| `cuentas`, the database | `10.50.2.10` | none | `oficina` |

Both subnets have a route to `10.50.0.0/16`, which is the whole network. Only `muelle` also has one to `0.0.0.0/0`, which goes out to the internet. There is a single inbound rule: anyone reaches `amarras` on port 443. Anything else that wants to come in is rejected, and going out is allowed.

**Someone at home, `192.0.2.30`, opens `amarras:443`.**

1. Address: `amarras` has a public one.
2. Route: `0.0.0.0/0` contains `192.0.2.30`, so it can reply.
3. Permission: the rule lets them in.

It gets there.

**The same person tries `cuentas:5432`.** It stops at the first question: `cuentas` has no public address.

**`amarras` tries `cuentas:5432`.** Both are in the network, so no public one is needed. The route to `10.50.0.0/16` works for both. No inbound rule names `cuentas`: permission is missing.

## The first thing missing isn't the only one

Look at the second case again. The public address is missing. If they gave it one, it still wouldn't get there: `oficina` has no route to the internet, and there is no rule that allows it.

That is why “it doesn't get there because it has no public address” is true and falls short. Writing down **the first thing** missing puts the work in order. Before you change something, look at the other two as well.

A machine with no public address can go out in other ways, such as a service that translates addresses (NAT). There is none in this class.

> **Sources:** what a machine needs to go out to the internet, from [VPC networks](https://docs.cloud.google.com/vpc/docs/vpc), “Internet access requirements”; that a route joins a destination with a way out, and that there is no physical device, from [Routes](https://docs.cloud.google.com/vpc/docs/routes); that the rules are stateful, from [VPC firewall rules](https://docs.cloud.google.com/firewall/docs/firewalls). They are by Google Cloud, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary and our own examples. The order of the three questions is this class's own. The marina is invented.
