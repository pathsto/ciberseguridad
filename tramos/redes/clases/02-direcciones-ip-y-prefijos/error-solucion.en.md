---
original: 2f7fc90dc073
---
# Solution: Tomás’s notes

The wrong ones are **2**, **5** and **7**. The lines of Python were run with Python 3.14; before each one you need `from ipaddress import ip_interface, ip_network`.

## The three wrong ones

**2. With /22 they’re on the same network.** Of the 22 bits, 16 are the first two numbers and 6 come from the third. 2 are left for the machine: networks start every 4, at 8, 12, 16… Both 8 and 11 are in the one that goes from `10.4.8.0` to `10.4.11.255`. **Evidence:** 8 is `00001000` and 11 is `00001011`; their first six bits are equal. **Smallest test:** `ip_interface('10.4.8.20/22').network == ip_interface('10.4.11.20/22').network` gives `True`. **What it took to notice:** not reading “different number” as “different network”. That holds only when the cut falls exactly between two numbers.

**5. It doesn’t hold in both directions.** Each machine uses its own prefix. **Evidence:** the computer and the printer in reading 2. With `192.168.10.20/24` and `192.168.10.200/25`, the first sees the second on its network, and the second doesn’t see the first. **Smallest test:** `ip_interface('192.168.10.200/25').ip in ip_interface('192.168.10.20/24').network` gives `True`, and with the two addresses swapped it gives `False`. **What it took to notice:** asking “according to whom?”. The statement would be true if it added “and both have the same prefix”.

**7. There’s room, but it doesn’t start where it needs to.** From `.96` to `.159` there are 64 addresses, exactly those of a /26. But a /26 starts at a multiple of 64, and 96 isn’t one. The two that touch that space are `.64/26` and `.128/26`, and each is missing half. **Evidence:** 96 is `01100000` and 159 is `10011111`: they differ in the first bit, so they don’t share the first 26 bits of the address. **Smallest test:** `ip_network('192.168.40.96/26')` gives an error, `192.168.40.96/26 has host bits set`. **What it took to notice:** checking the alignment as well as the quantity. Two /27 networks fit there, at `.96` and at `.128`.

## The correct ones that look like them

- **1** uses the very reasoning that’s missing in 2: it finds where the network starts and ends, and checks whether both addresses are inside.
- **3** is correct: 32 minus the network address and the broadcast address is 30, and one belongs to the router.
- **4** is correct: the network is `10.4.8.0/22` and its broadcast address is `10.4.11.255`. A number ending in 255 says nothing unless you look at the prefix.
- **6** looks like 5, but it doesn’t promise a rule: it says it can happen and gives a case. `10.4.1.9` is among the 256 addresses the first one sees, and `10.4.1.5` is among the 16 the second one sees.
- **8** is correct: none of the four conditions forbids gaps. Unlike 7, it doesn’t say that any network fits in any gap.
- **9** is correct: each machine’s calculation decides, not the cable. It doesn’t have the flaw in 5, because it assumes nothing about what the other one concludes.

Looking for “one wrong per pair” isn’t enough: 3 and 4 are both correct, and 7 has no partner.
