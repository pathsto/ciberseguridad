---
original: fdcbcbc9714f
---
# Solution: the sail loft’s filter

Compare it with yours after writing it. Whatever says “calculated” came from `revisar.py`. The commands in the optional part **were not run**, and no rule was loaded into a machine.

## 1. What the guide says, and what it doesn’t

| Idea | Where | Words that support it |
| --- | --- | --- |
| a | §5.2.2 | *should be as specific as possible* |
| b | **not there** | §5.5 says a review can uncover rules that are no longer needed; it doesn’t say a counter is enough to know |
| c | §5.2.2 | *determine why a rule was made* |
| d | §5.5 | *a log should be kept of all policy decisions* |
| e | **not there** | it asks for reviews from time to time; no rule switches itself off |
| f | §5.5 | *review the firewall policy at regular intervals* |

**Point 2.** Nothing changes if no connection can meet both rules, or if both order the same. It changes if there are connections that meet both and one accepts while the other drops: whichever ends up on top wins. That’s why, before moving one for speed, you look at which ones it overlaps with.

**Point 3.** The changes since the last review: who made them and under what circumstances.

## 2. What each rule does

| Rule | State | Why |
| --- | --- | --- |
| 3 | **too broad** (`amplia`) | it allows everything from `oficina` to `servidores`. It meets P1 and P2, and also opens `copias`, the other ports, and `moldes` to `cuentas` |
| 4 and 5 | useful (`sirve`) | P3, over IPv4 and over IPv6 |
| 6 and 7 | useful (`sirve`) | P4, over IPv4 and over IPv6. They don’t name the interface: that comes up in part 4 |
| 8 | **shadowed** by 3 (`tapada 3`) | it wants to drop SSH from `oficina` to `copias`, and 3 accepts it first |
| 9 | **repeats** 4 (`repetida 4`) | everything that meets 9 meets 4, and both accept |
| 10 | useful (`sirve`) | P5. It’s at zero and nothing shadows it |

**The three zeros,** calculated:

| Connection | Decided by |
| --- | --- |
| from `cuentas` to `copias`, 22 | `forward, regla 3`: gets through |
| from `tableta` to `pedidos`, 8080 | `forward, regla 4`: gets through |
| from `medidor` to `copias`, 9000 | `forward, regla 10`: gets through |

**The one that’s needed** is 10. `tareas.txt` says that `medidor` saves its measurement on the 1st of each month. The counters run from 9 to 18 March: **there was no 1st of the month in that period**. Zero was to be expected. If you removed it, you’d find out in April.

**Between 4 and 9,** the redundant one is 9, because it’s below. But 9 is better written: it names the source network. Removing 4 and keeping 9 is valid too.

**The traffic with no row:**

- `cuentas` to `moldes`, 12 connections. Someone uses it and nobody wrote it down. I’d ask design, who answers for the patterns, and administration, who use `cuentas`. If it’s needed, first comes the row, with its owner, and then the rule. In the meantime it doesn’t get through. It’s best to tell them before cutting it off.
- `cuentas` to `copias` over SSH, 3 connections. It’s exactly what rule 8 wanted to prevent: it shows that the ban **didn’t work**. It doesn’t say who it was or what for. You have to ask, and look at `copias`’s logs.

**Permissions that weren’t seen:** P2 over IPv4. `diseno` always used IPv6 to reach `moldes`. The table asks for both.

**The 02:00 backups** have no row and don’t need one: `pedidos`, `moldes` and `copias` are on the same network, so that traffic doesn’t cross the router.

## 3 and 4. The new filter

One solution. With the program it gives 25 out of 25 and all four `check.sh` answers right; `nft` didn’t load it. The `input` chain stays the same. In the first six, the comment is `"motivo: origen imposible; dueño: sistemas; revisar: 2028-03-01"`; it’s shortened here:

