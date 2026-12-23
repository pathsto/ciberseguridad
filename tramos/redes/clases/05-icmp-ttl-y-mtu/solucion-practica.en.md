---
original: 5ac7ec697dfd
---
# A reference solution

The `avisos.py` results were run. **The lab in part 4 has not been run on a virtual machine:** what it says about Linux comes from the documentation. If your output says something else, yours counts: write it down and look for the cause.

## 1. The notices in the source

| Type and code | What it says | Who sends it, according to RFC 792 |
| --- | --- | --- |
| 3 and 0 | *net unreachable* | A router |
| 3 and 1 | *host unreachable* | A router |
| 3 and 3 | *port unreachable* | The destination machine |
| 3 and 4 | *fragmentation needed and DF set* | A router |
| 11 and 0 | *time to live exceeded in transit* | A router |

The notice goes to the **source** address of the discarded packet. It copies its IP header and the first 64 bits of its data. With that, the receiver knows which packet and which program it’s about.

RFC 792 says that the router **may** send a notice. RFC 1812, which is later, requires a router to be able to generate the type 3 ones. For an expired TTL it goes further: its §5.3.1 says that the router **must** send the notice, unless the destination is multicast. It can still be missing, because of a filter or because it gets lost. And §4.3.2.7 forbids error notices, among other cases, in answer to an error notice, to a packet addressed to broadcast or multicast, or to a fragment that isn’t the first. It also allows limiting how many are sent. **A silence can be correct:** it doesn’t prove that nothing was discarded.

In `viaje`, the order is route, TTL, size and neighbor. In `avisar`, the creator of the packet doesn’t find out if:

- it was discarded in a way that calls for no notice, for example by a machine that doesn’t forward;
- what was lost was a notice;
- the machine that discards it doesn’t send notices;
- it has no route back;
- the notice goes out and is lost on the way.

## 2. The header sums

| | Length | Does it arrive? | Who notices |
| --- | --- | --- | --- |
| a | 20 + 8 + 1372 = 1400 | Yes, exactly | — |
| b | 20 + 8 + 1380 = 1408 | No | `r1`, type 3 and code 4, MTU 1400 |
| c | 1408 | Yes, in fragments | — |
| d | 20 + 8 + 1472 = 1500 | No | `r1`, MTU 1400 |
| e | 20 + 8 + 1473 = 1501 | No | `recepcion`’s own system, MTU 1500 |
| f | 40 + 8 + 1352 = 1400 | Yes, exactly | — |
| g | 40 + 8 + 1372 = 1420 | No | `r1`, type 2, MTU 1400 |

- **`d` and `e` aren’t the same fault.** The one in `d` leaves `recepcion`, fits exactly in its link and is discarded by `r1`. The one in `e` never goes out: the error is its own and says 1500, not 1400. One byte of difference changes who speaks.
- **`b` and `c` are the same length.** The only thing that changes is DF.
- **`a` and `g` carry the same data.** What changes is the IP header: 40 instead of 20.

In 1400, over IPv4, these fit: UDP, 1400 − 20 − 8 = **1372**; TCP without options, 1400 − 20 − 20 = **1360**; TCP with 12 of options, 1400 − 20 − 32 = **1348**.

The table in reading 2: `ping` over IPv6 in 1400, 1352; UDP over IPv4 in 1460, 20 + 8 and 1432; TCP over IPv6 in 1460, 40 + 20 and 1400. Less fits in the last one because both headers are larger.

## 3. Four faults and a round

| | With `clinica.txt` | With `clinica-muda.txt` |
| --- | --- | --- |
| a | `r1`: there is no route, 3 and 0 | Nothing |
| b | `r2`: the machine is missing, 3 and 1 | Nothing |
| c | Its own system: the machine is missing | The same |
| d | `r1`: TTL ran out, 11 and 0 | Nothing |
| e | `r2`: TTL ran out, 11 and 0 | Nothing |
| f | `r1`: doesn’t fit, 3 and 4, MTU 1400 | Nothing |

In `f`, TTL 3 is enough to arrive, and 1428 bytes don’t fit: the fault is the size, not the TTL.

In the silent network, five of the six look the same. The cause of each is still what it was; what was lost is the information. `c` doesn’t change because it doesn’t go through `r1`: the error comes from its own system.

**The loop.** `r1` hands it to `r2` and `r2` gives it back. It leaves with 64: `r1` always receives an even TTL and `r2`, an odd one, so the one that receives it with 1 is `r2`. `r2` sends the notice, type 11 and code 0. The trace shows it clearly: the two addresses alternate and the destination doesn’t appear.

**The round** is different each time. If `check.sh` says `revisá aviso` (“check the notice”), look at which router says `calla`: it’s the only one whose notices are missing. If it says `revisá si llega` (“check whether it arrives”), redo the sum with the headers and look at DF.

## 4. The clinic at work

**With a virtual machine**, what is expected according to the documentation:

