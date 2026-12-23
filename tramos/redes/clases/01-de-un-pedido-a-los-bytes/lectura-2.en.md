---
original: 14694a988947
---
# The header that says how long it is

## IPv4 isn’t always the same length

The Ethernet header is cut with a fixed size. The IPv4 one isn’t: it can carry **options** at the end, so it’s between 20 and 60 bytes long. How does the receiver know where it ends? The header says so in its first byte.

That byte holds two numbers, one in each digit. In the request frame it’s `45`:

- `4` is the version: IPv4.
- `5` is the **IHL** (*Internet Header Length*), the length of the header, but **counted in groups of 4 bytes**. 5 × 4 = 20 bytes.

With a single digit, the maximum is `f`: 15 × 4 = 60. The minimum is 5, without options, which is the most common.

These are the fields you’re going to use. The second column counts from the start of the IP header and the third, from the start of the frame:

| Field | In the IP header | In the frame | In the request |
| --- | --- | --- | --- |
| Version and IHL | 0 | 14 | `45`: IPv4, 20 bytes |
| Total length (*Length* in the book) | 2 and 3 | 16 and 17 | `0066`: 102 bytes |
| Protocol | 9 | 23 | `06`: TCP |
| Source address | 12 to 15 | 26 to 29 | `c000 020a`: 192.0.2.10 |
| Destination address | 16 to 19 | 30 to 33 | `c000 0250`: 192.0.2.80 |

The third column is the second plus 14. Protocol does the job the type did in Ethernet: it announces what follows. `06` is TCP and `11`, which in decimal is 17, is UDP.

## A solved case: up to the request’s data

We go on with the 116-byte frame from the previous reading.

1. **IPv4 starts at 14**, because Ethernet is 14 long. The first byte is `45`: IHL 5, that is, 20 bytes. 14 + 20 = **34**.
2. **TCP starts at 34**, because the protocol is `06`. TCP can also carry options and also says how long it is: it’s in the first digit of its byte 12, again in groups of 4 bytes. 34 + 12 = 46, and at 46 there’s `80`: 8 × 4 = 32 bytes. 34 + 32 = **66**.
3. **The data starts at 66.** Row `0x0040` begins at 64, so 66 is the third byte in that row: `47`. The first three, `47 45 54`, are the letters `GET`.

In this class, the only thing that matters about TCP is where it starts and where it ends. You don’t need the rest of its header.

UDP, the other transport protocol, is simpler: its header is **always 8 bytes long**.

| Header | How you justify where it ends |
| --- | --- |
| Ethernet | Fixed size: 14 |
| IPv4 | Field: IHL × 4 |
| TCP | Field: first digit of its byte 12 × 4 |
| UDP | Fixed size: 8 |

One condition: this holds if the packet travels whole. IPv4 can split a large one into fragments, and only the first carries the transport header. The frames in this class carry whole packets.

## To complete: frame 2

Fictional case. Another program on the counter asks about screws, this time with UDP. It was also built by the class program, and it’s 66 bytes long:

```text
0x0000:  0000 5e00 5350 0000 5e00 530a 0800 4600
0x0010:  0034 0066 4000 4011 20f4 c000 020a c000
0x0020:  0250 9404 0000 c4f4 c6d4 001c 23fa 7374
0x0030:  6f63 6b20 6465 2074 6f72 6e69 6c6c 6f73
0x0040:  3f0a
```

Complete the middle column and, above all, the one on the right:

| Part | Starts at | Why it ends where it ends |
| --- | --- | --- |
| Ethernet | 0 | Fixed size: 14 |
| IPv4 | 14 | … |
| UDP | … | … |
| Data | … | You’ll see it in the next reading |

It carries an IP option, so that you have to look at the IHL. In this class they show up on purpose far more than on an ordinary network: in 3 of the 9 frames and in at least one per round. On a network they’re hardly used, and that’s the risk: someone who gets used to adding 20 is right almost every time and, the day there’s an option, reads something else **without any warning**. The check asks you for those positions.

> **Source:** the IPv4 fields, that HLen counts groups of 4 bytes, that without options it’s 20 and that options are rarely used, from “Packet Format,” §3.3.2 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), which calls the IHL HLen; the numbers 6 and 17 and the fragments are there too. The field that says how long the TCP header is, from its [§5.2.2](https://book.systemsapproach.org/e2e/tcp.html) and from [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html), §3.1. UDP’s 8 bytes, from [RFC 768](https://www.rfc-editor.org/rfc/rfc768.html). All of it is in English and only linked. The frames, the tables and the calculations are our own.
