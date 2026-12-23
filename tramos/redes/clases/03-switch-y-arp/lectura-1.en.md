---
original: a48c9ed3dea8
---
# The switch learns by looking at the source

## A studio with four machines

Fictional case. A photography studio has four machines plugged into a **switch**, the device that joins the cables of a local network. Each cable goes to a **port**, a numbered socket on the switch. It isn’t a program’s port, like 8080: they share a name and are different things.

| Machine | Switch port | Ethernet address |
| --- | --- | --- |
| `edicion`, the editing computer | 1 | `00:00:5e:00:53:20` |
| `impresora`, the printer | 2 | `00:00:5e:00:53:30` |
| `notebook`, a laptop | 3 | `00:00:5e:00:53:40` |
| `router`, the way out to other networks | 4 | `00:00:5e:00:53:01` |

The **Ethernet address**, or MAC address, identifies a network card. What travels along the cable is a **frame**: it starts with two Ethernet addresses, destination and source, and carries something else inside, for example an IP packet. To avoid repeating numbers, from here on we use each machine’s name instead of its address.

To decide where a frame goes out, this switch looks at those two addresses and nothing else. It doesn’t care about the IP addresses or what’s inside. It doesn’t change any address: the frame goes out just as it came in.

## Two uses for two addresses

The switch has an **address table** that says which port each address is on. No one fills it in. The switch builds it on its own, from the frames it receives, and with each one it does two things, in this order:

1. **It learns from the source.** If the frame came in on port 1 and `edicion` sent it, then `edicion` is reached through port 1. It writes that down, and if it already had it, it refreshes it.
2. **It decides with the destination.** It looks it up in the table:

| The destination… | The frame goes out… |
| --- | --- |
| is in the table | only on that port |
| isn’t in the table | on every port except the one it came in on |
| is the **broadcast** address, `ff:ff:ff:ff:ff:ff`, which means “for everyone” | on every port except the one it came in on |

The last two rows give the same path for different reasons. In a broadcast, the sender **wants** it to reach everyone. In the other, the switch **doesn’t know** and sends it everywhere so as not to lose the frame. That is called *flooding*.

One small rule is missing. If the destination is on the same port the frame came in on, the switch doesn’t send it anywhere. That happens when there is another switch on that port, with several machines.

## A solved case

The switch has just been turned on: its table is empty. Four frames go by.

| Frame | Learns | Looks up | Goes out on | Why |
| --- | --- | --- | --- | --- |
| `edicion` → `impresora` | `edicion` on 1 | `impresora`: not there | 2, 3 and 4 | It doesn’t know where it is |
| `impresora` → `edicion` | `impresora` on 2 | `edicion`: on 1 | 1 | It learned it from the first one |
| `edicion` → `impresora` | `edicion`, refreshed | `impresora`: on 2 | 2 | It learned it from the second one |
| `notebook` → broadcast | `notebook` on 3 | It’s for everyone | 1, 2 and 4 | It doesn’t look anyone up |

Look at the first row: the switch learned where **the one talking** is, not where the printer is. It only found that out when the printer sent something. A machine that only receives and never sends anything doesn’t get into the table.

Look at the last one too. A broadcast teaches the same as any other frame, because it also has a source.

## Going out doesn’t mean being used

The first frame also reached `notebook` and `router`. It wasn’t for them. The network card compares the destination with its own address and discards whatever isn’t its own or a broadcast.

That is the normal situation, but it isn’t a protection. A capture program such as `tcpdump` can ask the card to hand over everything that arrives on the cable. So whoever captures on `notebook` sees what the switch sends out on port 3: its own traffic, the broadcasts and the frames with an unknown destination.

> **Source:** how a switch learns, and what it does with an unknown address and with a broadcast, from §§3.2.1 and 3.2.4 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/ethernet.html), by Larry Peterson and Bruce Davie. The book says *bridge* for the same device. That a machine discards the frames that aren’t for it, from its [§2.6.2](https://book.systemsapproach.org/direct/ethernet.html), “Addresses.” That `tcpdump` puts the card in that mode unless asked not to, from the `-p` option of [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html). All of that is only linked. The case and the tables are our own.
