---
original: 31378edf33de
---
# Solution: the gliding club’s notes

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. 8000 listens at every address.** The silence did happen, but it doesn’t say where the program listens. **Evidence:** the line `*:8000`. If it listened only on the machine itself it would say `127.0.0.1`, like 3306. And if the request had arrived and nobody were listening at that address, you’d expect a refusal, not silence. **Smallest test:** `nc -nvz -w 3 192.168.72.10 8000` from `meteo`, which is on the same subnet. If it opens, that shows it isn’t local. If it doesn’t answer, that doesn’t make it local either: it points to a filter on `hangar`, and the `ss` line still says where it listens. **What it took:** reading the address in `ss` instead of deducing it from an attempt made from another network.

**6. The name doesn’t identify the device.** The router doesn’t recognise devices: it copies the name the host sends, unless someone set one for that MAC. **Evidence:** the MAC ending in `c4` isn’t on the plan, so nothing written down identifies it. The name is no substitute. **Smallest test:** find the device and compare its MAC with the one in the lease. **What it took:** asking who wrote that piece of data. It may be a tablet; the note takes it as proven.

**8. On the same subnet there is no router in between.** **Evidence:** `meteo`, `camara` and the host nobody wrote down are in 192.168.72.0/24, like `hangar`. They talk to each other without going through the router, and the program listens at `*`. **Smallest test:** the same one as in note 3, from `meteo`. If it opens, there’s a host that gets there in spite of the router. After turning the program off, the same attempt has to give a refusal. **What it took:** following the request’s path before trusting a rule. And even if nobody could get there today, turning it off saves maintaining a program.

## The correct ones that look like them

- **1** is correct. It also uses an attempt from the office, but it rests on `127.0.0.1` and on a refusal. Both sources say the same.
- **2** is correct: it compares by MAC. Note 6 settles for the name.
- **4** is correct: there’s a task that uses it.
- **5** is correct: a TCP attempt proves nothing about a UDP port.
- **7** is correct: other users’ programs are missing, not the ports.
- **9** is correct. It’s about the same program as 3 and 8, and it doesn’t conclude too much: it says what still has to be found out.
