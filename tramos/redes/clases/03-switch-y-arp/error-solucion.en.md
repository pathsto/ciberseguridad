---
original: 182f9da551e8
---
# Solution: the studio’s notes

The wrong ones are **3**, **5** and **8**. The tests with `red.py` were run. The program applies the rules from the class: it shows what the rules say, not what a network did. The tests with Linux commands come from the documentation and **were not run**.

## The three wrong ones

**3. A broadcast has a source too.** To learn, the switch doesn’t look at who a frame is going to, but at who sends it. **Evidence:** frame 4 in part 2 is a broadcast from `notebook`, and frame 5, which goes to `notebook`, goes out only on port 3. **Smallest test:** `python3 red.py seguir redes/tramas.txt`. Frame 4 says `aprende notebook en el 3` (“learns notebook on 3”). **What it took:** separating the two uses. “For everyone” is about the destination, which decides where it goes out. The source is always one machine.

**5. The frame goes to the router; the packet doesn’t.** The destination Ethernet address is the router’s. The destination IP address is `198.51.100.7`. If it were the router’s, the router would think the packet was for itself and would have no way of knowing where it was going. **Evidence:** frame 7 in part 3. **Smallest test:** `python3 red.py seguir redes/arp.txt`. It says `edicion -> router  IP: de 192.168.30.20 a 198.51.100.7`. On a real network, `tcpdump -e -n` shows both addresses on the same line. **What it took:** asking separately who it gets handed to now and where it has to end up.

**8. They are two tables.** `edicion` asks with ARP when the printer is missing from **its own** neighbor table. It doesn’t know what the switch has, and it doesn’t matter: if the switch doesn’t know the printer, it sends the frame on every port and it arrives. **Evidence:** in part 4, after emptying only the switch table, the packet goes out with no question before it. **Smallest test:** in a copy of `redes/tablas.txt`, add `vaciar switch` and `pedir edicion 192.168.30.30`. Frame 5 is `edicion -> impresora`, goes out on 2 3 4, and there is no other ARP question. **What it took:** saying which machine the table belongs to before drawing the conclusion.

## The correct ones that look like them

- **1 and 2** are both correct. Each one uses one of the two addresses: it learns with the source and decides with the destination. Statement 3 contradicts 1 without naming it.
- **4** is correct and comes before 5. It asks about the router because the destination is in another network. That’s where the confusion in 5 comes from: asking about the router doesn’t make the router the packet’s destination.
- **6** is correct. The question reaches `impresora`, but it wasn’t for it and it had no entry to update. The switch, on the other hand, did learn `notebook` from that frame.
- **7** is correct: the reply goes only to `edicion`, so not seeing it doesn’t prove that it’s missing. In `red.py`, which asks only once, it looks the same if the printer is off. On a network with Linux there may be a clue: if no one replies, the question is repeated. That suggests that `edicion` didn’t get the reply, not why.
- **9** is correct, and the “may” matters. An old entry sends to the wrong place; a missing one doesn’t. That’s why what 9 describes is a problem and what 8 describes isn’t.

Shortcuts don’t work here: the first pair is two correct ones, so are 6 and 7, and the wrong ones aren’t the longest.
