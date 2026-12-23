---
original: 805853c9f50c
---
# A reference solution

What `dhcp.py` shows was run. **The lab in part 4 was not run on a virtual machine:** what is said about it comes from the documentation. If your output says something else, yours counts: write it down and look for the cause.

## 1. The four messages in the source

| Message | Sent by | Does it say it goes to everyone? |
| --- | --- | --- |
| DHCPDISCOVER | the client | Yes (step 1) |
| DHCPOFFER | each server that answers | No: step 2 says it’s transmitted to the client |
| DHCPREQUEST | the client | Yes (step 3) |
| DHCPACK | the chosen server | No: step 4 says it responds to the client |

The servers that weren’t chosen take it as notice that the client declined their offer. Before using the address, the client should ask about it, for example with ARP. If someone already has it, it sends a DHCPDECLINE and starts over.

In the reply to a DHCPREQUEST, the duration and the server say `MUST`. The message type is always there: its row says which one it is. The mask and the router fall under “All others,” with `MAY`: they may or may not be there. **An ACK with no router is a valid message.** The protocol doesn’t warn that it’s missing, and the client is left with an address and no way out.

## 2. An ACK, byte by byte

| Bytes | Option | Value |
| --- | --- | --- |
| `35 01 05` | 53, type | ACK |
| `36 04 0a 28 00 02` | 54, server | `10.40.0.2` |
| `33 04 00 00 70 80` | 51, duration | 28800 s, 8 hours |
| `3a 04 00 00 38 40` | 58, T1 | 14400 s, 4 hours |
| `3b 04 00 00 62 70` | 59, T2 | 25200 s, 7 hours |
| `01 04 ff ff ff 00` | 1, mask | `255.255.255.0`, `/24` |
| `03 04 0a 28 00 02` | 3, router | `10.40.0.2` |
| `06 04 0a 28 00 02` | 6, DNS | `10.40.0.2` |
| `ff` | end | |

`yiaddr` is `0a 28 00 72`: `10.40.0.114`.

**The setting that doesn’t belong is the router.** It says `10.40.0.2`, the server itself, and the one on this network is `10.40.0.1`. One possible explanation is that no one wrote that option: `dnsmasq` then delivers its own address. The message alone doesn’t prove it, because someone may have written it wrong. You confirm it by looking at the server’s configuration. Nothing in the ACK looks odd: you need the plan to notice it.

The source `0.0.0.0` is in the DISCOVER and in the REQUEST. All four have the same `xid` and the same physical address for the client. The REQUEST adds option 54, which server it chose, and option 50, which address it’s requesting.

The round is different every time. If `check.sh` says “revisala” (check it again), count again from the length of the previous option. If it says “no se entiende” (it can’t be understood), look at how you wrote the setting: it accepts `/24` or `255.255.255.0`, and `8h` or `28800`.

## 3. One setting at a time

| Variant | Printer | Appointments, by number | Site, by number | Appointments, by name |
| --- | --- | --- | --- | --- |
| a, router that doesn’t forward | arrives | no | no | no |
| b, no router | arrives | no | no | no |
| c, mask `/16` | arrives | no | **arrives** | no |
| d, DNS that doesn’t answer | arrives | arrives | arrives | no |
| e, no server | no | no | no | no |

- **a and b** have the same row. In a, the server receives the packets and doesn’t forward them: it usually looks like a wait. In b there is no route and the error shows up right away. Without testing anything, the router shown in the configuration tells them apart: a wrong one or none.
- **In a and in b the name does resolve.** The DNS server is a neighbor and replies `10.40.7.20`. What fails is reaching that address. Anyone who says “it’s DNS” has the wrong setting.
- **In c** the machine believes `10.40.7.20` is on its cable and looks for it with ARP. For `203.0.113.50` it uses the router, which is right.

**A short order:** looking at whether it has an address on this network separates e. Then, the outside site by number: if it doesn’t arrive, it’s a or b, and the router received tells them apart. If it arrives, appointments by number: if that doesn’t arrive, it’s c; if it arrives, it’s d. There are other orders that are just as good. What doesn’t work is starting with the name, because it fails in all five.

## 4. Correct and wait

**The renewal.** T1 is at 12 hours, T2 at 21 and the expiry at 24. At 12 the server is silent. There are 9 hours left until T2, so it tries again four and a half hours later, at 16 h 30 min, and there it gets an answer. The new lease is counted from that request: until 40 h 30 min. It was never without a network.

**With a virtual machine**, this is what to expect:

