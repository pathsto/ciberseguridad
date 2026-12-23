---
original: 5e8a19bb98d6
---
# Narrowing without cutting

## Where you learn what is needed

To narrow rule 2 at the trout farm, you need to know what has to keep getting through. There are two lists, and they say different things:

- **The permission table:** what each task needs. You build it by asking.
- **The observed traffic:** what happened over a period. You build it by watching.

Crossing them gives four cases:

| | Seen getting through | Not seen |
| --- | --- | --- |
| **In the table** | allow it | **allow it anyway**: it may be monthly, or for an emergency |
| **Not in the table** | **ask**: a row may be missing, or the connection may not belong | don’t allow it |

The two in bold are the misleading ones. If you copy the traffic into the rules, you cut off the task that didn’t run that day and leave allowed something nobody authorized.

## A rule that explains itself

In the farm’s table, a single row uses rule 2: `sonda` to `registro`, TCP 8080, over IPv4 and over IPv6. Rule 2 doesn’t name addresses, so it works for both families. Once you name them, you need **two rules**: `ip` sees only IPv4, and `ip6`, only IPv6.

```text
iifname "estanques" ip saddr 10.58.20.11 ip daddr 10.58.30.20 tcp dport 8080 counter accept comment "motivo: C1 medir oxígeno; dueño: producción; revisar: 2027-09-15"
iifname "estanques" ip6 saddr 2001:db8:58:20::11 ip6 daddr 2001:db8:58:30::20 tcp dport 8080 counter accept comment "motivo: C1 medir oxígeno; dueño: producción; revisar: 2027-09-15"
```

`iifname` is the interface it comes in through, `saddr` the source, `daddr` the destination and `dport` the destination port. What’s new is the `comment`:

- **motivo** (reason): what it’s for and which row of the table it meets. Without that, whoever comes next won’t dare to remove it.
- **dueño** (owner): who you ask whether it’s still needed. Not the person who wrote the rule, but whoever answers for the task. It’s better to name an area than a person, who may leave.
- **revisar** (review): when to ask again.

**The date doesn’t switch anything off.** To `nft` it’s just text. If nobody looks at the list that day, the rule stays as it was. A rule that expires is a rule someone committed to looking at.

In an `nft` file, what follows `#` is also a comment, but it’s lost on loading: the router doesn’t keep it. The quoted `comment` is kept, and `nft list ruleset` shows it. It holds 128 bytes. Long reasons go in a separate log, with what was changed, when and who decided it.

## The whole list is examined again

Narrowing rule 2 changes what is below it. Rule 3, which was shadowed, **starts to decide**: now it does drop traffic from `comedero` to `registro`. Here that matches what someone wanted, and the policy already drops it anyway.

It doesn’t always turn out so well. A rule that went years without deciding can cut off something necessary the very day another one is fixed. That’s why, after each change, you look again at all the ones below.

## Before and after

The test is a list of connections written **before** touching anything, with the ones that have to get through and the ones that don’t, over IPv4 and over IPv6. It’s run twice:

| | With the earlier filter | With the new one |
| --- | --- | --- |
| what’s necessary | gets through | **gets through**: I cut nothing off |
| the rest | some gets through: that’s why I’m changing it | **doesn’t get through**: I narrowed it |

If you only test the first row, a filter that accepts everything comes out perfect. If you only test the second, one that lets nothing through comes out perfect.

## To complete: the office’s rule

In the table, row C2 says: the whole of `oficina` (`10.58.10.0/24` and `2001:db8:58:10::/64`) uses `registro`, TCP 8080, every day, and administration answers for it. Today rules 6 and 7 meet it. Complete the IPv6 one and the reason:

```text
iifname "oficina" … saddr 2001:db8:58:10::/64 … daddr 2001:db8:58:30::20 tcp dport … counter accept comment "motivo: …; dueño: …; revisar: …"
```

Removing the IPv6 one because it has fewer packets than the IPv4 one would be a mistake, because…

> **Source:** that rules should be as specific as possible, that you start from what approved applications need and what each rule’s comment is for, from §5.2.2 of [SP 800-41 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-41r1.pdf), by NIST, public domain; that a log of changes is kept, from §5.5. That `#` is ignored and `comment` is part of the rule, from [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html); the maximum length, from [`udata.h`](https://sources.debian.org/src/libnftnl/1.2.9-1/include/libnftnl/udata.h/), in the library `nft` uses on Debian 13. These last two are only linked. The owner and the date in the comment are a convention of this class: the guide asks for comments and reviews, and doesn’t say with which fields.
