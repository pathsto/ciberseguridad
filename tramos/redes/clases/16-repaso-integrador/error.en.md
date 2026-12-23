---
original: 713c8290f54f
---
# The report on the videos

Fictional case. A circus school publishes videos of its classes at `https://videos.circo.test/`. Yesterday it moved them from one server to another. Today, from the computer `sala` (the training room), the browser says the certificate isn’t valid for that name. Someone gathered this data and wrote a report. The data is right. We put it together by hand for this exercise: it isn’t from a real network.

## The data

| Machine | Address |
| --- | --- |
| `sala` | `10.144.38.20/21`, with router `10.144.32.1` and resolver `10.144.33.53` |
| previous server | `10.144.50.7`; now it serves only `fotos.circo.test` (photos) |
| new server | `10.144.50.9` |
| authoritative server for `circo.test` | `10.144.60.53` |

Everything was tested from `sala`, at 10:00:

| Test | Result |
| --- | --- |
| asking the resolver for `videos.circo.test`, type A | `10.144.50.7`, TTL 212 |
| asking the authoritative server the same | `10.144.50.9`, TTL 900 |
| requesting the page, as usual | it connects to `10.144.50.7`; certificate within its dates, from a known authority, for `fotos.circo.test`; rejected |
| requesting the page and forcing the client to go to `10.144.50.9` | `200 OK`, with the certificate checked |
| `ping` over IPv4 to `10.144.50.9`, with DF and 1408 bytes of data | it answers |
| the same, with 1409 | it doesn’t answer |

The router has these rules in `forward`, with policy `drop`:

```text
1  ct state established,related accept
2  iifname "sala" udp dport 53 accept
3  iifname "sala" ip daddr { 10.144.50.7, 10.144.50.9 } tcp dport 443 accept
4  iifname "sala" icmp type echo-request accept
```

The `sala` interface is the one for that computer’s network.

## The report

1. `sala` and the resolver are on the same network, so they talk to each other without going through the router.
2. The browser isn’t reaching the new server but the previous one.
3. If nobody touches anything, the wait is 900 seconds from 10:00: that’s the TTL the record has.
4. There’s nothing to correct in the zone: the new address is already there.
5. The videos certificate was issued wrongly. Another one that includes that name has to be requested.
6. The TCP connection to `10.144.50.7` opens: without it there would be no certificate to look at.
7. The question from `sala` to the resolver arrives because rule 2 allows UDP 53.
8. Between `sala` and the new server, a 1436-byte IPv4 packet gets through whole.
9. Rule 3 doesn’t let the new server start a connection with `sala`.

## What you have to do

**Help allowed: documentation,** as in the practice. **Three** of the nine statements don’t hold up against the data. Find them. For each one:

- say which piece of data it clashes with;
- write the correct version;
- explain what someone who believes it would do needlessly, or leave undone.

Then choose **two** of the ones that are right and write the piece of data or the calculation that supports them. Mark your three before you open the solution. You have 20 minutes.