```text
chain forward {
    type filter hook forward priority filter; policy drop;
    iifname "oficina" ip saddr != 10.47.10.0/24 counter drop comment "…"
    iifname "oficina" ip6 saddr != 2001:db8:47:10::/64 counter drop comment "…"
    iifname "taller" ip saddr != 10.47.20.0/24 counter drop comment "…"
    iifname "taller" ip6 saddr != 2001:db8:47:20::/64 counter drop comment "…"
    iifname "servidores" ip saddr != 10.47.30.0/24 counter drop comment "…"
    iifname "servidores" ip6 saddr != 2001:db8:47:30::/64 counter drop comment "…"
    ct state established,related counter accept
    ct state invalid counter drop
    iifname "oficina" ip daddr 10.47.30.30 tcp dport 8080 counter accept comment "motivo: P1 pedidos; dueño: administración; revisar: 2027-09-15"
    iifname "oficina" ip6 daddr 2001:db8:47:30::30 tcp dport 8080 counter accept comment "motivo: P1 pedidos; dueño: administración; revisar: 2027-09-15"
    iifname "oficina" ip saddr 10.47.10.21 ip daddr 10.47.30.20 tcp dport 8443 counter accept comment "motivo: P2 guardar moldes; dueño: diseño; revisar: 2027-09-15"
    iifname "oficina" ip6 saddr 2001:db8:47:10::21 ip6 daddr 2001:db8:47:30::20 tcp dport 8443 counter accept comment "motivo: P2 guardar moldes; dueño: diseño; revisar: 2027-09-15"
    iifname "taller" ip daddr 10.47.30.30 tcp dport 8080 counter accept comment "motivo: P3 ver qué se cose; dueño: taller; revisar: 2027-09-15"
    iifname "taller" ip6 daddr 2001:db8:47:30::30 tcp dport 8080 counter accept comment "motivo: P3 ver qué se cose; dueño: taller; revisar: 2027-09-15"
    iifname "taller" ip saddr 10.47.20.31 ip daddr 10.47.30.20 tcp dport 8443 counter accept comment "motivo: P4 bajar moldes; dueño: taller; revisar: 2027-09-15"
    iifname "taller" ip6 saddr 2001:db8:47:20::31 ip6 daddr 2001:db8:47:30::20 tcp dport 8443 counter accept comment "motivo: P4 bajar moldes; dueño: taller; revisar: 2027-09-15"
    iifname "taller" ip saddr 10.47.20.33 ip daddr 10.47.30.40 tcp dport 9000 counter accept comment "motivo: P5 medición, día 1 de cada mes; dueño: depósito; revisar: 2027-05-03"
}
```

Others are valid too: the source network in each permission instead of the first six; `fib saddr . iif oif missing drop` in a `prerouting` chain, which asks the routing table; policy `accept` with a `drop` at the end; or rule 8 kept **above** the permissions.

- **Rule 8** is no longer needed: with 3 narrowed, the policy drops SSH to `copias`, over IPv6 as well, which 8 didn’t look at.
- **P5’s date,** 3 May, lets two 1sts of the month go by. If the counter is still at zero then, there is something to find out.
- **The test.** Before, 17 out of 25: the 11 necessary ones get through, and so do 8 of the 14 that shouldn’t. The failures are the four from `oficina` to services it has no business with and the four with an impossible source. Afterwards, 25 out of 25.
- **Without one IPv6 rule** that rule’s permission fails, and only over IPv6. Anyone testing over IPv4 doesn’t notice.

**The impossible sources.** With today’s rules, all four connections in point 1 get through. With yours it depends on how you wrote them: `iifname "taller" ip daddr 10.47.30.30 …` accepts the one claiming to come from `diseno`, because it doesn’t look at the source; and if you left 6 as it was, with no interface, it accepts through `oficina` the one claiming to come from `corte`. The source rules go **first** so that no permission decides earlier, not even the `established` one. The checker tests only new connections: if you put them below that one, it won’t tell you.

**A machine in `taller` with `corte`’s address** reaches `moldes`. Both addresses belong to the same network and the router can’t tell them apart. No rule in this filter prevents it: you’d need to control which machine connects to each port of the switch, or have `moldes` ask for a credential.

