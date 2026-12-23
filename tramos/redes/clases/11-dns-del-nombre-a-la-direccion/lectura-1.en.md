---
original: 993d547b1f15
---
# Who asks whom

## A name takes you nowhere

Fictional case. The bicycle co-op takes bookings at `turnos.bicis.test` (*turnos* means appointments; *bicis*, bikes). When someone opens that page, their computer can’t send a packet to a name: it needs an IP address. To get it, it uses the **DNS** (Domain Name System), a system of servers that store, shared out among them, which data belongs to each name.

No server has all of it. That’s why there are three roles, and almost every fault is easier to understand if you first know which of the three spoke:

- **The program**, such as the browser, doesn’t walk through anything. It asks its system for the address, and the system sends **one** query to the resolver it has configured. That resolver’s address usually arrives with the rest of the network configuration.
- **The resolver** (recursive resolver) does the work: it asks as many servers as it needs, puts together the final answer and stores it for a while.
- **The authoritative servers** have the data. Each one answers for its own part and looks nothing up for anyone.

Queries travel in UDP messages or over TCP, to port 53. And one detail that causes confusion later: before using the DNS, the system may look at the `/etc/hosts` file. If the name is there, no query is sent.

## A tree shared out in zones

Names are read from right to left. `turnos.bicis.test.` is inside `bicis.test.`, which is inside `test.`, which is inside the **root**, the dot at the end. That dot is hardly ever written, but it’s there.

A **zone** is the part of the tree that someone manages. Its data are resource records, with four parts that matter here:

| Name | TTL | Type | Value |
| --- | --- | --- | --- |
| `turnos.bicis.test.` | 300 | `A` | `203.0.113.20` |

`A` is an IPv4 address and `AAAA`, an IPv6 one. You’ll use the TTL in the next block.

## Delegating means saying whom to ask

The `test.` zone doesn’t have the co-op’s names. It has two records that say who does:

```text
bicis.test.      86400  NS  ns.bicis.test.
ns.bicis.test.   86400  A   203.0.113.53
```

The **NS** record delegates: “for `bicis.test.`, ask `ns.bicis.test.`”. It carries a name, not an address. A zone can have several NS records, and it should: if one server doesn’t answer, the resolver tries another.

The second record is a **glue record**: the address that helps you get there. Why is it needed? Because `ns.bicis.test.` is **inside** what is being delegated. Without that line, to learn the server’s address you would have to ask that same server. If the NS named one outside, for example `dns-bicis.test.`, its address could be found separately.

And what if a server is asked for a name that isn’t in any of its zones? It usually **refuses** the query (`REFUSED`). That doesn’t say the name doesn’t exist: it says it isn’t its business.

## A worked resolution

This is a test root, made for this class. The resolver starts with nothing stored. The only thing it knows beforehand is the address of a root server: `192.0.2.53`. It’s looking for `turnos.bicis.test`, type `A`:

| | The resolver asks | It answers | Why |
| --- | --- | --- | --- |
| 1 | `192.0.2.53`, the root | “I don’t know. `ns.test.` handles `test.`, at `198.51.100.53`” | Its zone only has that delegation |
| 2 | `198.51.100.53`, `test.` | “I don’t know. `ns.bicis.test.` handles `bicis.test.`, at `203.0.113.53`” | The same, one level down |
| 3 | `203.0.113.53`, `bicis.test.` | “`203.0.113.20`, TTL 300” | The record is in its zone |

Notice three things:

- **The question was always the same**, with the whole name. What changed was whom it was put to. This is the simplest form: some resolvers show each server only the part of the name it needs. The walk is the same.
- **“I don’t know, ask them” isn’t an error.** It’s a **referral**, and it’s the correct answer from a server that delegated that part.
- **The computer didn’t do that walk.** It sent one query and received one result. If something goes wrong in step 2, all it sees is that its resolver couldn’t do it.

When it finishes, the resolver doesn’t store only the address. It also stores the two referrals. If right afterwards it’s asked for another name in `bicis.test.`, it starts straight from step 3.

> **Source:** the tree, the zones, the records and the walk from server to server, from §9.3.1 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/applications/infrastructure.html), by Larry Peterson and Bruce Davie. The difference between looking something up for someone and referring them, and what glue is for, from §§4.2.1 and 4.3.1 of [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034.html), and that the resolver tries another server, from §5.3.3 of the same RFC. The names of each role, from [RFC 9499](https://www.rfc-editor.org/rfc/rfc9499.html). The refusal, from §2.2 of [RFC 9520](https://www.rfc-editor.org/rfc/rfc9520.html). That a resolver may show only part of the name, from the `qname-minimization` option in the [BIND reference](https://bind9.readthedocs.io/en/stable/reference.html). Port 53, from §4.2 of [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html). `/etc/hosts`, from §5.1.1 of the [Debian Reference](https://www.debian.org/doc/manuals/debian-reference/ch05.en.html). That `.test` is reserved for testing, from §6.2 of [RFC 6761](https://www.rfc-editor.org/rfc/rfc6761.html). All of that is only linked. The case, the zones and the tables are our own.
