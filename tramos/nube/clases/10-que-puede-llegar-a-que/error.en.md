---
original: eb72a3c23727
---
# The club's report

Fictional case. A bowls club asked an assistant to explain its cloud network from the file. The report was written for this class: it is tidy and sounds sure. **Three of the eight statements are wrong.** Here “wrong” means one of two things: the file contradicts it, or it takes as checked something the file doesn't show.

| Machine | Address | Public | Subnet | Identity |
| --- | --- | --- | --- | --- |
| `turnos` | 10.40.1.10 | 198.51.100.70 | `frente` | `turnos` |
| `camaras` | 10.40.1.20 | 198.51.100.71 | `frente` | `camaras` |
| `socios` | 10.40.2.10 | none | `fondo` | `socios` |

`turnos` handles bookings, `camaras` the cameras and `socios` the member list.

**Routes:** both subnets reach `10.40.0.0/16`. Only `frente` has a route to `0.0.0.0/0`, which is the internet.

| Rule | Direction | Priority | Action | Applies to | Other end | Ports |
| --- | --- | --- | --- | --- | --- | --- |
| k-1 | in | 1000 | allow | identity `turnos` | `0.0.0.0/0` | 443 |
| k-2 | in | 1000 | allow | identity `socios` | identity `turnos` | 5432 |
| k-3 | in | 600 | reject | all | `192.0.2.0/24` | all |
| k-4 | in | 800 | reject | identity `camaras` | `0.0.0.0/0` | 8000 |
| k-5 | in | 1000 | allow | identity `camaras` | `203.0.113.90/32`, the clubhouse | 8000 |
| k-6 | out | 900 | reject | identity `camaras` | `0.0.0.0/0` | all |

The smallest number decides, and in a tie, the one that rejects. By default, in is rejected and out is allowed. Every night, `turnos` saves a copy of the member list in one of the provider's buckets. That is all the assistant was given.

> **Report**
>
> 1. Today, `camaras:8000` can't be reached from the clubhouse, even though k-5 names it.
> 2. Someone at `203.0.113.50` can open `turnos:443`.
> 3. Someone at `192.0.2.15` can't open `turnos:443`, even though k-1 allows anyone.
> 4. Only the address separates `socios:5432` from the internet: with a public one, anyone would get there.
> 5. If k-5 goes to priority 700, the clubhouse still can't see the cameras: k-6 doesn't let them reply.
> 6. The copy of the list is out of the internet's reach, just like `socios`.
> 7. Today, a connection to `socios:5432` can't be opened from the internet.
> 8. A new machine in `frente`, with the identity `turnos`, would reach `socios:5432` without touching any rule.

For each statement you mark, write **the fact that refutes it, or the one that is missing**, **why**, and **how you would write it properly**. For the others, which fact supports them.

Decide on paper first. Then look for **the minimal test** of each error. When the file is enough, it is a single connection in your program. For example, for statement 2:

```sh
python3 redes.py probar club 203.0.113.50 turnos 443
```

At the end you can add `--prioridad RULE=NUMBER` (priority) or `--publica MACHINE=ADDRESS` (public address), to see what would happen with that change. One of the three errors can't be tested with the program: write why.
