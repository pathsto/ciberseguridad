---
original: 9fb61bccd3d9
---
# Dividing a block without overlaps

## Where the addresses come from

For an internal network you don’t need to ask anyone for addresses. There are three **private** blocks, reserved for that:

- `10.0.0.0/8`
- `172.16.0.0/12`, which goes up to `172.31.255.255`
- `192.168.0.0/16`

Any organization can use them internally, and that’s why they aren’t unique: the same address can be in use on many networks that know nothing about each other. It’s no use for finding a machine from the internet.

A **block** is a set of consecutive addresses with the same prefix. Dividing it means cutting it into smaller networks, one for each group of machines.

## How many machines fit

A network with prefix /n has $2^{32-n}$ addresses. Two aren’t given to any machine:

- the first one, with all the machine bits set to 0, is the **network address**: it names the network;
- the last one, with all of them set to 1, is the **broadcast** address: what’s sent there is for every machine on that network.

The exception is /31: on a point-to-point link, which joins only two machines, both addresses are for them.

| Prefix | Addresses | Can be assigned |
| --- | --- | --- |
| /28 | 16 | 14 |
| /27 | 32 | 30 |
| /26 | 64 | 62 |
| /25 | 128 | 126 |
| /24 | 256 | 254 |
| /23 | 512 | 510 |

Of those that can be assigned, **one is for the router**, which has an address on each network it joins. If there are 30 machines, you need 31 addresses: /27 isn’t enough.

## The four conditions

A plan is valid if each network:

1. **Is big enough** for its machines and the router.
2. **Is aligned**: it starts where a network of its size can start. A /26 starts at a multiple of 64.
3. **Fits** in the block, from the first address to the last.
4. **Doesn’t overlap** another one: they share no address.

The second is the least intuitive. Why can’t there be a /26 network that goes from `.100` to `.163`? That’s 64 consecutive addresses. But 100 is `01100100` and 163 is `10100011`: they already differ in the first bit. They don’t share the first 26 bits, so no /26 prefix brings them together. `192.168.60.100/26` is the address of a machine, and its network is `192.168.60.64/26`.

## A worked case

Fictional case. A club has the block `192.168.60.0/24` and three groups: hall, 50 machines; storeroom, 25; cameras, 10.

**First, the size.** Add the router and find the smallest network that’s big enough:

| Network | With the router | Prefix | Addresses |
| --- | --- | --- | --- |
| Hall | 51 | /26 | 64 |
| Storeroom | 26 | /27 | 32 |
| Cameras | 11 | /28 | 16 |

**Then, the place.** It’s best to place the largest one first, because it has the fewest places where it can start:

| Network | Network address | Last (broadcast) |
| --- | --- | --- |
| Hall | `192.168.60.0/26` | `192.168.60.63` |
| Storeroom | `192.168.60.64/27` | `192.168.60.95` |
| Cameras | `192.168.60.96/28` | `192.168.60.111` |

**Finally, the four conditions.** Each network is big enough; 0, 64 and 96 are multiples of 64, 32 and 16; all of them end before `.255`; and each one starts after the previous one ends.

It isn’t the only answer. The cameras at `192.168.60.240/28` also meet everything, and leave room next to the storeroom for it to become a /26 if it grows. When that happens, the prefix will have to be changed on all its machines and on the router. Two different plans can both be valid. To choose, you have to think about what’s going to change, and write down the reason.

## To decide without help

Fictional case. A workshop has the block `192.168.70.0/25`. Someone proposes this plan and says: “The sizes are big enough and each network starts at a multiple of its size: it’s fine.”

| Network | Machines | Proposal |
| --- | --- | --- |
| Shop floor | 45 | `192.168.70.0/26` |
| Office | 20 | `192.168.70.64/27` |
| Cameras | 8 | `192.168.70.80/28` |

Before the check, write down the first and last address of each network and decide whether you accept the proposal. The reading doesn’t resolve it.

## Takeaways

- Two addresses are on the same network **according to a prefix**. Without it, the question has no answer.
- Each machine decides with its own prefix. Two machines can disagree, and the mistake may show only in the reply, or not show at all.
- A network of $2^k$ addresses starts at a multiple of $2^k$. Having enough consecutive room isn’t enough.
- A plan is checked against four conditions, not against a single right answer.

> **Source:** the three private blocks, and that their addresses aren’t unique outside each organization, from §3 of [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918.html). The address with all the machine bits set to 1 as broadcast, and that neither that one nor the one with all of them set to 0 is given to a machine, from §3.2.1.3 of [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html#page-29). The /31 exception, from §2.1 of [RFC 3021](https://www.rfc-editor.org/rfc/rfc3021.html). That networks brought together under one prefix have to share it, from §3.3.5 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html). All of that is link only. The cases, the tables and the calculations are our own.
