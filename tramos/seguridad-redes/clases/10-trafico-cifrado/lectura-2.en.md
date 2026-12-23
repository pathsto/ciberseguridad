---
original: 11c71b5d08a7
---
# The name you see is not always the site’s (8 min)

In many cases, the most telling piece of data about an encrypted connection is a name. You need to know where it comes from.

## What TLS leaves visible

A single address can serve many sites. That’s why the computer says which one it wants in its first message, the **ClientHello**, in a field called **SNI** (Server Name Indication). The server answers with its certificate, which says which names it is valid for.

| | Requested name (SNI) | Certificate | Path, such as `/precios`, and content |
| --- | --- | --- | --- |
| **TLS 1.2** | Visible | Visible | Encrypted |
| **TLS 1.3** | Visible | Encrypted | Encrypted |
| **TLS 1.3 with ECH** | A different name is visible | Encrypted | Encrypted |

If the certificate is missing from a TLS 1.3 record, that doesn’t mean the site has none: it travelled encrypted.

In all three cases, the addresses, the ports, the time and, more or less, how much travelled stay visible. TLS doesn’t hide the size, although each side can add padding to disguise it.

> **Reference only:** what TLS 1.3 encrypts and what happens with sizes, in §§1, 1.3 and F.3 of [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html). Records of both versions, side by side, in [ssl.log](https://docs.zeek.org/en/master/reference/logs/ssl.html), from the Zeek documentation. Paraphrased. On the Zeek page, the ESNI/ECH example is from ESNI, the earlier mechanism: there, no name stays in view.

## ECH: one name outside and another inside

**ECH** (Encrypted Client Hello) puts the real request, with its name, in an encrypted part. Outside goes another ClientHello, with a **public** name: that of the server receiving the connection, which may be a provider with thousands of sites behind it. That is the name the sensor records.

So, if a line says there was ECH and the name was `portada.example`:

- it is proven that this name was seen in TLS;
- it is **not** proven that this was the site. There may be another inside.

Nor can you be sure it was another one. Some programs send a fake extension, called GREASE, which looks like ECH and hides nothing: there, the outer name is the site’s.

And using ECH is not a sign of guilt. It may come turned on in the program, without the person having chosen it.

> **Reference only:** [RFC 9849](https://www.rfc-editor.org/rfc/rfc9849.html), §1, what it hides and what it doesn’t; §6.1, which name goes outside; §6.2, GREASE. Paraphrased.

## A proxy in the middle

A **proxy** is a program that connects on behalf of others. For an encrypted connection, the computer asks it for a tunnel with the `CONNECT` method: it gives the destination name and port, and from then on the proxy passes the bytes along without reading them.

That changes what each record says:

- The sensor sees **two** connections: from the computer to the proxy and from the proxy to the site. In the second, the source is the proxy.
- The proxy log joins both ends: which computer asked for which name. It doesn’t have the path or the content.

> **Reference only:** [§9.3.6 of RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.3.6). Paraphrased.

## A case to complete

**Fictional case.** At the sign factory, the proxy is `10.11.2.8`. These lines were left:

```text
flow    F7  16:02:10 to 16:02:31  10.11.2.8:41200 -> 198.51.100.61:443  tcp  300 packets  61,000 bytes
tls     T7  16:02:10  10.11.2.8:41200 -> 198.51.100.61:443  TLS 1.3  requested name: gases.example  ECH: no
proxy   X7  16:02:31  10.11.1.9  account: tito  CONNECT gases.example:443  result 200
```

| Claim | Category | Why |
| --- | --- | --- |
| `10.11.1.9` asked for a tunnel to `gases.example` | Proven | X7 has the computer and the name |
| `10.11.1.9` opened the price list on `gases.example` | ______ | ______ |

Complete the second one before going on. Notice which part of a page’s address reaches the proxy and which doesn’t.
