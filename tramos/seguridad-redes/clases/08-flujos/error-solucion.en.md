---
original: 64f3d4a819e2
---
# Solution: the butterfly house report

The wrong ones are **4**, **5** and **8**.

## The three wrong ones

**4. The start of a flow is the first packet the sensor saw, not the beginning of the connection.** **Evidence:** packet 7, at 13:20:03.200, already carries 80 bytes of data and has no `SYN`. Nor is there a `SYN` from that port anywhere in the capture. Zeek marks it `OTH`, which it uses when it didn’t see the opening. **Smallest test:** look in a capture that starts earlier for the `SYN` from `10.8.1.12:41830`. It should appear with an earlier time. **What it took:** looking at the flags of the first packet, instead of reading “start” as “it was opened”.

**5. No reply doesn’t mean it isn’t arriving.** **Evidence:** `clima` sends over UDP, which confirms nothing by itself. The eight packets passed by the sensor on their way to the visitor log, and a program that only receives readings may never answer. **Smallest test:** look on the visitor log for the 13:20 readings. If they’re there, they arrived. **What it took:** remembering that in TCP the return traffic is part of the conversation and in UDP it depends on the program.

**8. The cause isn’t in the lines.** **Evidence:** series 1 shows 24 attempts with nothing coming back, and that also happens if a filter drops the packets without notice. **Smallest test:** look on the visitor log itself at whether it was on at 13:40 and whether some program was serving port 8443. If it was on and serving, the statement falls, and you have to look in the filters. **What it took:** separating “I saw no reply” from “I know why there wasn’t one”.

## The ones that hold and look like them

- **1** uses the IP bytes and says so. It comes from adding packets 4, 6, 10, 12, 13, 16 and 18 for the outbound flow, and 5, 11, 14, 15 and 17 for the one coming back.
- **2** and **3** talk about different numbers of lines, and both are right. What changes is how the packets are spread out, not how many there are. Zeek also adds up to 30 and 6,820 bytes.
- **6** is correct: there are 24 source ports in each series.
- **7** looks like 8: both talk about attempts with no reply. 7 stays with what the lines show. 8 adds a cause.
- **9** is correct: whose the host is and whether someone asked for that task is somewhere else.
