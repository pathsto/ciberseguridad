---
original: 324e95d42c70
---
# A reference solution

The frames and the tables were calculated with `red.py`. **The lab in part 4 was not run on a virtual machine:** what it says about Linux comes from the documentation. If your output says something else, yours is what counts: write it down and look for the cause.

## 1. The rules in the source

**The table saves work; it isn’t needed to arrive.** Whatever the switch doesn’t know goes out on every port except the one it came in on, so it reaches the destination anyway. With the table always empty, every frame would go to every cable: capacity is spent on machines that discard them, and anyone can capture them.

**Whoever hears an ARP question:** if it already had whoever is asking, it refreshes the entry; if it’s the one being looked for, it adds the entry even if it didn’t have it, and replies; if it’s neither, it doesn’t store anything.

**If it learned from the destination:** `edicion` → `impresora` comes in on 1, and the switch would write down `impresora` on 1. That’s false: the frame came in on 1, the printer isn’t there. When it looks up the destination, it finds it on the same port the frame came in on, and by the small rule it doesn’t send the frame anywhere. The same happens with `notebook` → `impresora`: it writes it down on 3, over what it had before, and doesn’t send it either. Neither of the two arrives. If you assumed that it decides first and learns afterwards, the first frame goes out on every other port and the second only on 1, where it gets lost: that’s valid too, if you stated the order.

In `red.py`, the line `self.tabla[origen.nombre] = …` learns, `self.conocido(destino)` decides and the small rule is `if sale == entra`. In `recibir_arp`, `es_para_el` is the second case and `self.vecino(…)`, the first.

## 2. Ten frames and a switch

| | Learns | Looks up the destination | Goes out on | Does it reach it? |
| --- | --- | --- | --- | --- |
| 1 | `edicion` on 1 | Not there | 2 3 4 5 | Yes |
| 2 | `impresora` on 2 | On 1 | 1 | Yes |
| 3 | `edicion`, refreshes | On 2 | 2 | Yes |
| 4 | `notebook` on 3 | Broadcast | 1 2 4 5 | Everyone |
| 5 | `router` on 4 | On 3 | 3 | Yes |
| 6 | `edicion`, refreshes | On 3, **old** | 3 | **No** |
| 7 | `notebook` moves to 5 | On 4 | 4 | Yes |
| 8 | `edicion`, refreshes | On 5 | 5 | Yes |
| 9 | `router` on 4 | Expired | 1 2 3 5 | Yes |
| 10 | `impresora` on 2 | On 4 | 4 | Yes |

The most confusing ones: 5 goes out on a single port because the broadcast in 4 taught where `notebook` was; and 6 gets lost even though the table “has” the information.

**Without frame 2** only 3 changes: `impresora` never talked, so it goes out on 2 3 4 5. Frame 9 doesn’t change, because by then the entry had already expired.

**With the table emptied before 6**, it goes out on 2 3 4 5 and arrives, because `notebook` is on 5. Frame 7 also changes: the switch forgot `router`, and it goes out on 1 2 3 4. A missing entry costs extra frames; an old one costs the delivery.

The round is different each time. If one says `revisala` (“look at it again”), go back to the last frame the destination **sent**: which port it came in on, how long ago, and whether the table was emptied in between. If it says `no se entiende` (“can’t be read”), write only the numbers.

## 3. Before the packet, a question

There are 13 frames:

| | Who → destination Ethernet address | What it carries | Destination IP address | Goes out on |
| --- | --- | --- | --- | --- |
| a1 | `edicion` → broadcast | ARP: who has `192.168.30.30`? | | 2 3 4 5 |
| a2 | `impresora` → `edicion` | ARP: that’s me | | 1 |
| a3 | `edicion` → `impresora` | IP packet | `192.168.30.30` | 2 |
| a4 | `impresora` → `edicion` | IP packet | `192.168.30.20` | 1 |
| b1 | `edicion` → broadcast | ARP: who has `192.168.30.1`? | | 2 3 4 5 |
| b2 | `router` → `edicion` | ARP: that’s me | | 1 |
| b3 | `edicion` → `router` | IP packet | **`198.51.100.7`** | 4 |
| b4 | `router` → `edicion` | IP packet | `192.168.30.20` | 1 |
| c1 | `notebook` → broadcast | ARP: who has `192.168.30.20`? | | 1 2 4 5 |
| c2 | `edicion` → `notebook` | ARP: that’s me | | 3 |
| c3 | `notebook` → `edicion` | IP packet | `192.168.30.20` | 1 |
| c4 | `edicion` → `notebook` | IP packet | `192.168.30.40` | 3 |
| d1 | `edicion` → broadcast | ARP: who has `192.168.30.99`? | | 2 3 4 5 |

In a4 and b4 no one asks: `impresora` and `router` stored `edicion` when they received its question. In d no packet goes out. In b4 the packet comes from `198.51.100.7` and the frame, from `router`: it’s b3 in reverse.

**Tables at the end.** Switch: `edicion` 1, `impresora` 2, `notebook` 3, `router` 4. Neighbors of `edicion`: the other three. Of `impresora`, `router` and `notebook`: only `edicion`.

