---
original: a3cee791ec3d
---
# Correcting a time without erasing it (8 min)

**Fictional case.** At a planetarium, someone switched off the projector in the middle of a show. Two logs were left, from two machines:

```text
puerta   21:04:10  Delia leaves the hall
consola  21:02:30  the turno account switches off the projector
```

Read like that, Delia was inside when it went off. But each row carries the time of **its own** clock, and nobody said both were right. `puerta` is the door and `consola`, the console.

NIST’s guide to logs calls this *Inconsistent Timestamps*: each machine uses the time on its own clock, and if that is wrong, it is wrong in everything the machine records. With several machines, the order the times show can be the opposite of what happened.

## How wrong each clock is

To find out, you compare it with a reference clock that is known to be right. The planetarium ran the test: when the reference said 22:00:00, the door showed 22:03:20 and the console, 21:59:15.

| Clock | It showed | Seconds ahead |
| --- | --- | --- |
| puerta | 22:03:20 | 200 seconds: it is fast |
| consola | 21:59:15 | −45 seconds: it is slow |

The sum is always the same:

> **corrected time = marked time − how far ahead the clock is**

- **Door:** 21:04:10 minus 200 seconds is **21:00:50**.
- **Console:** 21:02:30 minus −45 seconds. Subtracting a negative number is adding: **21:03:15**.

The order has turned around. Delia left more than two minutes before the projector went off.

The most common mistake is the sign. To avoid it, say it in words: if the clock is **fast**, the thing happened **before** the time it shows.

## The original stays

The correction is written alongside, in another column. The marked time is not touched, for two reasons. It is what the log says, and someone has to be able to go back to that line. And the correction is your own sum: if a better comparison turns up tomorrow, it is done again from the original.

| Event | Marked | Corrected | Margin |
| --- | --- | --- | --- |
| P1, Delia leaves | 21:04:10 | 21:00:50 | ±4 |
| C1, the projector goes off | 21:02:30 | 21:03:15 | ±3 |

## Where the margin comes from

A clock is not always wrong by the same amount. In several comparisons that night, the door was between 196 and 204 seconds fast. You use the middle value, 200, and write down how far off it can be on each side: **±4 seconds**. P1 happened between 21:00:46 and 21:00:54.

The margin gathers everything that is not known about that time: the clock is not steady, the comparison is not perfect and the log only records whole seconds. Without a margin, 21:00:50 looks more exact than it is.

## Three things to look at before subtracting

- **The zone.** First, everything to UTC. A difference of exactly three hours is usually the zone, not the clock.
- **Since when that error holds.** If someone set the clock right at 21:30, what came before is corrected with one number and what came after, with another. It is like an account name, which holds between two dates. Careful: if the clock was fast, setting it right moves it back and it repeats some marks. A time from that stretch may be from before or after the adjustment; the arrival time helps you decide.
- **The arrival time.** It is set by the machine that gathers the logs, with its own clock. If that one is right and a line **arrived before the time it shows**, the clock that wrote it is fast.

> **Source:** adapted from “Inconsistent Timestamps”, §2.3.1, and from note 24 in §3.2, which suggests adding or subtracting time from what an out-of-sync clock recorded, in [SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf); why a time may not be accurate, from §4.2.3 of [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf). Both are from NIST, public domain in the United States. Changes: summary, translated from our Spanish text. The planetarium and the margin sum are our own.
