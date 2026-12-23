---
original: 0d4686e34a91
---
# A reference solution

What is attributed to `red6.py` was calculated with that program. **The lab in part 4 was not run on a virtual machine:** what it says about Linux comes from the documentation. If your output says something else, yours counts: write it down and look for the cause.

## 1. The steps in the source

1. The link-local address is built. 2. The machine checks that it’s free, with a Neighbor Solicitation. 3. It’s assigned: the machine can now reach its neighbors. 4. It asks for an advertisement with a Router Solicitation, or waits for the next one. 5. With each prefix that can be used, a global address is built, and also checked.

- **If the link-local address is a duplicate**, autoconfiguration stops and someone has to step in. It helps if the system lets you give another final part.
- **There’s no need to wait for the router.** The link-local address can be built and checked while waiting for the advertisement: it takes less time that way.
- **The advertisement isn’t always enough.** It may carry no prefix, or carry it with the *autonomous address-configuration flag* off.
- **RFC 8064** recommends generating stable addresses by default with the method in RFC 7217, and not using by default methods that put a stable MAC in the address. It’s a recommendation for whoever makes systems. It isn’t enough to claim what a computer does: you look at that.

## 2. Writing and reading

| Given | Fixed form | What decided |
| --- | --- | --- |
| `2001:0DB8:0020:0000:0000:0000:0000:0030` | `2001:db8:20::30` | a single run |
| `2001:0db8:0000:0000:0A00:0000:0000:0010` | `2001:db8::a00:0:0:10` | a tie: the first |
| `2001:0db8:0010:0000:9b07:0000:0000:0000` | `2001:db8:10:0:9b07::` | the longest, which is at the end; the lone zero stays |
| `2001:0db8:0000:0042:0420:0011:0abc:0001` | `2001:db8:0:42:420:11:abc:1` | a lone zero: no `::` |
| `2001:db8::a:0:0:b` | `2001:db8::a:0:0:b` | it already was: a tie, and the first was replaced |
| `fe80:0:0:0:0:0:0:1` | `fe80::1` | a single run |

The MAC `00:00:5e:00:53:30` gives `fe80::200:5eff:fe00:5330`.

The round is different each time. If `check.sh` says “es la misma dirección, pero no es la forma fija” (it’s the same address, but not the fixed form), you didn’t write a wrong address: another step of the rule changes it. In the last three, two carry `ff:fe` and only one comes from the MAC given: the other comes from a different MAC. Looking only at the `ff:fe` gives one answer too many.

## 3. Where each address comes from

- **A, the same:** `200:5eff:fe00:5310` in both networks. **B, the same:** same prefix and same key. **C, different:** `9b07:ed38:c357:f48f` and `fb42:c348:a156:6bce`, because the prefix goes into the hash. **D, different:** it’s random.
- **The laptop.** With the MAC, yes: the final part is the same at the café and at the library (pair A). With the stable and opaque one, no: in another network it’s different (pair C). With the temporary one, no either (pair D). This holds only for the final part. The site may recognize it by other data, such as the account it signs in with.

| Interface | IPv6 addresses | Where it comes from |
| --- | --- | --- |
| caja `eth0` | `fe80::` + hash | it builds it by itself |
| | `2001:db8:10::/64` + another hash | prefix advertised by `r1` |
| | `2001:db8:10:0:6c1e:93d7:a5b:e248` | same prefix, temporary final part |
| r1 `eth0` and `eth1` | `fe80::200:5eff:fe00:5301` and `…:5302` | with its MAC |
| | `2001:db8:10::1` and `2001:db8:20::1` | by hand |
| plotter `eth0` | `fe80::200:5eff:fe00:5330` | with its MAC |
| | `2001:db8:20::30` | by hand |
| | `2001:db8:20:0:200:5eff:fe00:5330` | advertised prefix, with its MAC |

- **`r1` doesn’t build a global address from advertisements** because it’s a router: according to §4 of RFC 4862, after the link-local address the remaining steps are only for machines that aren’t routers. On Linux, a machine that forwards IPv6 ignores advertisements, unless it’s told otherwise.
- **On `caja` it’s better to write down `2001:db8:20::30`**, or better still a name that leads there. The other one comes from the MAC: if the network card is changed, it changes, and whoever had it written down can no longer reach it.

