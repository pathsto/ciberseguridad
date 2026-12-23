---
original: 46d9db8354b1
---
# A reference solution

The lengths come from the bytes, and the program that built the frames checked them too. If one of yours doesn’t match, look for the first boundary that’s different: the ones that follow usually carry that mistake along.

## 1. Your table of fields

| Field | Where you count from | Position | Unit |
| --- | --- | --- | --- |
| Type | The frame | 12 and 13 | It’s a code, not a length |
| IHL | The IP header | 0, second digit | Groups of 4 bytes |
| Total length | The IP header | 2 and 3 | Bytes, header included |
| Protocol | The IP header | 9 | It’s a code, not a length |
| Length of the TCP header | The TCP header | 12, first digit | Groups of 4 bytes |

In the book, the receiving program sees **exactly** the message that was sent and none of the headers. HLen counts in 32-bit units, which are 4 bytes, and Length counts bytes and includes the header.

## 2. Two frames by hand

**The prediction.** The 105-byte one has no padding: it’s already over the minimum of 60. The 60-byte one may have it, but it may also carry a packet of exactly 46 bytes. You have to look at the total length.

**Frame 5:**

| Part | Starts | Length | Justification | Bytes |
| --- | --- | --- | --- | --- |
| Ethernet | 0 | 14 | Fixed size; the type announces IPv4 | `0800` at 12 and 13 |
| IPv4 | 14 | 20 | IHL 5 × 4; the protocol announces TCP | `45` at 14, `06` at 23 |
| TCP | 34 | 20 | Its byte 12: 5 × 4 | `50` at 46 |
| Data | 54 | 51 | 91 − 20 − 20 | `005b` at 16 and 17 |
| Padding | — | 0 | 14 + 91 = 105, the length of the frame | — |

The data starts with `48 54 54 50`: `HTTP`. Here TCP is 20 long, and in the request frame it was 32: that’s why you read the field.

**Frame 6:**

| Part | Starts | Length | Justification | Bytes |
| --- | --- | --- | --- | --- |
| Ethernet | 0 | 14 | Fixed size; the type announces IPv4 | `0800` at 12 and 13 |
| IPv4 | 14 | 24 | IHL 6 × 4; the protocol announces UDP | `46` at 14, `11` at 23 |
| UDP | 38 | 8 | Fixed size | — |
| Data | 46 | 5 | 37 − 24 − 8 | `0025` at 16 and 17 |
| Padding | 51 | 9 | 14 + 37 = 51, and the frame goes up to 60 | — |

The first four bytes of data are `68 61 79 20`: “hay” (there are) and a space; the fifth is `37`, a 7. If you were off by one byte forwards, you read “ay 7”: that looks like text too. That something is readable doesn’t prove the cut. UDP’s length, `000d`, is 13 = 8 + 5, and confirms the count by another route.

**The three `length`s.** In frame 6 they say 60, 37 and 5. The first is the frame, the second, the IP packet with its header, and the third, the UDP data. From 60 to 37 you subtract 14 of Ethernet and 9 of padding. From 37 to 5, 24 of IP and 8 of UDP. In frame 5 they say 105, 91 and 51: 14 of Ethernet and 0 of padding; then, 20 and 20. (In that frame there’s a fourth, at the end of the line: it repeats the data, seen as HTTP. And `Content-Length` is text the server wrote.) `tcpdump` doesn’t write “padding” anywhere: it shows up in the difference.

## 3. A new round

Your round is picked at random from thousands, so its result isn’t here: the test is `check.sh`. These are the lengths for the **printed round**:

| Frame | Ethernet | IP | Transport | Data | Padding | First data byte |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 14 | 24 | 8 (UDP) | 21 | 0 | 46 |
| 2 | 14 | 20 | 8 (UDP) | 2 | 16 | 42 |
| 3 | 14 | 20 | 20 (TCP) | 0 | 6 | — |
| 4 | 14 | 20 | 20 (TCP) | 43 | 0 | 54 |

If something doesn’t match, check these four assumptions first: that IPv4 is 20 long, that TCP is as long as in the example, that the data goes up to the end and that zeros are padding. In every round there’s at least one frame where IPv4 isn’t 20 long and at least one with padding.

## 4. Iván’s report

| Frame | Ethernet | IP | UDP | Data | Padding | First data byte |
| --- | --- | --- | --- | --- | --- | --- |
| 7 | 14 | 20 | 8 | 8 | 10 | 42 |
| 8 | 14 | 20 | 8 | 18 | 0 | 42 |

**Frame 7.** The total length is `0024`, 36. The packet ends at 14 + 36 = 50, and UDP’s length, `0010`, is 16 = 8 + 8. The message is “turno 18” (appointment 18) and nothing else. “ clave=olm” is from 50 on: it’s **padding**.

- What the evidence supports: those bytes really went out in the frame. If that password exists, whoever saw that frame could read it, and it also stayed in the capture.
- What it doesn’t support: that the screen’s program sent it. It’s outside the packet, so changing the message fixes nothing.
- What was explained wrongly: where the flaw is. Padding isn’t added by the program but by the network card or its driver, and it should be zeros. It looks like the 2003 flaw the reading tells about, but looking like it doesn’t prove it’s the same one.
- What I’d do: treat the password as exposed and change it; update the screen’s system or network driver, and capture several short frames again on the server, while the screen also sends long messages. A single all-zero padding doesn’t prove the fix; a non-zero one proves the flaw is still there. Asking for a change in the program isn’t enough, and neither is changing the password: the new one could show up just the same.

**Frame 8.** The total length is `002e`, 46, and 14 + 46 = 60. **There’s no padding.** The data is 18 bytes: “nivel 4” and eleven zeros. UDP’s length, `001a`, is 26 = 8 + 18.

- What it supports: the message starts with “nivel 4.”
- What it doesn’t: that the zeros are padding. Iván looked at their value and not at the length.
- What I’d do: ask or look in the device’s documentation for what those eleven bytes mean, before ignoring them. They could be other measurements that are 0 today.

**What can’t be known.** Where the text in the padding came from, whether it’s a real password or whether it’s complete: it’s cut off at 59. Nor what added the padding: the driver, the card or another piece along the way. And, for frame 8, what the zeros mean. For the padding, more short frames from the screen: if it repeats pieces of its other messages, the leftovers explanation gets stronger; a change alone doesn’t prove it. For the zeros, frames from another moment: if those bytes change, they carry some data; if they stay at zero, you need the documentation.

The two frames mislead in the same way: in one, letters that aren’t message; in the other, zeros that are. What decides is the total length, in both.
