---
original: d2e24efb94de
---
# Solution: the print shop’s notes

The wrong ones are **3**, **5** and **8**. The tests with `rutas.py` were run. Those that use Linux commands come from the documentation and **were not run**.

## The three wrong ones

**3. There is no second attempt.** The machine chooses the longest row that covers the destination and sends the packet that way. The table doesn’t say whether the router is on. As long as the row stays, the shorter one doesn’t come into play. **Evidence:** the old link in reading 2: the paper cutter is cut off even though the `192.168.20.0/24` row works. **Smallest test:** `python3 rutas.py recorrer redes/vivero.txt mostrador camara`. In `r1` there is a `/24` that leads to the right place, and the packet still goes to the router that is no longer there. The program applies the rule, so it shows what the rule says. On a real network you check it as in step 7 of part 4: with the row towards a router that doesn’t exist, `ping` `192.168.20.200` and then run `ip route get`. It should still show `192.168.10.2`. This was not run. **What it took:** separating “which row it chooses” from “whether that row works.” A shorter row works as a backup only if the long one **disappears** from the table.

**5. The reply doesn’t retrace the path.** It’s a new packet, with another destination, and the first one to decide is the plotter, with its own table. **Evidence:** variants A and C in part 3: the request arrives and the reply doesn’t. **Smallest test:** `python3 rutas.py recorrer redes/imprenta-a.txt caja plotter`: the way there says `LLEGA` (arrives) and the way back, `NO LLEGA` (doesn’t arrive). **What it took:** doing for the way back the same working-out as for the way there, from the other end.

**8. The next hop has to be a neighbor.** The till is connected only to `192.168.10.0/24`. It has no way to deliver a frame to `10.0.0.2`: that address is on the other side of `r1`. **Evidence:** the till’s only interface and the prefix of its network. **Smallest test:** in a copy of `redes/imprenta-a.txt`, add `ruta 192.168.20.0/24 via 10.0.0.2` to `caja` and trace from `caja` to `plotter`. The way there breaks at the till: `10.0.0.2 no está en una red conectada a caja` (isn’t in a network connected to `caja`). On Linux, `ip route add` should reject that row: the manual keeps the `onlink` option for skipping that check. This was not run. **What it took:** asking which networks the machine that gets the row is connected to, not whether the router exists.

## The correct ones that look like them

- **1 and 2** are two correct statements about the same rule. 2 doesn’t contradict it: the default route has length zero, and that’s why it’s left for last.
- **4** is correct and looks like 5. The difference is the evidence: a reply received proves both trips, and a request received proves one. It’s also limited to those two addresses, because a longer row may treat another one in the same workshop differently.
- **6** is correct: removing one row doesn’t touch the others. The till’s neighbors fall within `192.168.10.0/24`, which is still there.
- **7** is correct: answering a `ping` to its own address isn’t forwarding. The “can” matters: there has to be a row for the reply, and here it’s the connected one.
- **9** is correct and is the most cautious one. The capture rules out a break on the way there, but the plotter may have its route and not answer those requests.

Shortcuts don’t work here: the first pair is made of two correct ones and the wrong ones aren’t the longest in the list.
