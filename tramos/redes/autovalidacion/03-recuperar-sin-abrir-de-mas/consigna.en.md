---
original: 2a1b7a613b0b
---

# Challenge 3 · Restore a network service without allowing extra traffic

It covers classes 10 to 14 and can be solved with what you have seen up to class 14.

**If you did only the essential classes, there is a shorter version.** The DHCP fault and question 4a use class 10, to go deeper: you can skip them. Do everything else. Validate with “essential”.

A service was moved and stopped opening. You get the configuration a machine received, the DNS answers, the router's rules and what the server presented. You look for all the faults, write the rules and the fixes, and predict what will be seen. You validate it with an agent or with the page for comparison. You do not have to wait for anyone.

- **Allowed help: documentation.** Classes 1 to 14, the command manuals and a calculator are fine. The assistant only comes in to validate.
- **Where to do it.** On paper or in a text file. Everything you need is on this page: there is nothing to install, no terminal to open and no account to have.
- **How long it takes.** Between an hour and a half and two hours. This is an estimate: we have not measured it yet. You can stop between one part and the next, and there is no limit on attempts.
- **It does not block anything.** You can go on to class 15 or to another stage even if you have not finished it.

## The case

Fictional case. **The outputs and the rules are prepared: we wrote them for the case and they do not come from a network we set up.** A ceramics workshop records every firing at `https://hornadas.arcilla.test/`. This morning they moved the service from `viejo` to `horno`, a new machine. It does not open from the `tablet` in the shop.

| Network | IPv4 | IPv6 | Who is there |
| --- | --- | --- | --- |
| `tienda`, the shop | `10.98.4.0/24` | `2001:db8:c7:4::/64` | `tablet`, `.60` and `::60`; `reparto`, the DHCP server, `.5` |
| `servicios`, the servers | `10.98.9.0/24` | `2001:db8:c7:9::/64` | `nombres`, the DNS the machines use, `.53`; `zona`, the authoritative server for `arcilla.test`, `.54`; `horno`, `.44` and `::44`; `viejo`, `.40` and `::40`; `banco`, a machine for testing, `.70` and `::70` |

`r1` joins the two networks and ends in 1 on each of them. There is no other router and no way out to the internet. The `tablet` gets IPv4 through DHCP. It builds its IPv6 from the advertisements of `r1`, and that works well. It asks for names only over IPv4. When it has both addresses for a name, it tries IPv6 first; if it cannot open the TCP connection, it tries IPv4.

### What is intended

| From | To | Protocol and port | Over |
| --- | --- | --- | --- |
| `tienda` | `nombres` | UDP 53 and TCP 53 | IPv4 |
| `tienda` | `horno` | TCP 443 | IPv4 **and** IPv6 |

**Nothing else crosses**, in either direction. Replies, and ICMP notices about an allowed connection, have to be able to come back. `viejo` no longer serves anyone and will be switched off next week.

### What was seen

**1. On the `tablet`, 09:40.** The same happens when it asks `10.98.9.53` by hand.

```text
$ curl https://hornadas.arcilla.test/
curl: (6) Could not resolve host: hornadas.arcilla.test
$ ip neigh
10.98.4.254 dev wlan0 FAILED
10.98.4.5 dev wlan0 lladdr 00:00:5e:00:53:c5 REACHABLE
```

**2. The last DHCP ACK the `tablet` received, at 07:40.** It hands over `10.98.4.60`. The options, in hexadecimal, one per line:

```text
35 01 05
36 04 0a 62 04 05
33 04 00 00 a8 c0
01 04 ff ff ff 00
03 04 0a 62 04 fe
06 04 0a 62 09 35
ff
```

**3. The names, from `banco`, 09:50.** The zone was changed at 09:30. The TTL is 7200 seconds, before and after the change. Only the answer lines are shown:

```text
$ dig @10.98.9.53 hornadas.arcilla.test A         asks nombres
hornadas.arcilla.test.   5040   IN   A      10.98.9.40
$ dig @10.98.9.53 hornadas.arcilla.test AAAA
hornadas.arcilla.test.   5040   IN   AAAA   2001:db8:c7:9::40

$ dig @10.98.9.54 hornadas.arcilla.test A         asks zona
hornadas.arcilla.test.   7200   IN   A      10.98.9.44
$ dig @10.98.9.54 hornadas.arcilla.test AAAA
hornadas.arcilla.test.   7200   IN   AAAA   2001:db8:c7:9::44
```

**4. The rules of `r1`.** There is also an `input` chain, which is fine and should not be touched.

```text
table inet filtro {
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related accept
        iifname "tienda" ip daddr 10.98.9.53 udp dport 53 accept
        iifname "tienda" ip daddr 10.98.9.40 tcp dport 443 accept
        iifname "tienda" ip6 daddr 2001:db8:c7:9::/64 accept
    }
}
```

**5. `viejo`, from `banco`, 09:52.** `banco` uses `nombres` as its DNS.

```text
$ curl -i https://hornadas.arcilla.test/
HTTP/1.1 503 Service Unavailable
Server: viejo
Content-Length: 27

Este equipo ya no atiende.
```

The text says “This machine no longer serves requests”. Over IPv6, `viejo` answers the same.

**6. `horno`, from `banco`, 09:55.** `--resolve` tells `curl` which address to use for a name, without asking the DNS.

```text
$ curl --resolve hornadas.arcilla.test:443:10.98.9.44 https://hornadas.arcilla.test/
curl: (60) SSL: no alternative certificate subject name matches target host name 'hornadas.arcilla.test'

$ curl -i --resolve horno.arcilla.test:443:10.98.9.44 https://horno.arcilla.test/
HTTP/1.1 200 OK
Server: horno
Content-Length: 412
(the page follows)
```

