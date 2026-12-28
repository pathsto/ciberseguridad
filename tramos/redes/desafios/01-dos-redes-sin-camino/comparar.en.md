---
original: 990928fd2440
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

<!-- con-niveles
**If you did the essential version,** part 1 is enough.
-->

## 1. The two frames

| | Frame 1 | Frame 2 | Where it comes from |
| --- | --- | --- | --- |
| Goes to | `r2`, `…53:72` | `r1`, `…53:71` | bytes 0 to 5 of the frame |
| Comes from | `r1`, `…53:71` | `r2`, `…53:72` | bytes 6 to 11 |
| Total length | 84 (`0054`) | 84 | bytes 2 and 3 of IPv4 |
| Identification | `6b1e` | `6b1e` | bytes 4 and 5 |
| TTL | 63 (`3f`) | 62 (`3e`) | byte 8 |
| Source IP | `10.94.5.37`, `mesa` | the same | bytes 12 to 15 |
| Destination IP | `10.94.74.18`, `planos` | the same | bytes 16 to 19 |

**Together they show a loop.** It is the same packet: the identification and both IPs are the same. `r1` gives it to `r2` and `r2` gives it back to `r1`, with one less TTL each time.

**Objective 1 is “achieved”** if you have the facts the challenge asks for in each frame and you say that it is the same packet, that it comes back, and how you know. “They are a request and its reply” does not count: in a reply, the source and destination IPs would be swapped.

## 2. The faults

There are three.

| | Where | What causes it | What happens to the packet | What shows it |
| --- | --- | --- | --- | --- |
| **A** | `r2` | The row `10.94.64.0/21` goes up to `10.94.71.255`. The network is a `/20` and goes up to `10.94.79.255` | Anything for `10.94.72.0` onwards uses the default route and goes back to `r1`. `r1` has the right row and gives it to `r2` again. It goes round until the TTL runs out | Tests 2 and 9. Test 1 works because `10.94.66.12` is inside the `/21` |
| **B** | `planos` | The `/16` prefix. It believes `10.94.5.37` is on its own network | It does not give the reply to `r3`: it asks with ARP and nobody answers. The reply never leaves | Tests 4 and 7. Test 3 works because `indice` really is its neighbor |
| **C** | `r2` | The filter drops the ICMP type 3 messages `r2` creates, and the notice that a packet does not fit is one of them | A packet of more than 1452 with DF is dropped without `mesa` finding out. TCP repeats it at the same size and it is lost again | Tests 5, 6 and 8. 1424 + 8 + 20 = 1452, exactly |

The notice in test 2 did arrive because it is type 11: that filter does not touch it.

**The map library's statement** makes three claims and all three fall:

- `mesa` is properly plugged in: it talks to `indice` (test 1).
- `planos` is properly plugged in: it talks to `indice` (test 3). The *Host Unreachable* in test 4 was written by `planos` itself: it says that nobody answered its ARP in `deposito`, not that `mesa` is off.
- With `indice` not everything is perfect: tests 6 and 8 fail.

**Objective 2 is “achieved”** with the three faults, each with machine, fact, effect and test, and two tests against the statement.

## 3. The repair

One that works:

| Where | Before | After |
| --- | --- | --- |
| `r2` | `10.94.64.0/21` via `172.29.6.6` | `10.94.64.0/20` via `172.29.6.6` |
| `planos` | `10.94.74.18/16` | `10.94.74.18/20` |
| `r2`, filter | drop ICMP type 3 | without that rule |

Others that work too:

- **Fault A:** leave the `/21` and add `10.94.72.0/21` via `172.29.6.6`. Between them they cover the `/20`.
- **Fault B:** leave the `/16` and add on `planos` a row `10.94.4.0/23` via `10.94.64.1`. It is longer than the `/16`, so it wins. The prefix still does not match the plan, and it is worth writing that down.
- **Fault C:** accept type 3, code 4, before the rule that drops. It is enough for the size. The other type 3 notices from `r2` are still lost.