## 4. The print shop without IPv4

**First half, the four destinations:**

| Destination | With IPv4 | Without IPv4 | Why |
| --- | --- | --- | --- |
| `r1`’s link-local address, with `%eth0` | yes | yes | same cable, no router |
| the plotter’s link-local address, with `%eth0` | no | no | nobody at the counter has it; a router doesn’t pass it on |
| `192.168.20.30` | yes | no | `caja` is left with no IPv4 route |
| `2001:db8:20::30` | yes | yes | it uses only IPv6, on the way back too |

- **Which one `caja` went out with:** the temporary one, `2001:db8:10:0:6c1e:93d7:a5b:e248`. Tomorrow, when it’s renewed, the plotter’s log will show another one, and it will still be `caja`.
- **Without `%eth0`** the program doesn’t know where to send. On `caja` there’s a single interface with a cable and you could guess it; `r1` has two and both work for an `fe80:`.
- **Without the advertisement at the counter**, `caja` is left with only the link-local address. `2001:db8:20::30` stops working, because the default route went too. `r1`’s link-local address still works.
- **What the program doesn’t show:** the messages between neighbors, how long each step takes and whether an error appears at once or you have to wait. Nor what your system does with the final part.

**With a virtual machine**, what you should see according to the documentation:

- When you set it up without `opaca`, `caja` shows `fe80::200:5eff:fe00:5310` and `2001:db8:10:0:200:5eff:fe00:5310`: both final parts the same, made with the MAC. A new namespace starts with the kernel’s factory IPv6 settings, and there `addr_gen_mode` is 0. That’s why it may not match what the machine shows outside the lab.
- The default route points to `fe80::200:5eff:fe00:5301`, `r1`’s link-local address.
- No temporary address appears: on its own, the kernel doesn’t build them (`use_tempaddr` is 0). In `redes/imprenta.txt`, `caja` does have one.
- With the neighbor table empty, before the first `ping` a `neighbor solicitation` goes out to `ff02::1:ff00:5301`, the group derived from the last 24 bits, and a `neighbor advertisement` comes back. If the question is missing, `caja` already knew the physical address because some message from `r1` brought it: it isn’t a mistake, and it shows that it can be learned without asking. This lab’s advertisements don’t carry it, to make that less likely; on a real network they usually do. In both cases, the table ends up showing `r1` with its MAC.
- Without IPv4, `ping` to `192.168.20.30` should fail at once, because there’s no route. Nobody answers for the plotter’s link-local address, with or without IPv4.
- With `opaca`, `caja`’s two final parts no longer come from the MAC and are different from each other.
- After deleting, `diff` may show different expiry times, but no extra interface or route.

**Second half, the requests:**

| Request | With IPv4 | Without IPv4 | First reason without IPv4 |
| --- | --- | --- | --- |
| `192.168.20.30`, 8080 | works | no | the address is an IPv4 one: there’s no route |
| `2001:db8:20::30`, 9100 | **no** | no | it arrives and is rejected: the program listens only on `0.0.0.0` |
| `plotter.imprenta.test`, 8080 | works | no | `caja` asks for names at an IPv4 address |
| `trabajos.imprenta.test`, 9100 | works | no | the same: the name never gets looked up |

The second row already failed before: removing IPv4 didn’t break it. That’s why it’s worth testing **before** the change.

**The repair for `plotter.imprenta.test`** is for `caja` to know the name server over IPv6. Either `dns 2001:db8:10::53` on `caja` works, or `anuncia-dns 2001:db8:10::53` on `r1`’s `eth0` interface, which reaches every machine at the counter.

**With `trabajos.imprenta.test`** three are needed in total, counting that one:

| Change | Symptom without IPv4 |
| --- | --- |
| None | the name server doesn’t answer |
| 1. The name server over IPv6 | it answers, but gives only `192.168.20.30`: there’s no route |
| 2. `nombre trabajos.imprenta.test 2001:db8:20::30` | the request arrives and port 9100 rejects it |
| 3. `escucha :: 9100` on the plotter | it works |

