---
original: 75e4c9f6e6da
---
# Four ways to alert less (8 min)

Tuning a rule means changing it, or changing when it alerts, so that the queue is more useful. The NIST guide warns that, in most cases, reducing one kind of error increases the other. The four changes in this class only remove alerts: none of them can discover a problem the rule already wasn’t seeing.

## A worked case

**Fictional case.** One morning at the sled workshop, with the port 8080 rule. `monitor` checks the boiler every hour and is allowed to. Nobody else should open that console.

| n | time | host | destination | case |
| --- | --- | --- | --- | --- |
| 1 | 08:00 | `monitor` | caldera:8080 | |
| 2 | 08:20 | `oficina` | menu:8080 | |
| 3 | 08:45 | `oficina` | caldera:8080 | X1 |
| 4 | 09:00 | `monitor` | caldera:8080 | |
| 5 | 09:05 | `pintura` | menu:8080 | |
| 6 | 10:00 | `monitor` | caldera:8080 | |
| 7 | 10:10 | `pintura` | caldera:8080 | X2 |
| 8 | 10:12 | `pintura` | caldera:8080 | X2 |

`caldera` is the boiler; `oficina` and `pintura` are the hosts in the office and the paint room. There’s a third problem, X3, found in the boiler’s log: someone got in through port 8443, and the rule doesn’t look at that port.

| Change | What is silenced | Useful | Useless | Missed |
| --- | --- | --- | --- | --- |
| None | | 3 | 5 | 1: X3 |
| **More precise:** only if the destination is `caldera` | 2 and 5 | 3 | 3 | 1: X3 |
| **One alert per host per hour** | 3 and 8 | 1 | 5 | 2: X1 and X3 |
| **An exception for** `monitor` | ____ | ____ | ____ | ____ |
| **Turning it off** | everything | 0 | 0 | 3 |

Complete the missing row before going on. You’ll use it in the check.

The limit is counted like this: after an alert, that host stays silent for 60 minutes; at exactly 60 it can alert again. `oficina` raised number 2, which was noise, and that’s why number 3, which was X1, was silenced. **The limit looks at the host and the time, not the content:** it lets the first one through, and the first one may be the one that doesn’t matter. Number 8, on the other hand, repeated the problem in number 7: an alert was lost, not a case.

## What each one removes

- **More precise** takes out alerts where the rule was wrong. It doesn’t touch what’s allowed. And it has a cost: the more specific the thing you look for, the easier it is for a change to leave it out. If the boiler moves to another server tomorrow, the rule stops seeing it.
- **Limiting** takes out repetitions. With noise that’s spread out, like `monitor`’s, it takes out nothing.
- **An exception** takes out what’s allowed, and also everything else that host does.
- **Turning it off** takes out everything. It makes sense when nobody is going to do anything with that alert or when something else already watches the same thing.

## How they’re written in Suricata

Suricata is a free IDS. The changes that don’t touch the rule go in a separate file, `threshold.config`. These lines are for reading; they aren’t run in this class:

```text
threshold gen_id 1, sig_id 1000020, type limit, track by_src, count 1, seconds 3600
suppress gen_id 1, sig_id 1000020, track by_src, ip 10.7.1.5
suppress gen_id 1, sig_id 1000020
```

- `sig_id` is the rule’s number, and `gen_id`, the group it comes from. It’s normally 1.
- The first one limits: `type limit`, at most `count` alerts every `seconds` seconds, counted by source address (`track by_src`).
- The second one makes an exception for an address. It has nowhere to say “only towards this destination”: it silences the rule for everything `10.7.1.5` does.
- The third names nobody, so the rule never alerts.

To make it more precise, on the other hand, you edit the rule.

> **Reference only:** Suricata 7.0.10, [Thresholding Keywords](https://docs.suricata.io/en/suricata-7.0.10/rules/thresholding.html) and [Global-Thresholds](https://docs.suricata.io/en/suricata-7.0.10/configuration/global-thresholds.html); [NIST SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), §§2.2 and 3.2.3; and [RFC 9424](https://www.rfc-editor.org/rfc/rfc9424.html#section-5.2.1), §5.2.1, on what’s specific and what’s fragile. All in English. Paraphrased; the case is our own.
