---
original: d6b98f1f3969
---
# Solution: one capture, one broken network and six cases

Compare after writing your own. All the output is from `diagnostico.py`, which calculates and doesn’t observe. Next to each answer is the class to go back to if you didn’t get it.

## 1. Four attempts in one capture

**1 and 2.** §3.5.2 says that, if the connection doesn’t exist, a RST is sent in response to any segment, unless it’s another RST: “any incoming segment except another reset”. Without that exception, two machines could answer each other with RSTs forever. If the segment carried an ACK, the RST gets its sequence number from there: “takes its sequence number from the ACK field”. If it didn’t, it goes with sequence zero and an ACK equal to the number received plus what the segment occupied. The SYN occupies one. *(Class 8)*

**3 and 4.**

| Attempt | What the program saw | The numbers |
| --- | --- | --- |
| 43110 → 6100 | connection refused | no ACK: `seq 0`, `ack` 1804220117 + 1 |
| 43112 → 6200 | connection refused | no ACK: `seq 0`, `ack` 2290417733 + 1 |
| 43096 → 6100 | connection **reset** (`Connection reset by peer`) | it carried `ack 2718840021`: the RST goes out with that `seq` and no ACK |
| 43114 → 6300 | silence | nothing came back; the SYN was repeated after one second and after three |

The third doesn’t ask to open anything: it carries 48 bytes and an ACK, so for `pizarra` that connection was open. The other side doesn’t know it. It may have restarted, for example. Calling it “connection refused” hides what matters: before, there was one that did open. *(Class 8)*

**5.** The TTL. The first RST arrives with 63: it crossed a router, so it suggests `grua`. The second arrives with 64, without anyone having subtracted. The router could have sent it, answering **with `grua`’s address**. That’s what a filter with `reject with tcp reset` does. It builds the same numbers the RFC asks for, which is why the numbers don’t tell them apart. The delay tells them apart too: the first comes back after 600 microseconds and the second after 200. It points the same way, that someone closer answered. It’s a weaker clue: on a real network the delay changes from one attempt to the next. *(Classes 5 and 15)*

**6.** It isn’t enough. The TTL is a strong clue because we were told that everyone starts at 64 and that there’s a single router. A machine may use another initial value. The test is to capture on `grua`:

```text
09:14:02.100400 IP (ttl 63) 172.27.6.14.43110 > 172.27.19.8.6100: Flags [S], seq 1804220117, length 0
09:14:02.100600 IP (ttl 64) 172.27.19.8.6100 > 172.27.6.14.43110: Flags [R.], seq 0, ack 1804220118, length 0
09:14:21.400400 IP (ttl 63) 172.27.6.14.43096 > 172.27.19.8.6100: Flags [P.], seq 990314555:990314603, ack 2718840021, length 48
09:14:21.400600 IP (ttl 64) 172.27.19.8.6100 > 172.27.6.14.43096: Flags [R], seq 2718840021, length 0
```

The first and the third arrived, and `grua` answered. The second and the fourth don’t appear. Capturing on the router, on `grua`’s side, is also valid. *(Class 15)*

**7.** A version that holds up: “On 6100, `grua` answered with a RST. Most likely nobody is listening there, although a filter on `grua` itself would give the same capture. The requests to 6200 and 6300 don’t reach `grua`, so nothing is known about those.” To find out, on `grua`, `ss -ltn` and its rules. *(Classes 7 and 8)*

## 2. The flying club, from the outside

**1.** The first two give the same, and the third opens:

```text
planes.aero.test, puerto 9443: conexión rechazada
planes.aero.test, puerto 9443: conexión rechazada
200 OK. Contestó 2001:db8:a1:40::20
```

The name was resolved, there was a route and **something** answered. That `archivo` works shows that `despacho` has a network, that DNS answers it and that `r1` lets something through between those two networks over IPv6. It says nothing about the record or the rule for `planes`, nor about IPv4: the request went over IPv6 and there was no need to try anything else. *(Classes 6 and 15)*

**2.** Two that work: **(a)** `planes` received the request and nobody there is listening on 9443; **(b)** another machine answered, because the name leads to another address. **(c)** a filter that refuses is also valid.

**3 and 4.**

| Test | With (a) | With (b) | Does it separate them? | What it gives |
| --- | --- | --- | --- | --- |
| repeating | refused | refused | no | the same |
| `ping` to `.40.26` | no reply | no reply | no | `sin respuesta`: no row allows it |
| DNS | `.40.26` | another address | **yes** | `A 10.112.40.20` and `AAAA 2001:db8:a1:40::26` |
| capturing on `planes` | the SYN comes in and a RST goes out | nothing to see | **yes** | `(no pasó nada por ahí)` |

