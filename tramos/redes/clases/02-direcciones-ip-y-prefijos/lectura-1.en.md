---
original: 3860106789e8
---
# The address alone isn’t enough

## Two addresses that start the same

Fictional case. At a music school, the office computer has the address `192.168.10.20` and the printer has `192.168.10.200`. They’re plugged into the same switch, the device that connects the cables of a local network. Tomás, who sets up the network, says: “They start the same, so they’re on the same network.”

He may be right. With that information, you can’t tell yet.

An **IPv4 address** is 32 bits. It’s written as four numbers from 0 to 255 because each one takes 8 bits. One part of the address says which **network** the machine is on, and the rest says which **machine** it is within that network. It’s the same idea as splitting a memory address into a page number and an offset. The point where the address is cut can’t be seen in the address itself: another piece of information gives it, the **prefix**.

## Review: converting a number to binary

In an 8-bit number, each place is worth twice the one to its right:

| Place | 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

To convert a number to binary, go through the places from left to right. If the value fits in what you have left, write 1 and subtract it; if it doesn’t, write 0. With 200:

1. 128 fits in 200: **1**, 72 left.
2. 64 fits in 72: **1**, 8 left.
3. 32 doesn’t fit: **0**. 16 doesn’t fit: **0**.
4. 8 fits: **1**, 0 left. The remaining three are **0**.

200 is `11001000`. To go back, add up the places that have a 1: 128 + 64 + 8 = 200. By the same method, 20 is 16 + 4, `00010100`. Leading zeros are written out: there are always eight places.

## The prefix says where to cut

`192.168.10.20/24` reads like this: the first **24 bits** indicate the network, and the remaining 8, the machine. The number after the slash is the length of the prefix.

Two addresses are on the same network, according to a prefix, if their first bits, as many as the prefix says, are equal. The others aren’t looked at.

With **/24**, the first 24 bits are the first three numbers. `192.168.10` is the same in both addresses: same network.

With **/25**, you also have to look at the first bit of the last number:

| Address | First three numbers | Last number | Bit 25 |
| --- | --- | --- | --- |
| `192.168.10.20` | `192.168.10` | `00010100` | **0** |
| `192.168.10.200` | `192.168.10` | `11001000` | **1** |

They differ in a bit that counts: **different networks**. The addresses are the same as before; what changed is the prefix. That’s why Tomás can’t answer without it.

The **netmask** is another way of writing that information: a 32-bit number with ones in the network part and zeros in the machine part. /24 is `255.255.255.0` and /25 is `255.255.255.128`.

## A shortcut: where each network starts

Writing out the 32 bits is safe, but slow. There’s a shorter way. The bits left for the machine tell you how many addresses the network has: with /26, 32 − 26 = 6 bits are left, and $2^6 = 64$ addresses. So /26 networks start every 64: at `.0`, `.64`, `.128` and `.192`. `192.168.10.100/26` is on the network that goes from `.64` to `.127`.

A network is named by its first address, with the prefix: `192.168.10.64/26`.

If the prefix is less than 24, the cut falls in another number and the step is counted there. With `172.16.20.5/20`:

1. The first two numbers are 16 bits. Of the 20, 4 are left, and they come from the **third** number.
2. In that number, 8 − 4 = 4 bits are left for the machine: networks start every $2^4 = 16$, at 0, 16, 32…
3. 20 is between 16 and 31. The network is `172.16.16.0/20` and goes from `172.16.16.0` to `172.16.31.255`.

`172.16.20.5` and `172.16.29.8` are on the same network according to that prefix, even though the third number is different. Whether two addresses look alike at first sight decides nothing.

> **Source:** that an address has a network part and a machine part, the `/X` notation and the comparison using the mask, from §3.3.5, “Subnetting and Classless Addressing”, of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), by Larry Peterson and Bruce Davie. Link only: the text, the case and the calculations in this reading are our own.