- **Step 3.** Notices from `192.168.50.1` (network), `10.5.0.2` (host), its own `192.168.50.20` (host) and `10.5.0.2` (TTL). The third shouldn’t show up in the capture as an incoming notice: its own system generates it. Without the `icmp` filter, you would see the ARP questions.
- **Step 4.** With 1372 it gets a reply. With 1373, the first time the notice is from `192.168.50.1`, with MTU 1400. After that Linux remembers that MTU and the second attempt gives an error of its own, without going out. `ip route get` should show `mtu 1400`. With 1473, its own error with MTU 1500 or with the one it already remembers. With `-M dont` and 1373 it gets a reply. Since `recepcion` already remembers the MTU of 1400, it should split the packet itself: the capture would show two fragments going out. If you first delete what it remembers with `sudo ip -n rd5-recepcion route flush cache`, it goes out whole and `r1` splits it.
- **Step 5.** The ordinary `ping` gets a reply and the 1373 one stays silent, every time: since the notice doesn’t arrive, there is nothing to remember.
- **Step 6.** The MTU of 1400 appears as `pmtu 1400` when `r1` rejects a large probe.
- **Step 7.** `diff` shouldn’t show anything.

**Without a virtual machine:**

- **Step 2.** With 1400 of data (1428) `r1` sends the notice, MTU 1400. With 1300 (1328) it gets through `r1` and `r2` sends the notice, MTU 1300. If `recepcion` starts at 1500, it needs **two** notices: it goes down to 1400 and then to 1300. The largest `ping` with DF that crosses carries 1272.
- **Step 3.** Nothing in both cases, for different reasons. In the first, `r2` wants to send a notice and has no route to `recepcion`. In the second, `placas` received the request and replied, and `r2` discarded the **reply**: the notice goes to `placas`. On Linux, besides, depending on the `rp_filter` setting, `r2` may discard the request as soon as it comes in, because it has no route to whoever sent it. From `recepcion` it looks the same.
- **Step 4.** With `calla` and `filtra`, 56 gets a reply and 1400 gives nothing. Without `calla`, the large packet **still doesn’t arrive**, and now `r1`’s notice appears with MTU 1400. That is what `recepcion` needed in order to shrink. `filtra` doesn’t get in the way here because the notice is created by `r1`; it would hide the ones from `r2`.
- **Step 5.** In the first, `placas` received a probe and answered. In the second, asterisks from hop 3: all you can say is that no notice came back. `mandar` shows that it replies to `ping`.
- **Step 6.** For example: how long each notice takes, a router that limits how many it sends, and the beginning of the original packet inside the notice.
- **Step 7.** `datos=` is `-s`, `df=si` is `-M do` and `ttl=` is `-t`.

## 5. The observatory’s report

**Point by point.**

1. **Supported, for small packets.** A reply proves both trips between those two addresses, with 84 bytes. It says nothing about large ones.
2. **Doesn’t follow.** Hops 3 and 4 answer, and according to the plan `r2` is the only path: it forwards. What is missing is its notices. It’s a clue for point 4.
3. **Doesn’t follow.** The notice reached the **control room**, and adjusts what the control room sends. The photos are sent by the **dome**, which received nothing.
4. **The other way round.** 1400 + 28 = 1428, and the link between `r2` and `r1` allows 1420. In that direction there is the same limit. What there isn’t is a notice. The silence doesn’t prove that the size is fine, and nothing points to the camera.

**The path of a photo.** The dome sends packets of 1500 with DF. `r3` passes them on: both its links are 1500. `r2` has to send them over the 1420 link and **discards them**. It should send a notice to `172.22.2.40`: type 3, code 4, MTU 1420. That notice doesn’t arrive, and the dome keeps sending the same size.

**The sum.** 1420 − 20 − 8 = **1392** bytes of data.

**A change that fixes it.** Any of these works:

| Change | Test, from `cupula` to `sala` and with DF |
| --- | --- |
| Have `r2` send its size notices | With 1400 a notice from `10.40.0.5` appears, MTU 1420. With 1392, it gets a reply |
| Lower the MTU of `cupula`’s interface to 1420 | With 1393, an error from its own system. With 1392, it gets a reply |
| Raise the MTU of the link between `r1` and `r2` to 1500, at both ends | With 1472, it gets a reply. Only if that link really allows it |

The first attacks the cause and works for any machine. The second fixes only the dome. Sending without DF hides the problem and doesn’t work in IPv6.

**The test that counts** isn’t just seeing the notice: a 1420 packet has to arrive, and then a whole photo.

**In the file**, the first change is deleting the line `calla` from `r2`.

**What would change my mind.** That a `ping` from the dome with 1393 bytes of data and DF got a reply: then the limit isn’t where the plan says. Or that a photo transferred in packets of 1420 also stood still: there would be something else.

**What can’t be known from this data.** Where the notice is lost: that `r2` doesn’t send them also explains the asterisks, and it’s the simplest hypothesis, but a filter on `r3` would also hide the one for the dome. A capture on `r2`, at the interface `10.40.0.5`, tells them apart. Nor do we know why `r2` sends no notice, or whether the camera has another fault as well.

> **Source:** the notices, from [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html) and §§4.3.2.7, 4.3.2.8, 5.2.7.1 and 5.3.1 of [RFC 1812](https://www.rfc-editor.org/rfc/rfc1812.html). The `ping` options, from [ping(8)](https://man7.org/linux/man-pages/man8/ping.8.html), and the output of `tracepath`, from [tracepath(8)](https://man7.org/linux/man-pages/man8/tracepath.8.html). `rp_filter`, from the [Linux kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html). That the source splits by the MTU it remembers, from the [Linux 6.12 code](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/ip_output.c). All of that is only linked. The rest is our own.