**The way back.** One version:

```sh
sudo sh -c '(echo flush ruleset; nft -s list ruleset) > /root/antes.nft'   # today’s set, ready to replace
sudo less /root/antes.nft                                                  # my rules are there, not just the first line
sudo nft -c -f /root/antes.nft                                             # the copy can be loaded again
sudo sh -c '(echo flush ruleset; cat trabajo/reglas.nft) > /root/nuevo.nft'
sudo nft -c -f /root/nuevo.nft                                             # checks without changing anything
sudo systemd-run --on-active=5min /usr/sbin/nft -f /root/antes.nft         # goes back on its own in about five minutes
sudo nft -f /root/nuevo.nft                                                # loads the new set
```

First I’d test a **new** SSH connection from `diseno` to the router, because without it I can’t fix anything. Then P1, P2, P3 and P4 over the family that’s used most, and right after over the other. If a necessary one fails, I let it go back. If they work, I cancel the timer. What can’t be seen that day is the task on the 1st: I test a connection from `medidor` to `copias`, 9000, and write down 2 April to look at the counter and at whether the measurement arrived.

**What this doesn’t prove:** that `nft` accepts the file, that the servers answer or that the table is complete.

## 5. The ice factory’s report

**Point by point.**

1. **It was true with the earlier filter and stopped being true.** They were at zero because 3 decided first: 4, shadowed; 5, repeated. Once 3 is narrowed, 4 starts to decide. It drops everything from `planta` to `etiquetas` on 9100, and it’s above 5, which allowed it for `balanza`.
2. **The test is good and the conclusion is bigger than the test.** It shows H1 over IPv4. It doesn’t show H1 over IPv6, which now has no rule at all, or H2.
3. **It doesn’t follow.** The counter says they’re used, not who uses them. Both allow the whole of `despacho`, and H3 asks only for `mostrador`: `reparto` gets in too.
4. **False on two counts.** `ip saddr` doesn’t see IPv6: an IPv6 packet with `camara`’s address comes in through `despacho` and H3’s rule accepts it. And within `despacho`, `reparto` can use `mostrador`’s address: no source rule sees it.
5. **It was saved well and one line is missing.** Without `flush ruleset`, the old rules are added behind the new ones. The one that cuts off `balanza` stays on top and keeps cutting: exactly the failure that would make them go back.

**Tomorrow.** `balanza` prints no labels: what used to be rule 4, now 5 in the new list, drops it. `camara` stops recording over IPv6: the policy drops it. If `camara` tries the other family when one fails, perhaps nobody will notice right away.

**The changes, in order.** First, what stops the work:

| Change | Test | What I expect |
| --- | --- | --- |
| 1. Remove the old 4 | `balanza` to `etiquetas`, 9100, and `camara` to the same place | the first gets through and the second doesn’t: the policy is enough |
| 2. Add H1 over IPv6 | `camara` to `temperaturas`, 8443, over IPv6 | gets through |
| 3. Name `mostrador` in both H3 rules | `mostrador` and `reparto` to `temperaturas`, over both families | the first gets through and the second doesn’t |
| 4. The impossible sources over IPv6, and the other two interfaces | through `despacho`, with `camara`’s address, over IPv6 | doesn’t get through. It already didn’t after change 3: this rule counts it and covers whatever is added |
| 5. `flush ruleset` in `antes.nft` | `nft -c -f antes.nft` | no errors. That it is the earlier set is checked by loading it on a test network |

Moving the old 5 above 4 fixes the first one too.

**I’d change my mind** if the loaded rules were different ones, or if there were another chain looking at the same traffic. **You can’t know** whether `camara` uses IPv6 every day, who made the 283 connections from `despacho` or what rule 4 was written for.

**Calculated:** the earlier filter gives 5 out of 11, and the one in the report, 6 out of 11. The number goes up and the factory is worse off: before, everything necessary got through and now two fail. With changes 1, 2 and 3 it already gives 11 out of 11.