If you expected `ping` to answer, your reasoning was sound too. What you couldn’t do is conclude anything from its silence: the table doesn’t allow it. *(Class 5)*

That leaves (b). The A record gives `10.112.40.20`, which in the plan is `archivo`. If you capture on `archivo`, you see the SYN come in and the RST go out. That rules out `r1` as the one that refused. Most likely nobody on `archivo` is listening on 9443, and `mostrar $R archivo` confirms it: it has only 8200, and no rules. *(Classes 8 and 11)*

## 3. Repairing one at a time

Read only the round you’re in.

### Round 1: the name

- **I see** “connection refused” from both. **Cause:** the A record points to the old machine’s address.
- **Change:** on `nombres`, `registro planes.aero.test A 10.112.40.26`.
- **It gives** `planes.aero.test, puerto 9443: sin respuesta`, from both.

Did it get worse? Before, a machine that wasn’t the right one answered. Now the request goes to the right one and gets lost. The plan says `.26`, so the change stays. Change the record, don’t add another: with both, some requests will go to the old address. *(Class 11)*

### Round 2: the rule

- **Two causes:** `r1` drops it, or `planes` receives it and doesn’t answer. **Test:** capture on both interfaces of `r1`.

```text
r1:oficina    IP (ttl 64) 10.112.4.30.41000 > 10.112.40.26.9443: Flags [S], seq 1000, length 0
r1:equipos    (no pasó nada por ahí)
```

- It goes in and doesn’t come out. `mostrar $R r1` shows an IPv4 rule for 9443 with destination `10.112.40.20`, the old address.
- **Change:** that destination becomes `10.112.40.26`. Don’t add a rule and leave the other: the old one lets requests reach 9443 on `archivo`, and no row asks for that.
- **It gives:** `tablero` sees `certificado rechazado: no conozco la autoridad que lo firmó` (I don’t know the authority that signed it). `despacho` still has `sin respuesta`.

The message on `despacho` didn’t change, and the rule was needed. If you had removed it because of that, you’d be back to having two faults. *(Classes 14 and 15)*

### Round 3: the prefix

- **I see** that `hangar` gets there and `oficina` doesn’t. So `planes` is on and the rule works, because it’s the same one for both.
- **Test:** capture `despacho`’s request on `r1:equipos`.

```text
IP (ttl 63) 10.112.4.30.41000 > 10.112.40.26.9443: Flags [S], seq 1000, length 0
ARP, Request who-has 10.112.4.30 tell 10.112.40.26
```

- The request arrives. `planes` asks on its own cable for `10.112.4.30`, as if it were its neighbor, and nobody answers. Its prefix is `/18`, which goes from `10.112.0.0` to `10.112.63.255`: `oficina` falls inside it. `hangar`, at `.72`, is outside, and that’s why it answers that one through the router.
- **Change:** `/24` on `planes`. **It gives:** `despacho` sees the certificate error too.

Adding on `planes` a route for `10.112.4.0/23` via `10.112.40.1` also works: it’s more specific than the `/18` and wins. It leaves the prefix wrong, so the next network in that range will have the same problem. Other prefixes, such as `/19` or `/25`, pass the checker because today’s machines happen to fall on the convenient side. They aren’t the network’s own: the plan says `/24`. *(Classes 2, 3 and 4)*

### Round 4: who signed it

- **I see** `no conozco la autoridad que lo firmó`. The connection opens now: there’s no need to look at routes or IPv4 rules again.
- The certificate is from the `Instalador` (installer), the test one the machine came with.
- **Change:** one issued by the `Autoridad del aeroclub`. **Don’t** add the installer to the clients: each of them would then accept any certificate that installer signs.
- **It gives** `200 OK. Contestó 10.112.40.26`, from both. *(Class 13)*

### Round 5: what nobody was reporting

With the page open, `check.sh` says row 1 isn’t met, from either network:

```text
No se cumple la fila 1, desde oficina.
No se cumple la fila 1, desde hangar.
```

- **Test:** the same request with `-6`. It gives `sin respuesta`. The ordinary request tries IPv6, it doesn’t open, moves on to IPv4 and says nothing about it.
- With `capturar` towards `2001:db8:a1:40::26` you see it come in on `r1:oficina` and not go out on `r1:equipos`. The rule is missing.
- **Change:**

