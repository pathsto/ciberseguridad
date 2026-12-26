---
original: 8020712df9a2
---
# A match is not an explanation yet (9 min)

There are two papers that tempt you to close quickly: the list of suspicious addresses, which seems to say “guilty”, and the list of planned changes, which seems to say “innocent”. Both say less than that.

## An indicator expires

An **indicator of compromise** (IoC) is a trace associated with an attack: an address, a site name, a file. They are shared in lists, and each organization looks for them in its logs.

An IP address doesn’t belong to an attacker for ever. The attacker moves, the service they were using closes, someone cleans the machine. That’s why indicators come to an end. Some carry an expiry date from the start. After that date they are taken out of detection, so as not to raise alerts about something that has already changed.

At the bicycle workshop, which is a fictional case, the list says:

| id | address | use | from | expires | written on |
| --- | --- | --- | --- | --- | --- |
| L1 | 203.0.113.8 | exclusive | 2026-04-01 | 2026-05-01 | 2026-04-02 |
| L2 | 192.0.2.60 | shared | 2026-05-20 | 2026-07-20 | 2026-05-21 |
| L3 | 198.51.100.4 | exclusive | 2026-06-01 | 2026-07-01 | 2026-06-04 |

Dates start at 00:00 UTC. “Exclusive” means that only the attacker uses it, and “shared”, that many sites do. Three alerts from 3 June:

1. **`caja` connected to `203.0.113.8`.** L1 expired a month earlier. You write “nothing in force”. It doesn’t mean the address is good: it means the list no longer supports the suspicion. If there is another reason to look at it, you look at it for that reason.
2. **`caja` connected to `192.0.2.60`.** L2 is in force, and its use is “shared”: there are many sites at that address, and one of them did something bad. You write “flagged, but shared”. A visit to any of the other sites looks the same. Telling them apart takes another piece of data, such as the name that was looked up.
3. **`caja` connected to `198.51.100.4`.** L3 was written down on the 4th, a day **after** the alert. Does it count? Yes. The row says the address was being used for that from the 1st, and the alert is from the 3rd. What changes is the date you write next to it: it shows that on the 3rd nobody knew yet. Lists are compared again with old alerts for exactly this reason.

An address not being named on a list doesn’t clear it either. It only says that that list, on that day, didn’t have it.

## A planned change explains its own work

The workshop wrote down this change:

| id | machine | what | account | from | until | written on |
| --- | --- | --- | --- | --- | --- | --- |
| M1 | servidor | delete old backups | nilda | 2026-06-03T20:00:00Z | 2026-06-03T21:00:00Z | 2026-06-01 |

At 20:15 there is an alert: `nilda` deleted many files on `caja`. The account matches, the time matches and even the action matches. **The machine doesn’t.** M1 doesn’t explain it. Nilda may have got the wrong machine, and then there is something to fix.

The join compares the machine and the time. Finding a change means “something was planned there”. To say that **this** alert is **that** change, there are two more things to look at: the **account** and **what was done**.

The date it was written on weighs differently here than on the list of addresses. A change written down the next day may be true, but it wasn’t planned: it’s an explanation someone gave afterwards. You write it that way and check it.

## To complete

Another four alerts from the workshop, using this reading’s tables. The first one is solved. Complete the others on paper:

| Alert, from 3 June | Which row holds | What you can write |
| --- | --- | --- |
| 20:30, `nilda` deleted 60 files on `servidor` | M1 | There was a change planned there, with that account and that action. Still to check: that they were old backups |
| 20:40, `omar` created an account on `servidor` | … | … |
| 21:00:00, `nilda` deleted 5 files on `servidor` | … | … |
| 22:10, `caja` connected to `192.0.2.60` | … | … |

You’ll be able to compare at the start of the next reading.

> **Source:** why an indicator’s useful life ends, that some carry an expiry set from the start and that they are taken out of detection at the end, from §3.2.7 of [RFC 9424](https://www.rfc-editor.org/rfc/rfc9424.html#section-3.2.7); that an address shared with legitimate uses is a less precise sign and that context decides, from [§§5.2.2 and 5.2.3](https://www.rfc-editor.org/rfc/rfc9424.html#section-5.2.2); that a newly received indicator is compared with old logs, from [§4.1.6](https://www.rfc-editor.org/rfc/rfc9424.html#section-4.1.6). The RFC is only linked: what’s here is our own summary. The workshop, its list and the way of reading planned changes are this class’s own.
