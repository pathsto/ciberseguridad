---
original: b24d717cf142
---
# A question isn’t a visit (8 min)

Before connecting to a site, a program almost always needs its IP address. It asks the **DNS** (*Domain Name System*), the system that says which address belongs to each name. In a small network, hosts ask a server of their own, the **resolver**, which looks up the answer and keeps it for a while. If the resolver writes down each question, you get a log that is very useful and very easy to misread.

**Fictional case.** A candle workshop has its hosts on the network `10.9.1.0/24`, and its resolver is `10.9.2.53`. This is one line from its log:

```text
id   hora UTC      cliente    nombre             tipo  resultado  respuestas   ttl
D12  14:05:12.300  10.9.1.26  parafinas.example  A     NOERROR    192.0.2.61   300
```

The columns are id, time in UTC (`hora UTC`), client (`cliente`), name (`nombre`), type (`tipo`), result (`resultado`), answers (`respuestas`) and TTL.

It says that at that time a question reached the resolver from `10.9.1.26`: which IPv4 address (type `A`) does `parafinas.example` have. The answer was `192.0.2.61`, and it can be reused for 300 seconds: that is the TTL. `NOERROR` means there was no error; `NXDOMAIN`, that the name doesn’t exist.

## What the line doesn’t say

- **That there was a connection.** Asking for an address and using it are two steps, and the second may never come. A browser can ask in advance for the names behind the links on a page, in case someone clicks them. It’s called *dns-prefetch*.
- **Who it was.** There’s an address, not a person. It doesn’t say which program asked either.
- **Which host it is.** `10.9.1.26` is a number on loan, and tomorrow another host may have it.

So what is it good for? For knowing what to look for in the other logs.

> **For reference only:** the definition of *dns-prefetch*, in [Using dns-prefetch](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/dns-prefetch), from MDN. Paraphrase.

## Three logs and a solved case

Following a question takes three logs:

| Log | What it answers |
| --- | --- |
| DNS queries | Which name was asked for, from which address, and what the answer was |
| DHCP leases | Which host had that address at that time |
| Flows | Whether packets went out afterwards to the address received, and whether any came back |

**DHCP** is the service that lends hosts an address for a period of time. A **flow** is a line that summarizes the packets going in one direction, between the same addresses and ports: the way out is one and the way back is another.

The workshop wants to know what happened with query `D12`. These are the lines that matter:

```text
préstamo  K4   de 09:02:00-03:00 a 12:30:00-03:00   10.9.1.26   equipo: pedidos

id   inicio UTC    fin UTC       origen           destino          prot  paq  bytes
J31  14:05:13.010  14:05:20.400  10.9.1.26:43310  192.0.2.61:443   tcp   14    2380
J32  14:05:13.052  14:05:20.391  192.0.2.61:443   10.9.1.26:43310  tcp   16   11200
```

The first line is a lease (`préstamo`), with its start, its end and the host (`equipo`). In the flows, the columns are start (`inicio`), end (`fin`), source (`origen`), destination (`destino`), protocol, packets (`paq`) and bytes.

1. **Which host was it?** The lease is in local time, three hours behind UTC: `-03:00`. To convert it to UTC you add three hours: it runs from 12:02:00 to 15:30:00. 14:05:12 falls inside. It was `pedidos` (orders).
2. **Which address did it receive?** `192.0.2.61`, from the `respuestas` column.
3. **Did anything go there afterwards?** Yes, `J31`: same source, that destination, less than a second later.
4. **Did anything come back?** Yes, `J32`, with the addresses and ports swapped.

The conclusion carries its citations: “`pedidos` (K4) asked for `parafinas.example` (D12), and right away exchanged data with the address it received (J31 and J32).” That’s four records for a single sentence. None of them supports it on its own.

## When the third step comes up empty

That same day, another host asked for `velas-regalo.example`, received `203.0.113.9`, and in the flows there’s nothing going to that address. You can write: “it asked, and the sensor saw no connection afterwards.” The **sensor** is the program that writes down the flows, and it only sees what passes through its location.

You can’t write “nothing happened.” You still need to know whether the sensor was watching that path and whether it dropped packets. And, as you’ll see in the last block, a question can carry data all by itself.

> **Source:** the fields of a query log, and the idea that an analyst looks in it for who asked, what they asked and what the answer was, are adapted from [dns.log](https://docs.zeek.org/en/master/reference/logs/dns.html), by the Zeek Project, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in Spanish, translated here, fewer fields and our own data. The candle workshop and its logs are made up.