Over IPv6, with `2001:db8:c7:9::44`, both give the same. On `horno`, `ss` shows programs listening on TCP ports 443 and 22, over IPv4 and over IPv6.

**7. The certificate `horno` presents.** Today is October 14, 2026. All the workshop's machines trust the “Autoridad del taller” (the workshop's authority) and have the right time.

```text
subject=CN = horno
issuer=CN = Autoridad del taller
notBefore=Oct 12 00:00:00 2026 GMT
notAfter=Jan 10 23:59:59 2027 GMT
    DNS:horno.arcilla.test
```

### What they suggest at the workshop

> - “It's the DNS: the `tablet` says it can't find the name. Restart `nombres` and that's it.”
> - “Have `r1` accept everything that comes from `tienda` until it works.”
> - “Have the `tablet` skip the certificate check. It's our own network anyway.”

## What you have to do

There is **more than one fault**, and some hide others. Also, today's rules **allow something that is not intended**.

1. **The faults.** For each one: which machine it is on, which fact shows it, and how far the `tablet`'s request gets because of it. Say too what the rules allow in excess, with an example of traffic that gets through today and should not.
2. **The rules.** Write the whole `forward` chain as it should end up.
3. **The other fixes.** What changes and on which machine, and what has to be done for the change to reach the `tablet`. Then answer the workshop's three suggestions: what each one achieves and what it does not, or what it leaves wrong.
4. **The predictions and the test.**
   - **a.** They correct only the DHCP at 10:00 and nobody touches the `tablet`. At what time does it get the corrected value?
   - **b.** Nobody touches `nombres`. Until what time can it hand out the old address?
   - **c.** At 10:05 the DHCP has been corrected, the `tablet` already has the new value and nothing else has changed. What does it see when it opens the page, and which machine tells it?
   - **d.** The same at 11:30, still without touching anything else. What does it see, and why?
   - **e.** With everything fixed, write the tests you would do: one for each permission in the table, counting IPv4 and IPv6 separately, and at least one over IPv6 that has to fail. For each one, from which machine and what you expect. For the one that has to fail, which other test shows that it fails because of the filter and not for some other reason.

## What you have to achieve

1. **I find all the faults and the extra permission,** each with its fact and how far the request gets.
2. **My rules let through everything that is intended and nothing else,** over IPv4 and over IPv6.
3. **I fix the other causes where they are,** without turning off any check, and I answer the three suggestions with what they really do.
4. **I predict with the tables and the times,** and my tests show that what is allowed works and the rest does not.

## What you hand in

A single text with the four parts. The rules go in the `nft` syntax from the classes. A typo does not matter if it is clear which packet each rule accepts. For the rest it is enough to say what changes.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. Fill in the line “Version I did” near the top. A free one will do. When it asks for your work, paste yours, without personal data.
3. For each objective it answers **“achieved”** or **“not yet”** (or **“not applicable”**, if you did the essential version), with a specific fact. If something is missing, it gives you a hint and not the solution. Fix it and paste the four parts again.

**The agent can be wrong**, even when it sounds sure: it can misread a hexadecimal number, skip a rule or approve too much. Do not believe it without looking:

- Ask it for a specific packet and which rule decides it. Do that when it says “achieved” too.
- You check **a rule** by reading the chain from top to bottom with that packet. If none matches, the policy decides.
- You check **a time** by adding up the seconds.
- If it does not match what the agent said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the faults, a set of rules that works, sixteen packets to test yours with, and what is seen at each moment. It is enough to complete the challenge. It contains the solution, so open it once your work is finished.

### On your virtual machine, if you like

This is optional. The class 14 lab sets up a network with a router of your own, where you can load a chain like this one and try the packets. You do not need it to complete the challenge.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and you have checked one fact for each. There is no averaging: if one is “not yet”, fix it and validate again. In the essential version, whatever is “not applicable” does not count.

## If you get stuck

- **You do not know how to read the DHCP options.** The first byte is the code and the second one, the length. All three are in hexadecimal: code, length and value. Go back to [reading 2 of class 10](../../clases/10-dhcp/lectura-2.en.md).
- **The DNS gives you two different answers.** One of them comes from a copy. Go back to [reading 2 of class 11](../../clases/11-dns-del-nombre-a-la-direccion/lectura-2.en.md).
- **You do not know what a 503 tells you.** Look at everything that had to work for it to arrive. Go back to [reading 3 of class 12](../../clases/12-http-sobre-una-conexion/lectura-3.en.md).
- **You do not know which certificate check failed.** Do all three, one by one. Go back to [reading 2 of class 13](../../clases/13-tls-aceptar-o-rechazar/lectura-2.en.md).
- **You do not know whether a rule opens too much.** Make up a packet that is not in the table of what is intended and run it through the chain, over IPv4 and over IPv6. Go back to [reading 2](../../clases/14-nat-y-filtrado-con-estado/lectura-2.en.md) and [reading 3 of class 14](../../clases/14-nat-y-filtrado-con-estado/lectura-3.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the part you are on.

> **Source:** the case, the outputs and the rules are our own. The DHCP options, from §§3.3, 3.5, 3.8, 9.2, 9.6 and 9.7 of [RFC 2132](https://www.rfc-editor.org/rfc/rfc2132.html); when it is renewed, from §4.4.5 of [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html). The 503, from §15.6.4 of [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html). `--resolve` and the exit codes, from [curl(1)](https://curl.se/docs/manpage.html). The chains and the families, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2. All of it is linked only.
