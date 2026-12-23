---
original: d3497b253fa6
---
# Where the data ends

## A 3-byte message in a 60-byte frame

The headers say where the data **starts**. What’s missing is where it **ends**, and the easy answer, “at the end of the frame,” is sometimes false.

Ethernet asks for a minimum: after its header there have to be at least 46 bytes. If the packet is shorter, the sending machine adds bytes until it gets there: its network card does it, or the driver, which is the system program that handles the card. That’s **padding**. The program that wrote the message plays no part. 14 + 46 = 60, so in a capture without the 4 control bytes the shortest frame a machine receives is usually 60 long.

Fictional case. The server answers “si” (yes) and a line ending: 3 bytes. Frame 3, built with the class program:

```text
0x0000:  0000 5e00 530a 0000 5e00 5350 0800 4500
0x0010:  001f 0067 4000 4011 b60c c000 0250 c000
0x0020:  020a c6d4 c4f4 000b 724a 7369 0a00 0000
0x0030:  0000 0000 0000 0000 0000 0000
```

How do you know that the zeros at the end aren’t part of the message? Not because they’re zeros. IPv4’s **total length** says so, at positions 16 and 17: `001f`, 31 bytes. It counts **the whole packet, IP header included**, and doesn’t count the padding.

- The packet starts at 14 and is 31 long: 14 + 31 = 45. What’s from 45 on no longer belongs to IP.
- 60 − 45 = 15 bytes of padding.
- Data: 31 − 20 of IP − 8 of UDP = 3 bytes, at positions 42, 43 and 44: `73 69 0a`.

The parts have to add up to the frame: 14 + 20 + 8 + 3 + 15 = 60. That’s a good test that no byte was lost, but not that the cuts are right: 14 + 20 + 8 + 18 also gives 60.

UDP also brings its own length field, in its bytes 4 and 5, which counts its header and the data: `000b`, 11 = 8 + 3. It matches. TCP **doesn’t have** that field: there, all you have is the subtraction from the total length.

## The value of the bytes doesn’t decide

It’s tempting to look for a visible sign: zeros, padding; letters, message. It fails both ways.

- **A message can end in zeros.** The data belongs to the program, and it can send whatever bytes it wants.
- **Padding may not be zeros.** The standard for IP over Ethernet asks for zeros, but in 2003 a flaw was published in several network card drivers: they didn’t pad with zeros, and pieces of earlier packets or of kernel memory could travel in short frames. It was recorded as CVE-2003-0001.

That’s why padding matters in security, and for two different reasons. Attributing to a program something that’s in the padding is a reading mistake. But those bytes **really did travel**: if there’s something there that shouldn’t have gone out, it went out. To detect it, you look for frames with non-zero bytes after the end of the packet. It’s prevented on the sending machine: whatever adds the padding has to write zeros. If it doesn’t, you update the driver or the system. Changing the program that wrote the message doesn’t fix it.

## Two cases where the count doesn’t add up

- **The frame is less than 60 long and has no padding.** It usually happens when the capture was made on the same machine that sent it: `tcpdump` copies the frame before the padding is added. Nothing is missing from the packet.
- **The packet says it’s longer than what’s there.** If 14 + the total length goes past the end, bytes are missing: for example, because the capture was requested with a maximum per frame. You can’t guess what’s missing.

In both, the total length shows whether the packet is whole. You have to look for the cause elsewhere: where and how the capture was made, or whether the field is wrong.

## To decide without help

Fictional case. This is frame 4, 60 bytes long, from another conversation of the same server. Someone writes down: “TCP sent 6 empty bytes.”

```text
0x0000:  0000 5e00 530a 0000 5e00 5350 0800 4500
0x0010:  0028 0068 4000 4006 b60d c000 0250 c000
0x0020:  020a 0050 c48a 0000 1388 0000 041a 5010
0x0030:  01f6 4d07 0000 0000 0000 0000
```

Before the check, work out the five lengths (Ethernet, IP, TCP, data and padding) and write whether the note is correct. The reading doesn’t solve it.

## To take with you

- Each layer puts its header in front, and each header announces what comes next.
- Each boundary is justified with a fixed size or with a length field. Ethernet and UDP, fixed; IPv4 and TCP, a field counted in groups of 4 bytes.
- The data ends where IPv4’s total length says, which includes its header, and not where the frame ends.
- What’s left over is padding, whether it’s zeros or not. And if bytes are missing, you say they’re missing.

> **Source:** the 46-byte minimum, from §2.6.2 of [Computer Networks: A Systems Approach](https://book.systemsapproach.org/direct/ethernet.html); the total length, from its [§3.3.2](https://book.systemsapproach.org/internetworking/basic-ip.html), by Larry Peterson and Bruce Davie. UDP’s length, from [RFC 768](https://www.rfc-editor.org/rfc/rfc768.html). That padding is zeros and isn’t part of the total length, from [RFC 894](https://www.rfc-editor.org/rfc/rfc894.html). That the sending machine does the padding, from the same §2.6.2, and that it’s usually the card, from the Ask Wireshark answer cited below. The 2003 flaw, from the [CVE-2003-0001](https://nvd.nist.gov/vuln/detail/CVE-2003-0001) entry in NIST’s database. Why a frame of your own can look shorter, from an answer on [Ask Wireshark](https://ask.wireshark.org/question/11194/tcp-ack-shows-only-54-bytes-in-wireshark/), which comes from the community and isn’t official documentation; the maximum per frame, from the `-s` option in [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html). All of it is in English and only linked. The cases and the frames are our own.