- **The exchange:** four different messages. The DISCOVER may repeat: before allocating an address, `dnsmasq` checks with a `ping` whether someone is using it. The ACK carries `Default-Gateway` with `10.40.0.2`, and the client’s default route points there.
- **The `ping` tests:** `10.40.0.1` replies, because it’s a neighbor. `10.40.7.20` doesn’t: the packet goes to `10.40.0.2`, which doesn’t forward.
- **After correcting the server:** the route stays wrong until the client renews, about a minute after the last ACK. The capture shows a REQUEST and an ACK, with no DISCOVER or OFFER, and the REQUEST goes from `10.40.0.114` to `10.40.0.2`. That it changes by itself is the point: the new setting travels in the renewal.
- **With the server off:** it keeps the address until it expires, two minutes after the last ACK. Near the end, the REQUEST goes to everyone. Then it goes back to the DISCOVERs.
- **After deleting,** `diff` shouldn’t show anything.

**Without a virtual machine:**

1. The wrong setting travels in the OFFER and in the ACK.
2. With the `tiene` line, `recepcion` still has no way out even though the server is already right. Once you delete it, it reaches everything. The server doesn’t notify anyone: the machine has to ask again.
3. `recepcion` receives `10.40.0.114`, and `consultorio`, nothing. From `consultorio` it looks the same as in variant e: a DISCOVER with no reply. The server tells them apart: whether it’s on, whether the request arrived and whether it has addresses left.
4. It keeps trying from 4 hours on, at 7 it asks everyone and at 8 it stops using the address. The server comes back at 9: there was about an hour without a network.
5. For example: how long each message takes, whether the client repeats a request and which other options a real server sends.

## 5. The senior center report

**Point by point.**

1. **It doesn’t follow.** It’s the same phrase for three different symptoms: `mesa` can’t get out, `aula1` gets out and fails only with names, and `aula2` has no address on the network.
2. **False.** The computer gave itself `169.254.x.x`. The log confirms it: the server received the request and didn’t reply.
3. **It doesn’t follow.** Printing uses the address and the mask, and goes directly. It proves nothing about the router. Its router is `172.22.8.254`, which is no longer there. And `aula1` reaches an outside site, so the provider works.
4. **It doesn’t follow.** `mesa` received its settings at 08:00 and keeps them. The 10:30 change did help `aula1`. Going back would break what works.
5. **Supported.** To reach `198.51.100.20` it used that router.

**Where each setting came from.**

| Machine | What’s wrong | Cause |
| --- | --- | --- |
| `mesa` | old router and DNS | It received them at 08:00, before the changes |
| `aula1` | old DNS | The server still delivers `172.22.8.254` |
| `aula2` | it received nothing | The range has two addresses and both are already on loan |

**The changes, in order.**

| Change | What I look at afterwards | What I expect |
| --- | --- | --- |
| 1. Range `172.22.8.120` to `172.22.8.220` | `aula2`, which keeps asking | It receives an address on the network and reaches `198.51.100.20` |
| 2. DNS `172.22.8.5` | The configuration the server delivers | **On the computers nothing changes yet** |
| 3. Make `mesa` and `aula1` ask again. Also `aula2`, if it had already received the old DNS | The router and the DNS on each one, and then the archive by name | Router `172.22.8.1`, DNS `172.22.8.5`, and the archive opens |

It’s best to make changes 1 and 2 together: that way no one else receives the old DNS. The order between them doesn’t matter. What can’t go first is 3: they would receive the wrong settings again. In `trabajo/centro.txt`, 3 means deleting the two `tiene` lines. If the one for `aula1` stays, the checker rejects it: it still has the old DNS.

Other repairs are valid. The range can be a different one, if it’s big enough and stays between `172.22.8.100` and `172.22.8.240`. Outside that, nobody knows what’s there. Leaving `172.22.8.254` in as well, as a second router or another DNS server, passes the checker with a warning: that device is no longer there, and a machine that uses it will wait for a reply that doesn’t come. Shortening the lease fixes nothing today, and helps the next time a setting changes.

**`mesa` by itself.** It received 24 hours at 08:00: T1 is at 20:00. It would have renewed then and received the new settings.

**What would make me change my mind.** That `mesa`, after asking again, shows the router `172.22.8.1` and still can’t get out. Or that the server’s list has free addresses: then the silence with `aula2` has another cause.

**What can’t be known from this information.** Whether there are other machines with the old router, connected before 10:00. Whether the archive is on: `aula1` never tried it by its number. And whether, besides the range, `aula2` has another problem.

> **Source:** the messages, the mandatory options and the renewal, from §§3.1, 4.3.1, 4.3.2 and 4.4.5 of [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html). The codes, from [RFC 2132](https://www.rfc-editor.org/rfc/rfc2132.html). The router delivered by default and the `ping` beforehand, from `--dhcp-option` and `--no-ping` in [dnsmasq(8)](https://manpages.debian.org/trixie/dnsmasq-base/dnsmasq.8.en.html). That the client applies the new settings when it renews, from [dhcpcd(8)](https://manpages.debian.org/trixie/dhcpcd-base/dhcpcd.8.en.html). `169.254.0.0/16`, from [RFC 3927](https://www.rfc-editor.org/rfc/rfc3927.html). All of that is only linked. The rest is our own.
