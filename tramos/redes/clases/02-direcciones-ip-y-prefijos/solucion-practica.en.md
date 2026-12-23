---
original: 42c939d0ac1e
---
# A reference solution

The Python and `reparto.py` outputs are from a run of our own, with Python 3.14 on macOS. Parts 1 and 5 are calculations by hand. Nothing was tested on a network.

## 1. By hand and in binary

1. 192 is `11000000`; 40, `00101000`; 96, `01100000`; 130, `10000010`; 7, `00000111`.
2. `10101000` is 128 + 32 + 8 = 168; `00010000` is 16; `11111100` is 252.
3. The networks:

| Address | How often a network starts | First | Last |
| --- | --- | --- | --- |
| `192.168.10.75/27` | 32, in the fourth number | `192.168.10.64` | `192.168.10.95` |
| `192.168.10.75/28` | 16, in the fourth number | `192.168.10.64` | `192.168.10.79` |
| `10.44.13.200/21` | 8, in the third number | `10.44.8.0` | `10.44.15.255` |

The first two start in the same place and aren’t the same network: they end somewhere else.

4. **The book.** H1 has an address, `128.96.34.15`, and a mask, `255.255.255.128`. With the slash, `128.96.34.15/25`. From H2 to H1: H2’s network is `128.96.34.128`; with the same mask, 15 falls in the one that starts at 0. They don’t match, so H2 also sends through the router. Here both answers are the same because the mask is the same. No step of the calculation checks it: H1 uses its mask and never sees H2’s. Everyone having the same one is something done by whoever configures them.

## 2. Six pairs, two questions each

| Pair | Network A sees | Network B sees | Does A see B? | Does B see A? |
| --- | --- | --- | --- | --- |
| 1 | `.64` to `.127` | `.64` to `.127` | `True` | `True` |
| 2 | `.128` to `.255` | `.0` to `.127` | `False` | `False` |
| 3 | `10.7.12.0` to `10.7.15.255` | the same | `True` | `True` |
| 4 | `172.20.0.0` to `172.20.255.255` | `172.20.200.0` to `172.20.200.255` | `True` | `False` |
| 5 | `.0` to `.31` | `.16` to `.31` | `True` | `False` |
| 6 | `10.7.1.0` to `10.7.1.255` | `10.7.1.0` to `10.7.1.15` | `True` | `True` |

- **Why the prefix of `propia`:** the sending machine doesn’t know the other one’s prefix. If the function used the prefix of `otra`, it would answer a question no machine asks itself.
- **Pair 2:** 120 and 130 are close, and it’s the only pair in which neither sees the other: they fall on either side of 128.
- **Pairs 4 and 5:** A delivers directly to B; B delivers to its router. With that information you can’t tell which one is wrong. You need the plan: which network it was decided should be there.
- **Pair 6:** any address from `10.7.1.16` to `10.7.1.254` works, for example `10.7.1.100/24`. `lo_ve_en_su_red('10.7.1.5/24', '10.7.1.100/24')` gives `True`, and with `'10.7.1.9/28'` in first place it gives `False`. Two machines seeing each other doesn’t prove that they have the same prefix.

## 3. Three networks for the school

With the router you need 91, 41 and 21 addresses: /25, /26 and /27. `visitas` can also be /26. One plan:

```text
$ python3 reparto.py casos/escuela.txt trabajo/escuela.txt
bien aulas: 192.168.40.0/25, equipos de 192.168.40.1 a 192.168.40.126, broadcast 192.168.40.127
bien oficina: 192.168.40.128/26, equipos de 192.168.40.129 a 192.168.40.190, broadcast 192.168.40.191
bien visitas: 192.168.40.192/27, equipos de 192.168.40.193 a 192.168.40.222, broadcast 192.168.40.223
El reparto cumple las cuatro condiciones.
```

**It isn’t the only one.** There are 12 valid ones. `aulas` goes in one half of the block; `oficina`, in either quarter of the other half; and `visitas`, in the remaining quarter, as a /26 or as one of its two /27s. If the program told you it meets the conditions, it’s right even if it looks nothing like this one. For example: `aulas 192.168.40.128/25`, `oficina 192.168.40.64/26`, `visitas 192.168.40.0/26`.

**Broken on purpose.** Starting from the first plan, one possible change of each kind and what it answers:

```text
oficina 192.168.40.160/26
MAL  oficina: no está alineada. 192.168.40.160 no es el comienzo de una red /26: queda adentro de 192.168.40.128/26.

visitas 192.168.40.160/27
MAL  oficina y visitas: se pisan. 192.168.40.128/26 y 192.168.40.160/27 tienen direcciones en común.

oficina 192.168.40.128/27
MAL  oficina: 192.168.40.128/27 no alcanza. Se pueden asignar 30 direcciones y hacen falta 41, contando la del router.
```