These look as if they work and do not:

| Change | What it leaves wrong |
| --- | --- |
| On `r2`, a row only for `10.94.74.18/32` | `mesa` reaches `planos`. The next machine they put at `10.94.77.5` falls into the same loop |
| On `r2`, `10.94.72.0/22` | It goes up to `10.94.75.255`. From `10.94.76.0` to `10.94.79.255` the loop is still there |
| On `r2`, pointing the default route at `r3` | `deposito` is left without internet: the packet goes from `r3` to `r2` and back to `r3` |
| On `planos`, a row only for `10.94.5.37/32` | The other machines in `sala` still get no reply |
| On `mesa`, sending everything in smaller packets | The other machines in `sala` still do not find out |
| Raising the MTU of link B | The challenge says that cannot be done |

**Objective 3 is “achieved”** if, with your changes in the tables:

1. `10.94.4.200` and `10.94.5.250` reach `10.94.64.9`, `10.94.71.9`, `10.94.72.9` and `10.94.79.9`, and `planos` and `indice` answer them.
2. `r2` can notify that a 1453-byte packet does not fit, and the notice arrives.
3. `planos` reaches `indice`, and both networks get out to the internet.

## 4. The prediction

What `mesa` shows depending on which faults have been repaired, in any order. “Small” is `ping -c 1 10.94.74.18` and “large” is the one with `-M do -s 1425`, which is 1453 bytes long.

| Repaired | Small | Large | Where it is cut off |
| --- | --- | --- | --- |
| none, only B, only C, or B and C | *Time to live exceeded* from `172.29.6.2` | the same | In the loop between `r1` and `r2`. Both go round on link A, which accepts 1500 |
| only A | silence | silence | The small one **reaches** `planos` and the reply does not leave. The large one is dropped on `r2`, with no notice |
| A and B | it answers | silence | The large one, on `r2`, with no notice |
| A and C | silence | notice from `172.29.6.2`: it does not fit, MTU 1452 | The small one, at the reply from `planos`. The large one, on `r2`, which now sends a notice |
| all three | it answers | notice from `172.29.6.2`: it does not fit, MTU 1452 | The large one does not fit, and that cannot be changed. Now `mesa` knows and can send smaller ones |

Two things to look at in your work:

- **After A, the change is progress** even though `mesa` goes from a notice to silence: before, the packet did not arrive, and now it does.
- **With all three repaired, the large one still gets no answer.** What was fixed is the notice. With it, the 6 MB copy makes its packets smaller and finishes. If you wrote “it answers”, check the calculation: 1425 + 28 = 1453.

On Linux, the text `ping` shows for that notice is something like `Frag needed and DF set (mtu = 1452)`. You do not need to write it that way.

**Objective 4 is “achieved”** if each of your steps matches its row and the reason says where it is cut off. If your first change was B or C, the right prediction was “the same is seen”.

## 5. What to do next

- **<!-- con-niveles The objectives of your version--><!-- sin-niveles -->All four objectives<!-- /sin-niveles --> “achieved”:** the challenge is complete.<!-- con-niveles  That is all four in the full version, and objective 1 in the essential one.--> Keep your work.
- **One of them “not yet”:** fix that part and compare it again. If you had to copy the solution, close it and write it again another day, without looking.
- **If an assistant told you something else,** ask it for the path machine by machine and compare each row with the tables in the challenge.

> **Source:** the case, the tables and the calculations are our own; the rows in part 4 were checked by a standalone program that applies the rules of classes 2, 4 and 5. The network was not set up. The notices, from [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html); the one that says it does not fit and its MTU, from §4 of [RFC 1191](https://www.rfc-editor.org/rfc/rfc1191.html); the text of `ping`, from its [code](https://github.com/iputils/iputils/blob/20250605/ping/ping.c). Linked only.
