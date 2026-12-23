---
original: 75ae7d72b571
---
# Solution: the notes on frame 9

The wrong ones are **4**, **6** and **8**. The correct lengths are 14 of Ethernet, 28 of IPv4, 8 of UDP, 2 of data and 8 of padding: they add up to 60.

## The three wrong ones

**4. That address is the destination.** The bytes are read correctly and so is the position, but in the IPv4 header the source is at 12 to 15 and the destination, at 16 to 19. In the frame that’s 26 to 29 and 30 to 33. **Evidence:** at 26 to 29 it says `c000 0250`: it was sent by `192.0.2.80`, and it goes **to** `192.0.2.10`. **Smallest test:** 30 − 14 = 16, which is where the destination starts. **What it took:** not stopping at the value being a known address. In IP the source comes first; in Ethernet, the destination. That change of order is what confuses.

**6. The total length includes the header.** `0026` is 38, and the IP header’s 28 are already in it. **Evidence:** 14 + 38 = 52, less than 60: nothing is missing, there are 8 bytes left over. **Smallest test:** 38 − 28 = 10, which is exactly what UDP’s length says. If the 38 didn’t include the header, UDP would have to say 38. **What it took:** remembering what each field counts, and comparing it with the other one before declaring a capture cut short.

**8. The data is 2 bytes.** The 10 in note 7 is true, but it also counts the 8 of the UDP header. **Evidence:** `000a` at 46 and 47: 10 − 8 = 2, `6f 6b`. **Smallest test:** the packet ends at 52, so the eight zeros, from 52 to 59, are outside. **What it took:** distrusting the coincidence. From 50 to the end there are exactly 10 bytes, and the field says 10: it looks like a confirmation and it’s chance.

## The correct ones that look like them

- **1** and **3** give the first two boundaries, one by fixed size and the other by a field. 3 uses the unit correctly: 7 × 4 = 28.
- **2** is correct and looks like 4: it also gives an address a role. In Ethernet, the first one is the destination.
- **5** is correct: 14 + 28 = 42, and UDP is always 8 long.
- **7** is correct: 42 + 4 = 46. It doesn’t have 8’s defect, because it says what the field is worth and not what it counts.
- **9** is correct: without the 8 bytes of options, the packet would be 30 long, less than the minimum of 46. Ethernet would pad up to 60 anyway, with 16 bytes instead of 8.
