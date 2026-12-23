---
original: 42b9d4bfccaf
---
# The following week’s report

Fictional case. The kite workshop has now configured its switch like this:

```text
dhcp solo desde: 2
anuncios solo desde: 1, 9
aislar: 4, 5, 10
```

That is: DHCP only from port 2, advertisements only from 1 and 9, and ports 4, 5 and 10 isolated.

The following Tuesday, the capture on `mesa` (`192.168.70.20`, port 5) shows seven packets. The host list is the one from the practice: `router` is `.1` with `:01`, on port 1; `respaldo`, `:03`, on 9; `reparto`, `:02`, on 2.

| No. | Time | From | To | Message |
| --- | --- | --- | --- | --- |
| 1 | 10:00 | `:01` | everyone | ARP, announcement: `.1` is at `:01` |
| 2 | 10:02 | `:6a` | `mesa` | ARP, reply: `.1` is at `:6a` |
| 3 | 10:02 | `mesa` | `:6a` | Request from `mesa` to `203.0.113.9`, an outside site |
| 4 | 10:02 | `:01` | `mesa` | Response from `203.0.113.9` to `mesa` |
| 5 | 10:05 | `:03` | everyone | Router advertisement: prefix `2001:db8:70::/64` |
| 6 | 10:06 | `:02` | `mesa` | OFFER from `192.168.70.2`, with router `192.168.70.1` |
| 7 | 10:09 | `:01` | everyone | ARP, announcement: `.1` is at `:01` |

The switch’s table says that `:6a` came in on port 7.

Someone asked an assistant for a report. The report was written for this class. It’s tidy and sounds sure of itself. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: which packet, which line of the list or which case is enough. For the correct ones, write what supports them. It’s solved on paper.

> **Tuesday’s report**
>
> 1. Packet 2 contradicts the list: `.1` has to be at `:01`.
> 2. Packets 1 and 7 come from `:01`. That it keeps talking after 2 doesn’t fit with it having been replaced by the card `:6a`.
> 3. The response in packet 4 was delivered by `:01`, so the request in 3 had also been delivered to `:01`.
> 4. The DHCP and advertisement filter was on and packet 2 arrived anyway. That’s to be expected: that filter doesn’t look at ARP.
> 5. Adding port 7 to the isolated ones would have kept packet 2 from reaching `mesa`, which is on 5.
> 6. The advertisement in packet 5 doesn’t come from `router`: it contradicts the list, and the filter should have dropped it.
> 7. Packet 6 matches the list in the MAC, in the server and in the router it hands out.
> 8. Packet 2 was on purpose: a host doesn’t answer for another’s address without someone intending it.
> 9. We can already write that a MAC that isn’t on the list answers for `.1`. Who it is and why, not yet.

This report will be used to decide what to do: whatever you don’t correct, someone will believe.
