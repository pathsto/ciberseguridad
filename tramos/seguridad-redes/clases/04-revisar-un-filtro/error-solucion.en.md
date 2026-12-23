---
original: 141316e3b7c9
---
# Solution: the review notes

The wrong ones are **2**, **4** and **8**. The answers were calculated by `revisar.py` with the files in `criadero/`: they show what the rules say, not a network.

In the output, `pasa` means it gets through, `no pasa` that it doesn’t, `regla` is rule and `política`, policy.

## The three wrong ones

**2. The test came from another machine.** Rule 6 allows `comedero`, through `estanques`. `gerencia` comes in through `oficina`, and no row of the table gives it `alarmas`: not getting through is correct. **Evidence:** the condition `ip saddr 10.58.20.12` in rule 6. **Smallest test:** two connections to port 9000 of `10.58.30.25`. From `gerencia`: `no pasa (forward, política drop)`. From `comedero`: `pasa (forward, regla 6)`. **What was needed:** asking which rule decides that connection before blaming one.

**4. Rule 3 doesn’t see IPv6.** Only an IPv4 packet meets `ip saddr`. **Smallest test:** coming in through `oficina` with `sonda`’s address, towards `registro`, 8080. Over IPv4: `no pasa (forward, regla 3)`. Over IPv6, from `2001:db8:58:20::11` to `2001:db8:58:30::20`: `pasa (forward, regla 8)`. **What was needed:** testing both families. A matching rule with `ip6 saddr != 2001:db8:58:10::/64` is missing, and another for `estanques`.

**8. It can be loaded, but it doesn’t leave the earlier filter.** Without `flush ruleset` on the first line, `nft -f` adds the old rules at the end of the same chain, behind the new ones. **Evidence:** in nft(8), a rule added without saying where goes to the end of the chain. **Smallest test:** join the two files, which is what would end up loaded, and test something the two versions decided differently:

```sh
cat criadero/nuevo.nft criadero/actual.nft > junto.nft
python3 revisar.py decide criadero junto.nft oficina 10.58.20.11 10.58.30.20 8080
python3 revisar.py decide criadero criadero/actual.nft oficina 10.58.20.11 10.58.30.20 8080
```

The first gives `no pasa (forward, regla 3)`: a new rule is still in charge. The second, the earlier filter on its own, gives `pasa (forward, regla 6)`. They aren’t the same filter. **What was needed:** separating “it can be loaded” from “it replaces what is there”.

## The correct ones that look similar

- **1** is correct: no rule matches `10.58.20.12` to `10.58.30.20:8080`, and the policy decides. Dropping it separately wouldn’t change the result.
- **3** is correct and looks like 4: both are about false addresses. In 3, both addresses belong to `estanques`, and no source rule tells them apart.
- **5** and **6** are both correct, and one doesn’t follow from the other: it depends on whether that interface’s permissions name the source. Without 2, a packet through `estanques` with `gerencia`’s address is dropped by the policy. Without 3, one through `oficina` with `sonda`’s gets through on the `registro` rule.
- **7** is correct: rule 1 accepts what continues a connection without checking whether it would be allowed to start today.
- **9** is correct: `nft` ignores what follows `#`, and the `comment` is part of the rule. When you list what is loaded, only the second appears.
