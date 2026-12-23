---
original: a95cdfbd2e4e
---
# How far to trust a record

## A packet that arrives before it leaves

The place is well chosen and the record is saved. What’s left is knowing whether the time is right and whether anything is missing.

Fictional case. At the hat shop, the same packet was written down twice:

```text
en mostrador         09:31:50.000Z   SYN   10.3.1.11:40100 > 198.51.100.7:443
router, antes NAT    09:30:05.000Z   SYN   10.3.1.11:40100 > 198.51.100.7:443
```

The first line was written on `mostrador`; the second, on the router, before NAT. According to those times, the router received it 1 minute and 45 seconds **before** `mostrador` sent it. That can’t be: one of the two clocks is wrong.

The two entries tell you how far apart the clocks are, not which one is right. For that you need a **reference**. The router gets its time from servers over **NTP** (Network Time Protocol), the protocol a host uses to set its clock over the network. `mostrador` doesn’t. So the wrong one is `mostrador`, which runs 105 seconds **ahead**. You have to **subtract** 105 from all its times.

Two precautions:

- **Use the same packet**, not two similar ones. Addresses, ports, flags and size have to match.
- **A clock that’s wrong can keep drifting.** Today’s difference is no good for correcting a record from a month ago. You measure it close to the moment that matters, and preferably with two packets.

The fix is for every host to get its time from the same reference. Correcting by hand is for what’s already been saved.

## The time zone isn’t the clock

The `Z` at the end means **UTC**, the reference time, the same all over the world. A record can also carry local time with its offset:

| Written | In UTC |
| --- | --- |
| `2026-11-18T09:30:05Z` | 09:30:05 |
| `2026-11-18T06:30:05-03:00` | 09:30:05: local time is three hours behind, so you **add** three |
| `2026-11-18 06:30:05` | Unknown, until you find out which zone the writer was in |

To build a timeline you convert everything to UTC and only then put it in order. If it crosses midnight, the day changes too: 22:00 on the 18th in Argentina is 01:00 on the 19th in UTC.

They’re two different problems. The **zone** is a way of writing the time, and you convert it. The **wrong clock** is a time measured badly, and you correct it with a reference. A record can have both.

## What the sensor saw go by and didn’t save

If more packets arrive than the sensor manages to process, some get lost. `tcpdump`, the program that captures traffic, shows three counters when it finishes. These are made up:

```text
940 packets captured
1000 packets received by filter
60 packets dropped by kernel
```

The last line is the one to look for: 60 packets were dropped for lack of room in the memory where they wait. The capture has 940 and is missing at least those. The manual makes clear that the meaning of the second line changes depending on the system.

A **0** is good news with limits. The manual says that, if the system doesn’t report the figure, a 0 also appears. And the counter knows nothing about what never reached the sensor: what an overloaded spanning port didn’t copy, or what takes another path.

There’s another clue, inside the capture. If you see a host acknowledge data that the capture doesn’t show, that data went by and the sensor didn’t save it. Zeek, a program that analyses traffic, estimates how much it’s losing this way.

## Four reasons for not seeing something

You look for a packet and it isn’t there. Before writing “it didn’t happen”, rule out:

1. **It doesn’t pass through that place.** Look at the network diagram.
2. **It passes and can’t be read.** It goes inside a tunnel or with another address.
3. **It passed and got lost.** Look at the counter, and at another capture.
4. **It’s at another time.** Look at the clock and the zone.

Only if none of them explains the gap does “it didn’t pass through here in that period” become a sentence that holds.

## To decide without help

Fictional case. A stained-glass workshop has a sensor on its router, on the inside, with its time from NTP and the counter at 0. The log of the `horno`, the kiln, with no zone, says that someone changed the temperature at 21:40. The sensor shows no connection to `horno` at 21:40. The `horno` and the workshop’s three computers are on the same subnet. “It was done from the kiln’s own panel: nobody came in over the network,” someone says.

Before the check, write which two reasons on the list are still standing, and what you’d look at to rule out each one. The reading doesn’t solve it.

## To take with you

- A sensor shows what passes through its place and can be read there. The rest gets written down as a blind spot.
- The second sensor is chosen for the questions it adds.
- You keep the smallest record that answers, for a set time, with a purpose and with someone who reads it.
- Before saying “it didn’t happen”, check place, tunnel or NAT, losses and time.

> **Source:** the `Z`, the offset from local time and the problem with a time that has no zone, from §§4.2 to 4.4 of [RFC 3339](https://www.rfc-editor.org/rfc/rfc3339.html). The three counters, from [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html). How Zeek estimates what it loses, from [capture_loss.log](https://docs.zeek.org/en/master/reference/logs/capture-loss-and-reporter.html), by the Zeek Project. All three are only linked. That the spanning port may not copy everything, from §4.2.2 of [SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), by NIST, in the public domain in the United States. Getting the time from an accurate source and logging in UTC, from step C of [Introduction to logging for security purposes](https://www.ncsc.gov.uk/guidance/introduction-logging-security-purposes), by the NCSC, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: paraphrase. The cases and the list of reasons are our own.