**On `notebook` you see** a1, b1, the four from c and d1. From a and b, only the question.

**Why `notebook` asked in c:** it heard the questions from `edicion`, but they weren’t for it and it had no entry to update. It didn’t store anything.

**The questions about `.30` and `.99` look the same.** There is no difference at all in that capture, and one of them got a reply. Not seeing the reply doesn’t prove that it’s missing. The program asks only once: on a network with Linux, the question no one answers is repeated, and that is a clue.

## 4. Empty one table and not the other

| What is emptied | First frame of the request | What `notebook` sees |
| --- | --- | --- |
| Nothing, new tables | ARP question | The question |
| The switch | The packet, for `impresora` | **The packet**, no question |
| The neighbors of `edicion` | ARP question | **The question**, no packet |

If `notebook` sees someone else’s packet and no question, the switch’s entry was missing, and `edicion` had its own. If it sees the question, the one on `edicion` was missing. It says nothing about the switch’s: it could have been complete or empty, as with `esperar 1000`. In neither case does it see the reply.

- **Before anyone talks**, the switch table should be empty. That’s why the script turns off IPv6 in the namespaces. If an entry shows up, someone sent a frame: look at it in a capture.
- **Towards another network**, the request carries the Ethernet address of `router`, `00:00:5e:00:53:01`, and the IP address `198.51.100.7`.
- **The absent machine.** The documentation says Linux asks up to three times by broadcast, one second apart. While it waits, the entry shows as `INCOMPLETE`; when it gives up, as `FAILED`. Depending on when you look, either is valid.
- **After deleting,** `diff` shouldn’t show anything. If there is a difference, check whether it’s something that changed on its own on the machine.

**Without a virtual machine.** With `esperar 200` only the switch’s expires: the request starts with the packet, which goes out on 2 3 4, as when emptying the switch. With `esperar 1000` both expire and everything starts over, with the question. For `edicion`, an IP address no one uses and a machine that is off look the same: question and silence.

Three things the program can’t show: the repeated questions and how long it waits; the confirmation of a doubtful entry, addressed to a single machine; and everything systems send on their own, which on a real network teaches the switch without anyone asking.

## 5. The optician’s report

**Point by point.**

1. **The first half is right and the second isn’t.** `mostrador` did ask. That `respaldo` didn’t see a reply means nothing: it would go only to `mostrador`. And there is evidence that it got one: at 420 seconds it sends a packet to the lens machine’s Ethernet address, without asking again. It already knew it.
2. **The fact is true and the conclusion isn’t.** The switch didn’t have the lens machine in its table, so it sends on every port. Most likely the entry expired in those seven minutes. That’s what it’s supposed to do.
3. **It doesn’t follow.** No one replied, or at least `respaldo` couldn’t have seen it. But that question says nothing about the server: it’s a broadcast that doesn’t leave the switch, and the server is at another branch. On or off, it couldn’t hear it.
4. **The first sentence is a fact. The rest isn’t.** `respaldo` reached the server. Nothing shows that it was turned on in between, and the report closes a problem that is still there.

**The line that shows the fault** is the one at 430 seconds: `¿quién tiene 10.80.1.7?`. That IP address is in another network. `mostrador` should have asked about `10.60.5.1`, as `respaldo` did ten seconds later to reach the same server. If it asks about the destination, it’s because it believes it’s in its own network.

**What to check.** The prefix on `mostrador`, with `ip addr`. I expect one shorter than `/24`: for `10.60` and `10.80` to be the same network it has to be `/9` or less, for example `/8`. I would change it to `/24`, which is what the plan says. There could also be an extra route saying that `10.80.1.7` is directly connected: `ip route` shows it. That’s a valid answer, if you say how to tell them apart.

Adding a route on `mostrador` to `10.80.1.0/24` via the router would make the prescriptions work, and would leave everything else that starts with 10 wrong. Restarting the switch or turning on the server fixes nothing.

**After the repair**, from `respaldo`: a question from `mostrador` about `10.60.5.1`, if it didn’t have it in its table, and nothing else. The router’s reply, the request and the prescriptions can’t be seen from there. Their not showing up isn’t a bad sign: it has to be checked on `mostrador`.

**What would change my mind.** `mostrador` having `/24` and no extra route. Or it asking about `10.80.1.7` again with the prefix corrected.

**What can’t be known.** What the lens machine replied, whether the server was on at 430 seconds and whether there is another fault beyond the router. The capture shows a single cable.

In `redes/optica.txt`, the prefix is `/8`. With `/24` in the copy, the question at 430 seconds becomes one about `10.60.5.1` and the request goes out to `router`.

> **Source:** the rules, from §§3.2.1 and 3.3.6 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/ethernet.html), by Larry Peterson and Bruce Davie. How many times Linux asks and the states of an entry, from [arp(7)](https://man7.org/linux/man-pages/man7/arp.7.html) and [ip-neighbour(8)](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html). All of that is only linked. The rest is our own.