```text
regla iifname { "oficina", "hangar" } ip6 daddr 2001:db8:a1:40::26 tcp dport 9443 accept
```

- **It gives** `200 OK. Contestó 2001:db8:a1:40::26`, and the checker says every row is met and nothing extra gets through:

```text
aeroclub: se cumplen todas las filas y no pasa nada de más.
```

This fault was there from the start, and no message named it. You only find it if you test each IP version separately. If you had found it earlier, all the better: the order of the rounds isn’t the only possible one. *(Classes 6 and 14)*

**If the checker says something extra gets through,** read your rules and ask of each one what other request matches. The most common cases: `iifname` is missing, the destination is missing, the port is missing, the old rule is still there, or `ip saddr` is used instead of the interface.

### The closing prediction

With the A record back at `10.112.40.20`:

```text
200 OK. Contestó 2001:db8:a1:40::26
planes.aero.test, puerto 9443: sin respuesta
200 OK. Contestó 2001:db8:a1:40::26
```

They are the ordinary request, `-4` and `-6`. Nobody who uses the page notices, because IPv6 works. And with `-4` it no longer says “refused,” as it did at the start: the rule that let requests reach 9443 on `archivo` is gone. **The same fault gives another message if what surrounds it has changed.**

### The extra: two faults in one certificate

With `-4`, first with both faults and then with the authority corrected: “I don’t know the authority that signed it” and “it isn’t valid for the name I asked for.”

```text
certificado rechazado: no conozco la autoridad que lo firmó
certificado rechazado: no vale para el nombre que pedí
```

The program stops at the first fault it finds, and that one hides the other. This one looks at the authority first; another client may check them in a different order. That’s why it’s worth reading the whole certificate before asking for a new one. *(Class 13)*

## 4. Six separate cases

**A.** IPv4: 1340 − 20 − 32 = **1288** bytes. IPv6: 1340 − 40 − 32 = **1268**. 50,000 / 1288 = 38.8: **39** segments. 50,000 / 1268 = 39.4: **40**. The most common mistake is to use the 20-byte TCP header. *(Classes 1 and 5; IPv6, class 6)*

**B.** Two machines have the same IP address. Each of the two computers stored the physical address of a different one. Either of them answers `ping`, because it asks for the IP. Look on the switch for the port each physical address is on, to know which machine is the intruder, and see how it got its address: it may have been set by hand inside the range DHCP hands out. Deleting the entry on `mesa-2` may make it work for a while, and the problem remains. *(Classes 3 and 10)*

**C.** 64 × 1460 = 93,440 bytes per round trip. Over 0.070 seconds that’s 1,334,857 bytes per second, about **10.7 Mbit/s**. The 20 one was already more than enough. Filling 100 Mbit/s takes 12,500,000 × 0.070 = 875,000 bytes in flight: **600** segments, rounding up. What helps is a larger window or a shorter round trip. *(Class 9)*

**D.** `pc-a` renewed at 13:00, with the old data, and renews again at 17:00: without names from **15:00 to 17:00**. `pc-b` renews at 17:30: from **15:00 to 17:30**. `pc-c` gets the new data when it’s switched on: never. The worst case is a machine that got its lease or renewed just before 15:00, and renews just before 19:00. The old one had to be left on until **19:00**. The most common mistake is to count `pc-a`’s 4 hours from 09:00 only once. *(Classes 10 and 11)*

**E.** What’s missing is the fixed NAT rule that takes `203.0.113.30`, port 8443, to `10.150.9.20`. Without it, that address belongs to the router: the SYN is for the router, nobody listens on that port and it answers with a RST. The server’s IPv6 address is already its own, so there’s nothing to translate. Widening `forward` doesn’t help: the packet never gets to cross. *(Class 14)*

**F.** **1** and **4** hold up, with “around”: encryption adds some size. **2** doesn’t: you see how much, not what. **3** doesn’t: the code travels encrypted; look in the server’s log or on the client. **5** doesn’t: in TLS 1.3 the certificate travels encrypted too; test it with a client that checks it. *(Class 13)*

## 5. What you still need to review

There’s no correct list. Make sure the last cell can be checked: “I understand TCP” can’t; “I write the numbers of a RST for a SYN and for a segment with data, without looking” can.

**Sources:** §3.5.2 of [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html), which is only linked. That the Linux filter builds the RST with the same numbers and a fresh TTL can be read in [`nf_reject_ipv4.c`](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/netfilter/nf_reject_ipv4.c), from Linux 6.12, under GPL-2.0, also only linked. `reject with tcp reset`, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). The cases and the calculations are our own.