## 5. The letting agency

**Point by point.**

1. **It doesn’t follow.** `contratos` builds the link-local address by itself, with no advertisement. In the file you can see that `r1` advertises at the front and **not** at the back.
2. **The first part is a fact; the second doesn’t follow.** The `ping` proves that `contratos` replies over IPv6 to a neighbor on its cable. It says nothing about port 8080, nor about whether `contratos` can reply to another network. The program listens only on `0.0.0.0`.
3. **The fact is true and the conclusion isn’t.** `r1` advertises another name server at the front, `2001:db8:90::53`. The first one doesn’t answer and the second does. On a real system you may notice a delay, while it waits for the first one.
4. **It mixes two questions.** With a global address, `contratos` can be named from outside. Whether anyone gets in depends on a filter, and the file doesn’t say whether there is one. Going back to IPv4 doesn’t answer that question. The worry is a good one, because they’re leases with people’s data: what needs doing is asking for the rule and testing it.

**The request, without IPv4.** The name is found through `2001:db8:90::53` and brings `2001:db8:100::30`. The way there arrives: `recepcion` uses the default route it learned from the advertisement and `r1` has the back network connected. The program doesn’t accept that request, and the way back doesn’t leave either: `contratos` has an address set by hand and no route towards the front. **There are two faults.** Since the rejection doesn’t come back either, at `recepcion` you see a wait.

**The changes, in order:**

| Change | At `recepcion` | At `contratos` |
| --- | --- | --- |
| None | It waits, no reply | The request comes in |
| 1. On `r1`, `anuncia 2001:db8:100::/64` on `eth1` | **Rejected at once** | The request comes in and the rejection goes out |
| 2. On `contratos`, `escucha :: 8080`, without removing the `0.0.0.0` one | It opens | The request comes in and the reply goes out |

Step 1 looks like a failure, because it still doesn’t open. It’s progress: going from waiting to being rejected shows that the way back now works. The order can be the reverse, and then after the first change **the wait goes on**: that the program is listening is checked on `contratos`.

**These work too:** instead of the advertisement, a route set by hand on `contratos`, `ruta ::/0 via fe80::200:5eff:fe00:53a2%eth0` or one only towards the front, `ruta 2001:db8:90::/64 via 2001:db8:100::1`. The advertisement serves every machine at the back; the route by hand, only that one. And `escucha 2001:db8:100::30 8080` instead of `::`. **Changing** `0.0.0.0` to `::` **doesn’t work**: in this program, `::` accepts only IPv6, and it would leave out the computers that use IPv4.

**The rule in point 4.** One for the back network, over IPv6: let in to port 8080 on `contratos` only what comes from the front prefix, `2001:db8:90::/64`; let through the replies to what started at the back; stop everything else that comes from other networks, without cutting the ICMPv6 messages IPv6 needs. You check it on your own network with two attempts: one from the front, which has to open, and another from a network that isn’t the front, which mustn’t. For the second you have to make sure that the test machine has working IPv6: if not, it fails for another reason. And both have to be repeated over IPv4, which has its own rules.

**What would change my mind.** That `contratos` showed an IPv6 default route: then it receives someone’s advertisements, and the file isn’t what is in use. Or that no request was seen coming in at `contratos`.

**What can’t be known from the file.** Whether there are filters, what internet connection the office has and whether someone outside can already get in, whether `contratos` asks for a username and password, and how long each computer really waits.

> **Source:** the steps and the autonomous flag, from §4 of [RFC 4862](https://www.rfc-editor.org/rfc/rfc4862.html). The recommendation, from §3 of [RFC 8064](https://www.rfc-editor.org/rfc/rfc8064.html). That a machine that forwards ignores advertisements, `addr_gen_mode` and `use_tempaddr`, from the [Linux kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html); which settings a namespace starts with, from `devconf_inherit_init_net` in [/proc/sys/net](https://docs.kernel.org/admin-guide/sysctl/net.html). That an advertisement can carry name servers, from [RFC 8106](https://www.rfc-editor.org/rfc/rfc8106.html). All of that is only linked. The rest is our own.
