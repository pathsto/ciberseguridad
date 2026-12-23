---
original: 0cdd7b1271b6
---
# The notes on frame 9

Fictional case. Someone who’s starting to work with captures hands you their notes on a 60-byte frame, for you to review before adding them to a report. They’re tidy and sound confident. **Three of the nine are wrong.** The frame was built by the class program:

```text
0x0000:  0000 5e00 530a 0000 5e00 5350 0800 4700
0x0010:  0026 006d 4000 4011 1df9 c000 0250 c000
0x0020:  020a 9404 0000 0101 0101 c6de c54e 000a
0x0030:  7fe6 6f6b 0000 0000 0000 0000
```

For each note, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** (which bytes, at which position) and **the smallest test** that shows it: a short calculation or a comparison. For the correct ones, write what supports them.

> **Frame 9: notes**
>
> 1. The Ethernet header runs from 0 to 13, and the `0800` at 12 and 13 announces that there’s IPv4 inside.
> 2. `00:00:5e:00:53:0a`, the first Ethernet address in the frame, is that of the machine it’s delivered to.
> 3. The IPv4 header is 28 bytes long: its first byte is `47`, and the 7 counts groups of 4.
> 4. The packet was sent by `192.0.2.10`: its address, `c000 020a`, is at positions 30 to 33.
> 5. The protocol is `11`, which in decimal is 17: UDP. Its header runs from 42 to 49, because it’s always 8 long.
> 6. The total length is 38, counted after the IP header: the packet would go up to 80 and the capture is cut short.
> 7. The length UDP brings is at positions 46 and 47, which are bytes 4 and 5 of its header, and it’s 10.
> 8. The program sent 10 bytes of data: the letters “ok,” at 50 and 51, and eight zeros.
> 9. If the same message were sent without the 8 bytes of options the IP header carries, the packet would be shorter, but the frame would also be 60 long.

Whatever you don’t correct will stay in the report.
