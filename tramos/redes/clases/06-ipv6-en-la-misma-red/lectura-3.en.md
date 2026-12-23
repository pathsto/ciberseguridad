---
original: 9cb0d89d9ba6
---
# Where each address comes from

## What a machine does when it connects

Nobody configured `caja` by hand, and yet it has a global address. It built it itself, in this order:

1. **It builds its link-local address:** `fe80::/64` plus a final part.
2. **It checks that it’s free.** It asks for its own address, with the same message used to look for a neighbor. If someone answers, it’s a duplicate and the machine doesn’t use it.
3. **It asks for an advertisement.** It sends a *Router Solicitation* to the routers on the cable. It doesn’t have to wait: routers also advertise on their own every so often.
4. **It receives the advertisement** (*Router Advertisement*, RA). It carries one or more prefixes, for example `2001:db8:10::/64`, and says whether they can be used to build addresses.
5. **It builds its global address:** that prefix plus a final part. It also checks that it’s free.

Something else comes out of the advertisement: the **default route**. The router sends it from its link-local address, so the row reads `default via fe80::… dev eth0`. Seeing an `fe80:` there is correct: the next hop is always a neighbor.

This mechanism is called SLAAC. The router doesn’t hand out addresses or keep a list of who has which: it advertises a prefix, and each machine does the rest.

## The final part: three ways

| Way | How it’s done | What you notice |
| --- | --- | --- |
| With the MAC (*EUI-64*) | the MAC is split in half, `ff:fe` is inserted and one bit is flipped | the same final part in every network: it lets others follow the machine |
| Stable and opaque | a hash of the prefix, the interface and a secret key of the machine | in the same network, always the same; in another network, a different one |
| Temporary | at random, and renewed every so often | it changes even if the machine doesn’t move |

Many texts teach only the first. Since 2017, the current recommendation asks for the opposite: **don’t** put the MAC in the address, and use the stable and opaque one by default. The temporary one is added to it: it’s used for going out, and the stable one stays so that others can find the machine.

A recommendation doesn’t mean everyone follows it. The Linux kernel, if nobody changes the `addr_gen_mode` setting, still uses the MAC. NetworkManager, a program that configures the network on many desktop computers, uses the stable one if nobody chooses otherwise. If NetworkManager manages the interface, its setting counts, not the kernel’s. The temporary one isn’t always there either: on its own, the kernel doesn’t build it. On your machine, don’t assume: compare what `ip -6 addr` shows with the MAC.

## Recognizing the MAC: a worked case

The MAC is `00:00:5e:00:53:10`. With the first way:

1. In half: `00:00:5e` and `00:53:10`. Insert `ff:fe`: `00:00:5e:ff:fe:00:53:10`.
2. Flip one bit of the first byte, the one worth 2: `00` becomes `02`.
3. Two bytes at a time: `0200:5eff:fe00:5310`. The link-local address is `fe80::200:5eff:fe00:5310`.

The other way round: seeing `ff:fe` in the middle is a **hint**. To claim that it comes from a machine’s MAC you have to compare the other six bytes.

## What changes for whoever reads a log

The same computer can appear with two addresses today and another one tomorrow. Counting addresses isn’t counting machines. And if a server has to be always in the same place, it’s given an address by hand, like the plotter’s `2001:db8:20::30`.

## An advertisement isn’t signed

Any machine on the cable can send an advertisement, and the others have no way of knowing whether it was entitled to. Sometimes it’s a home router plugged in wrongly; sometimes, someone with bad intentions. You can notice it from a machine: a prefix appears that isn’t your network’s, or a default route towards an `fe80:` that isn’t your router’s. That’s why it helps to have both written down.

## Your turn

`caja` shows these three. Its MAC is `00:00:5e:00:53:10`. Decide where each one comes from and what you’d need to know to be sure:

- `fe80::53d9:1518:987:32cc`
- `2001:db8:10:0:9b07:ed38:c357:f48f`
- `2001:db8:10:0:6c1e:93d7:a5b:e248`

> **Source:** the steps, from §4 of [RFC 4862](https://www.rfc-editor.org/rfc/rfc4862.html). That the advertisement comes from the router’s link-local address, and that nothing checks who sends it, from §§4.2 and 11.1 of [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861.html). The calculation with the MAC, from appendix A of [RFC 4291](https://www.rfc-editor.org/rfc/rfc4291.html). The current recommendation, from §3 of [RFC 8064](https://www.rfc-editor.org/rfc/rfc8064.html); the hash, from §5 of [RFC 7217](https://www.rfc-editor.org/rfc/rfc7217.html); the temporary ones, from [RFC 8981](https://www.rfc-editor.org/rfc/rfc8981.html). `addr_gen_mode` and `use_tempaddr`, from the [Linux kernel documentation](https://docs.kernel.org/networking/ip-sysctl.html). NetworkManager, from [nm-settings-nmcli(5)](https://manpages.debian.org/trixie/network-manager/nm-settings-nmcli.5.en.html). All of that is only linked. The case and the three addresses, calculated with the practice program, are our own.