In order: `oficina` isn’t aligned, because `.160` isn’t the start of a /26 network; `oficina` and `visitas` overlap; and `oficina` isn’t big enough, because 30 addresses can be assigned and 41 are needed, counting the router’s.

When a network isn’t aligned, the program doesn’t compare it with the others: there’s no telling which network was meant. That’s why only one message appears in the first case, even though the 64 addresses starting at `.160` would touch `visitas`. Once you correct the network, a new message may appear.

**Which one to choose.** With `visitas` as a /26, the 45 machines fit without touching any configuration, but the block is full. As a /27, 32 aligned addresses are left free: a fourth /27 network fits. If `visitas` grows later, it can become a /26 as long as that space is still free, but the prefix has to be changed on all its machines and on the router. Both choices are good if they say which change they expect and what they lose. Moving `aulas` to the other half changes none of this. And no plan lets `aulas` grow beyond 125 machines: another block will be needed.

## 4. A cooperative, a tight fit

The three numbers are right at the limit: 126, 62 and 30 are what can be assigned in /25, /26 and /27. But the router is missing. With 127, 63 and 31 you have to go up one size: /24, /25 and /26. If you didn’t count it, the program answers something like this, that none of the three is big enough:

```text
MAL  planta: 10.20.8.0/25 no alcanza. Se pueden asignar 126 direcciones y hacen falta 127, contando la del router.
MAL  oficina: 10.20.8.128/26 no alcanza. Se pueden asignar 62 direcciones y hacen falta 63, contando la del router.
MAL  camaras: 10.20.8.192/27 no alcanza. Se pueden asignar 30 direcciones y hacen falta 31, contando la del router.
```

A valid plan:

```text
bien planta: 10.20.8.0/24, equipos de 10.20.8.1 a 10.20.8.254, broadcast 10.20.8.255
bien oficina: 10.20.9.0/25, equipos de 10.20.9.1 a 10.20.9.126, broadcast 10.20.9.127
bien camaras: 10.20.9.128/26, equipos de 10.20.9.129 a 10.20.9.190, broadcast 10.20.9.191
El reparto cumple las cuatro condiciones.
```

**The fourth network** needs 31 addresses, that is, /26. In this plan the 64 from `10.20.9.192` to `10.20.9.255` are left free, and they start at a multiple of 64: `10.20.9.192/26` fits. The same happens in any plan with /24, /25 and /26. If you gave `camaras` a /25, your plan is also valid, but it takes up the whole block and the fourth network doesn’t fit without shrinking it.

## 5. The club’s plan

**1. Where it breaks.** The turnstile has /24: its network goes from `172.20.0.0` to `172.20.0.255`. `control` is `172.20.0.30` and falls inside, so the turnstile answers it directly. `turnos` is `172.20.1.250` and falls outside: the turnstile would have to deliver the reply to a router, and it has none. `turnos` has /23, sees the turnstile on its network and delivers directly. What shows that the request arrives is the turnstile’s log, not that calculation. **It breaks on the way back.**

**2. The manager’s proposal.** With `172.20.0.250/23`, if that address is free, they would communicate: it would fall inside what the turnstile sees. But it doesn’t fix the cause. `turnos` was right: `172.20.1.250` is a Courts address, and Courts goes from `172.20.0.0` to `172.20.1.255`. Any machine between `172.20.1.0` and `172.20.1.254` would still have the problem, for example `172.20.1.20/23`. The failure disappears from sight and comes back with the next machine. The number that stands out isn’t the wrong one.

**3. The seven against the plan.** Three are wrong:

| Machine | Evidence | Smallest change |
| --- | --- | --- |
| `molinete` | The plan says /23 and it has /24 | Prefix /23, with the same address |
| `heladera` | `172.20.2.127` is the last one in `172.20.2.0/25`: the broadcast address | Another free Bar address, from `.2` to `.126`, other than the one `caja` has. The prefix is right |
| `camara-2` | With /26, `.200` is on the network that goes from `.192` to `.255`, and Cameras goes from `.128` to `.191` | A free address from `.130` to `.189`. The prefix is right |

`camara-2` gives another sign: its router, `.129`, isn’t on the network it sees. The other four are right. `camara-1` has `.190`, the last one that can be assigned: it looks odd and it’s valid.

The turnstile having no router is something to ask about, not a proven mistake: it may be deliberate, so that it doesn’t talk to other networks. With the prefix corrected, it doesn’t need one to answer `turnos`.

**4. After correcting.** Read the address, prefix and router on the three machines that were touched, and compare them with the plan. Then test the request from `turnos` to the turnstile, which is the one that failed. Either one alone isn’t enough: the test can work with a wrong prefix, and the configuration can be right while there’s another failure. You also need to write down what was changed and what value was there before.
