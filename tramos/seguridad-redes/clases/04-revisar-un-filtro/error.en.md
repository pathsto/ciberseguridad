---
original: bf6d77579216
---
# The review notes

Fictional case. Whoever reviewed the trout farm’s filter loaded a new one and left these notes. The network is the one in the readings: `gerencia` (management, `10.58.10.10`) is in `oficina`; `sonda` (`10.58.20.11`) and `comedero` (`10.58.20.12`), in `estanques`; `registro` (`10.58.30.20`) and `alarmas` (`10.58.30.25`), in `servicios`. All of them also have IPv6, except `comedero`. The new filter is `criadero/nuevo.nft`, in the lab. Here it is without `counter` or `comment`:

```text
table inet filtro {
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related accept                                                                # 1
        iifname "estanques" ip saddr != 10.58.20.0/24 drop                                                 # 2
        iifname "oficina" ip saddr != 10.58.10.0/24 drop                                                   # 3
        iifname "estanques" ip saddr 10.58.20.11 ip daddr 10.58.30.20 tcp dport 8080 accept                # 4
        iifname "estanques" ip6 saddr 2001:db8:58:20::11 ip6 daddr 2001:db8:58:30::20 tcp dport 8080 accept   # 5
        iifname "estanques" ip saddr 10.58.20.12 ip daddr 10.58.30.25 tcp dport 9000 accept                # 6
        iifname "oficina" ip daddr 10.58.30.20 tcp dport 8080 accept                                       # 7
        iifname "oficina" ip6 daddr 2001:db8:58:30::20 tcp dport 8080 accept                               # 8
    }
}
```

The earlier one is `criadero/actual.nft`. It’s the output of `nft list ruleset`, just as it came, plus a few comments with `#`.

**Three of the nine notes are wrong.**

For each one, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a connection, what you expect the filter to decide and, if you ran it, what it gave. For the correct ones, write what supports them.

The test is run like this, from the lab’s folder. The last four values are the interface it comes in through, the source, the destination and the port:

```sh
python3 revisar.py decide criadero criadero/nuevo.nft estanques 10.58.20.11 10.58.30.20 8080
```

> **Review notes**
>
> 1. I removed the old rule that dropped traffic from `comedero` to `registro`. With the broad permission already narrowed, the policy stops that connection.
> 2. Rule 6 is badly written. From `gerencia` I tried a connection to `alarmas`, port 9000, and it didn’t get through.
> 3. If `comedero` used `sonda`’s address, it could send false measurements to `registro`. This filter doesn’t prevent it.
> 4. With rule 3, nobody who comes in through `oficina` reaches `registro` with an address from another network.
> 5. If rule 2 is removed, nothing new gets through today: rules 4 and 6 already name the source. Rule 2 is still useful, because it counts those attempts and covers whatever is added.
> 6. If rule 3 is removed, on the other hand, something new does get through: rule 7 doesn’t name the source.
> 7. After loading the filter, I tested each row with a new connection. One that was already open could keep working because of rule 1.
> 8. To go back, `nft -f criadero/actual.nft` is enough: what `nft list ruleset` shows can be loaded again, and you’re left with the earlier filter.
> 9. I put the reason, owner and date in `comment` and not after `#`, because what follows `#` isn’t kept in the router.

The next person will work with these notes: whatever you don’t correct, they’ll believe.
