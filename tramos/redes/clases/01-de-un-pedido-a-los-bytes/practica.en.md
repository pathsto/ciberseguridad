---
original: 565c2a9a67db
---
# Mark the boundaries of a frame

**Help allowed: documentation** in parts 1 to 3: the class texts, the linked book and the `tcpdump` manual. It’s for looking up what a field measures, not for having a program give you the cuts. In part 4, **no help**: only your table of fields. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. The calculations are done by hand, on paper or in a text file; you can use an ordinary calculator to add and multiply.

The frames in this practice were built by a published program, `tramas.py`, with addresses reserved for examples. They weren’t captured on any network, and nothing you’re going to do captures traffic or opens connections.

You need a terminal with Bash and Python 3 only for part 3. The virtual machine from Architecture will do. If you don’t have one, that part comes with a printed round.

**If a count doesn’t add up, don’t force it.** Go back to the first boundary you can’t justify with a fixed size or with a field, and go on from there. First check whether you’re off by one position or forgot that a field counts in groups of 4 bytes.

## 1. Your table of fields (20 min)

1. **Before opening anything**, draw from memory the request frame as a strip divided into four parts, with the length of each one.
2. In [Computer Networks: A Systems Approach, §1.3.2](https://book.systemsapproach.org/foundation/architecture.html), read “Encapsulation,” in English. It uses two invented protocols, RRP and HHP. Write in your own words what the receiving program sees and what it doesn’t. Does your drawing match the order in the book?
3. In [§3.3.2, “Packet Format”](https://book.systemsapproach.org/internetworking/basic-ip.html), find the fields HLen and Length. What unit does each one count in? Which one includes the header?
4. Write your table of fields on a sheet, with five rows: Ethernet type, IHL, total length, protocol and the TCP field that says how long its header is. For each one: where you count from, at which position it is and in what unit.

If the book page doesn’t open, build the table in item 4 from readings 1 and 2 and note which questions were left unchecked.

**To pick up later:** keep the table. It’s the only thing you need for the rest.

## 2. Two frames by hand (35 min)

**Frame 5**, 105 bytes. The hardware store’s server answers a request from another conversation:

```text
0x0000:  0000 5e00 530a 0000 5e00 5350 0800 4500
0x0010:  005b 0069 4000 4006 b5d9 c000 0250 c000
0x0020:  020a 0050 c489 0000 1388 0000 041a 5018
0x0030:  01f6 7cba 0000 4854 5450 2f31 2e31 2032
0x0040:  3030 204f 4b0d 0a43 6f6e 7465 6e74 2d4c
0x0050:  656e 6774 683a 2031 320d 0a0d 0a74 6f72
0x0060:  6e69 6c6c 6f20 3130 0a
```

**Frame 6**, 60 bytes:

```text
0x0000:  0000 5e00 530a 0000 5e00 5350 0800 4600
0x0010:  0025 006a 4000 4011 20ff c000 0250 c000
0x0020:  020a 9404 0000 c6d4 c4f4 000d d72d 6861
0x0030:  7920 3700 0000 0000 0000 0000
```

1. **Predict first.** From the length of each frame alone, which one can have padding and which can’t? Why can’t you state that the 60-byte one has it?
2. For each frame, make a table with one row per part (Ethernet, IP, transport, data, padding) and four columns: where it starts, how long it is, **what justifies it** and the bytes you relied on, with their position.
3. Add up the parts. The total has to be the length of the frame.
4. Turn the first four bytes of data of each one into text. The letters `a` to `o` go from `61` to `6f`, and `p` to `z`, from `70` to `7a`. Capitals, the same, from `41` and from `50`. The digits 0 to 9 go from `30` to `39`, `20` is a space and `0d 0a`, a line ending. Does what you read make sense? What would you see if you were off by one byte?
5. Compare with what `tcpdump` read, in **listing A**, at the end of the practice. In frame 6, the word `length` appears three times, with three different numbers. Explain what each one measures and which subtraction takes you from one to the next. Then find the same three in frame 5.

**To pick up later:** keep the two tables and the explanation of the three `length`s.

## 3. A new round (30 min)

Each round has four different frames, in a different order.

1. If you don’t have the material yet, download it with `git clone https://github.com/pathsto/ciberseguridad.git`. From the `ciberseguridad` folder:

   ```sh
   cd tramos/redes/labs/01-bytes-que-viajan
   bash preparar.sh
   ```

2. Open `trabajo/tramas.txt`. Mark by hand the boundaries of each frame, with their justification on your sheet. Don’t open `tramas.py`: the calculation is already done inside.
3. Fill in `trabajo/respuestas.txt`: six numbers per frame, which are the five lengths and the position of the first byte of data.
4. **Before checking**, write down which frame you have the most doubts about and why. Then run `bash check.sh`. It says which length doesn’t match, but not what the right one is. Its messages are in Spanish: `no coincide` means it doesn’t match.
5. If something doesn’t match, first find **what you assumed** and write it down. Only then correct it.

The checker looks only at the numbers. It doesn’t know whether you justified each boundary: that’s for you to review.

**If something fails.** If `preparar.sh` says that `trabajo` already exists, you have a round in progress: go on with that one or rename the folder. If it says it can’t find `python3`, use the printed round.

**Without Python:** do the printed round in **listing B**, with the same six columns. The lengths are in the solution: don’t open it before saving your result.

**To pick up later:** keep `respuestas.txt` and the list of what you assumed wrongly.

## 4. Iván’s report (30 min)

No help and on paper: you can use your table of fields and nothing else. Fictional case.

In Nora’s medical office there’s a screen that shows the appointments and a device that measures the level of a water tank. Both send messages to a server in the office. Iván went over a capture made on that server, chose two 60-byte frames and wrote:

> **Frame 7.** The screen sends an unencrypted password along with each appointment: at the end of the message you can read “clave=olm” (*clave* is password). It’s a flaw in the screen’s program. They have to be asked to take it out of the message, and that solves it.
>
> **Frame 8.** The device sends “nivel 4” (level 4). What follows is padding, because it’s all zeros: whoever writes the server’s program can ignore it.

```text
Frame 7
0x0000:  0000 5e00 5350 0000 5e00 530a 0800 4500
0x0010:  0024 006b 4000 4011 b603 c000 020a c000
0x0020:  0250 c54e c6de 0010 6809 7475 726e 6f20
0x0030:  3138 2063 6c61 7665 3d6f 6c6d

Frame 8
0x0000:  0000 5e00 5350 0000 5e00 530a 0800 4500
0x0010:  002e 006c 4000 4011 b5f8 c000 020a c000
0x0020:  0250 c54f c6df 001a 6a40 6e69 7665 6c20
0x0030:  3400 0000 0000 0000 0000 0000
```

In the example, both devices go out with the same source addresses, IP and Ethernet: take it as a simplification. Hand in:

- the lengths of both frames, with the reason for each boundary;
- a verdict on each paragraph: what the evidence supports, what it doesn’t and what was explained wrongly;
- what you’d do now in each case, and what isn’t enough to do;
- what you can’t know from these two frames, and what you’d look at to find out.

**To pick up later:** keep your verdict before opening the solution.

## Listings

**Listing A.** Real output from `tcpdump` 4.99.1, run with `tcpdump -nn -t -e -v -r captura.pcap` on the file that `tramas.py` built. Frames 5 and 6 are there. If you have `tcpdump`, you can repeat it with `clase/captura.pcap`, in the lab folder.

```text
00:00:5e:00:53:50 > 00:00:5e:00:53:0a, ethertype IPv4 (0x0800), length 105: (tos 0x0, ttl 64, id 105, offset 0, flags [DF], proto TCP (6), length 91)
    192.0.2.80.80 > 192.0.2.10.50313: Flags [P.], cksum 0x7cba (correct), seq 5000:5051, ack 1050, win 502, length 51: HTTP, length: 51
    HTTP/1.1 200 OK
    Content-Length: 12

    tornillo 10
00:00:5e:00:53:50 > 00:00:5e:00:53:0a, ethertype IPv4 (0x0800), length 60: (tos 0x0, ttl 64, id 106, offset 0, flags [DF], proto UDP (17), length 37, options (RA))
    192.0.2.80.50900 > 192.0.2.10.50420: UDP, length 5
```

**Listing B.** Printed round, for anyone who can’t run Python. It’s the one `bash preparar.sh 1` builds.

```text
Frame 1, 67 bytes
0x0000:  0000 5e00 530a 0000 5e00 5350 0800 4600
0x0010:  0035 2f6e 4000 4011 f1ea c000 0250 c000
0x0020:  020a 9404 0000 dd68 d244 001d 0395 636c
0x0030:  6176 6f20 6361 626c 6520 6361 626c 6520
0x0040:  3437 0a

Frame 2, 60 bytes
0x0000:  0000 5e00 530a 0000 5e00 5350 0800 4500
0x0010:  001e 7eac 4000 4011 37c8 c000 0250 c000
0x0020:  020a feaa e5bc 000a 22a2 7475 0000 0000
0x0030:  0000 0000 0000 0000 0000 0000

Frame 3, 60 bytes
0x0000:  0000 5e00 530a 0000 5e00 5350 0800 4500
0x0010:  0028 241a 4000 4006 925b c000 0250 c000
0x0020:  020a 0050 f517 0000 1388 0000 041a 5010
0x0030:  01f6 1c7a 0000 0000 0000 0000

Frame 4, 97 bytes
0x0000:  0000 5e00 5350 0000 5e00 530a 0800 4500
0x0010:  0053 ce31 4000 4006 e818 c000 020a c000
0x0020:  0250 c02b 0050 0000 03e8 0000 1388 5018
0x0030:  01f6 dc78 0000 4745 5420 2f66 6f63 6f2e
0x0040:  7478 7420 4854 5450 2f31 2e31 0d0a 486f
0x0050:  7374 3a20 666f 636f 2e74 6573 740d 0a0d
0x0060:  0a
```

> **Source:** the readings in part 1 are from [Computer Networks: A Systems Approach](https://book.systemsapproach.org/), by Larry Peterson and Bruce Davie, and the `tcpdump` options, from its [manual](https://www.tcpdump.org/manpages/tcpdump.1.html); both in English and only as a link. The instructions, the frames and the cases are our own.
