---
original: 89259dc4495f
---
# Four ways to end up without an address

## “The DNS is down” says nothing

A program asked for an address and doesn’t have it. It usually shows less than `dig` does. On Linux, for example, the system may tell it that the name isn’t known or that there was a temporary failure, and that failure may be a SERVFAIL or silence. Four things may have happened behind it, and each is fixed in a different place:

| What was received | What it means | Who said it |
| --- | --- | --- |
| **NXDOMAIN** | That name doesn’t exist, for any type | Almost always an authoritative server, directly or through the cache |
| **NODATA** | The name exists, but has no records of the type requested | The same |
| **SERVFAIL** | Whoever answered you couldn’t get the answer | Almost always, the resolver |
| **Silence** | No answer arrived | No one |

The first two are complete answers: someone who knows said no. The other two say nothing about the name. It may exist and be perfectly fine.

**NODATA isn’t written in the answer.** It arrives as “no error” (`NOERROR`) with no records, and you have to deduce it. It’s very common: `turnos.bicis.test` has an `A` and no `AAAA`, so whoever asks for IPv6 gets NODATA. That doesn’t prevent using the IPv4 address.

**SERVFAIL and silence are told apart by who spoke.** With SERVFAIL, your resolver is alive: it answered you, and it’s telling you that it couldn’t. The cause is usually further on: the zone’s servers don’t answer, the delegation points to one that doesn’t handle it, or a glue record is missing. As you saw with UDP, silence only says that nothing arrived in that time. First try a name from another zone on the same resolver. If it answers, the resolver is alive and may still be waiting for the servers of the zone you’re after: your program gave up first. If it doesn’t answer either, check the path to it.

## The “no” is stored too

If the resolver stored only the yeses, a misspelled name in a program would do the whole walk every time. That’s why it also stores NXDOMAIN and NODATA. This is **negative caching**.

For how long, if there’s no record to carry a TTL? Another record in the zone says so, the **SOA** (start of authority), which travels with the negative answer. **The smaller** of two numbers is used: the SOA’s TTL and its last field, `MINIMUM`. If they are 600 and 120, the “no” lasts 120 seconds.

The consequence surprises people who create a new name:

1. 10:03:00: someone tries `fichas.bicis.test` (*fichas*, record cards), which doesn’t exist. Their resolver stores NXDOMAIN until 10:05:00.
2. 10:04:00: the co-op creates the record.
3. 10:04:30: that person tries again and still sees that it doesn’t exist. Someone else, with another resolver, can already get in.

The record is fine. Deleting it and creating it again changes nothing, because the copy is somewhere else. What helps is waiting, or creating the name **before** anyone tries it.

Failures are remembered too, with a different limit: at least one second and no more than five minutes. The SOA doesn’t decide it; the resolver does.

## How to tell them apart

Two questions locate almost everything:

1. **What does my resolver answer?** An address, a “no” or a SERVFAIL. If it answers something, the path to it works.
2. **What does an authoritative server answer if I ask it directly?** That is the current data, with no copies in between.

If they don’t match, you already know where to look: in a copy that hasn’t expired or in the delegation. Asking the resolver a thousand times adds nothing, because it answers with what it stored.

One caution: some resolvers change answers on purpose, for example to block sites. They are also recommended to answer on their own that names ending in `.test` don’t exist, because those are reserved for testing. If only your resolver gives an NXDOMAIN, it may be that, an old copy or a missing delegation: ask whoever has the zone directly.

## Decide without help

Fictional case. At a plant nursery, `riego.vivero.test` (*riego*, watering; *vivero*, nursery) has given SERVFAIL since this morning. `stock.vivero.test`, in the same domain and through the same resolver, answers fine. “Then the `vivero.test` servers work, and the problem is that the watering record is missing,” says someone.

Before the check, write down what you would receive if the record really were missing, and what explains `stock` answering even if the servers are down. The answer is at the end of the practice solution.

## To take with you

- The program makes one query and the resolver does the walk. A referral isn’t an error: it’s the answer from whoever delegated.
- A change doesn’t propagate: copies expire. The last one expires at the time of the change plus the **old** TTL.
- NXDOMAIN and NODATA are answers. SERVFAIL and silence say nothing about the name.
- The “no” is stored too, for as long as the SOA says.

> **Source:** NXDOMAIN, NODATA, negative caching and the smaller of the SOA’s two numbers, from §§2 to 5 of [RFC 2308](https://www.rfc-editor.org/rfc/rfc2308.html). Resolvers that apply a policy, from [RFC 9499](https://www.rfc-editor.org/rfc/rfc9499.html). SERVFAIL, who gives it and several of its causes, from §2 of [RFC 9520](https://www.rfc-editor.org/rfc/rfc9520.html), and how long a failure is remembered, from §3.2. Which errors a program gets on Linux, from [getaddrinfo(3)](https://manpages.debian.org/trixie/manpages-dev/getaddrinfo.3.en.html); which one each answer leads to, from the [glibc 2.41 code](https://github.com/bminor/glibc/blob/glibc-2.41/resolv/res_query.c). That a resolver may take longer than whoever is asking, from `resolver-query-timeout` in the [BIND reference](https://bind9.readthedocs.io/en/stable/reference.html), ten seconds, and from `+timeout` in [dig(1)](https://manpages.debian.org/trixie/bind9-dnsutils/dig.1.en.html), five per try. What is recommended for `.test`, from §6.2 of [RFC 6761](https://www.rfc-editor.org/rfc/rfc6761.html). They are only linked. The cases and tables are our own.
