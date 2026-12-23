---
original: fe6e0097ea4f
---
# The edge, and what the table doesn’t see

## One switch, several networks

Separating into zones doesn’t force you to buy a switch per zone. A **VLAN** (*virtual LAN*) divides a single switch into several networks. Each port is assigned a VLAN number, and a frame only goes out through ports in the same VLAN it came in on. Two hosts plugged in side by side can end up in different networks.

Going from one VLAN to another takes something that joins them, almost always a router. That’s where the rules are, and that’s where it’s decided:

| What there is | What it stops |
| --- | --- |
| Three VLANs and a router that lets everything through between them | Nothing: the reach is that of a single network |
| Three VLANs and a router that lets only the tasks through | Whatever crosses from one VLAN to another without being a task. Inside each VLAN, nothing |

The VLAN draws the edge. **The rule decides what crosses it.**

## Two hosts that have to stay in the same subnet

Sometimes they can’t be moved. That leaves two other ways to stop the traffic between them, and neither is a router rule:

- **On the switch.** Many let you isolate ports. On a switch built with Linux the option is called `isolated`: an isolated port only communicates with ones that aren’t. If both are isolated, they don’t talk to each other, and both still get to the router.
- **On each host.** Its own firewall can reject the connections it doesn’t need, wherever they come from.

## Being inside isn’t a permission

NIST, the United States standards body, sums it up like this in its guide on zero trust: “Network location alone does not imply trust.” A request that comes from the office has to meet the same requirements as one that comes from outside, and having access to one thing doesn’t give access to another.

Zones help contain the damage. They don’t replace each server asking who you are and what you can do.

## What the count doesn’t say

The table says which connections can be opened according to the written rules. That doesn’t tell you:

- **Whether the network does what the table says.** The router may have another version loaded. You check it by testing on your own network, from the right host.
- **Whether a host that’s reached will fall.** That depends on its flaws and its passwords.
- **What happens without opening a new connection.** A USB stick, or a password stolen on one server and used from somewhere else. Also a harmful reply: whoever took over `agenda` can send bad replies to `mostrador`, which connects every day.

That’s why the result is written with care: “with these rules, there’s no path of connections from `agente` to `copias`.” It doesn’t say “the backups are safe.”

## To decide without help

Fictional case. A velodrome has a switch with three VLANs. In VLAN 10 are `agente` and `cronos`, which takes the times. In 20, `resultados` (results). In 30, `copias`. The router allows only two things: `agente -> resultados 443` and `copias -> resultados 22`. “It’s three VLANs: the agent gets to `resultados` and nothing else,” someone says.

Before the check, write the count from `agente`, which part of the sentence fails and what you would change without adding a rule. The reading doesn’t solve it.

## To take with you

- Segmentation is measured by what a compromised host reaches, directly and through others.
- Between two hosts in the same subnet, the router’s rules don’t decide.
- It matters who opens the connection. If the backup host fetches the backups, there’s no need to leave a door open towards it.
- A plan works if what’s forbidden can’t be reached **and** the tasks still work.

> **Source:** what a VLAN is, from §3.2.5 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/ethernet.html), by Larry Peterson and Bruce Davie. The `isolated` option, from [bridge(8)](https://manpages.debian.org/trixie/iproute2/bridge.8.en.html). Both are only linked. Each host’s firewall, from point 4 of [Preventing Lateral Movement](https://www.ncsc.gov.uk/guidance/preventing-lateral-movement), by the National Cyber Security Centre, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). The quote and what follows it, from §2.1, points 2 and 3, of NIST’s [SP 800-207](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf), in the public domain in the United States. Changes: paraphrased. The cases and the tables are our own.
