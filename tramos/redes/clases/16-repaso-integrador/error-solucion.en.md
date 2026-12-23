---
original: a94aec77305a
---
# Solution: the report on the videos

**3**, **5** and **7** don’t hold up.

## 3: the wait is 212 seconds

900 is the TTL the authoritative server hands out, the full value. The resolver has a copy that has already used up part of it, and at 10:00 it had **212 seconds** left. It expires at 10:03:32.

**Correct version:** “if nobody touches anything, the resolver asks again after 10:03:32 and hands out the new address.” The browser or the system on `sala` may have a copy of its own. That’s why after that time you check, you don’t assume.

**What believing it causes:** waiting eleven minutes too long, or touching the zone, which is fine. *If this was hard, go back to class 11.*

## 5: that’s another server’s certificate

The certificate that was rejected was presented by `10.144.50.7`, which now serves the photos. For that, it was issued correctly. When the client is forced to go to `10.144.50.9`, the page opens **and the certificate is checked**: the one for the videos exists and is good.

**Correct version:** “the certificate we see isn’t the one for the videos, because we reached the previous server.”

**What believing it causes:** requesting a certificate that isn’t needed. And if someone installs it on the previous server, the error goes away and people are left seeing the old page, or none. *If this was hard, go back to class 13.*

## 7: that question doesn’t go through the router

With `/21`, the network of `sala` goes from `10.144.32.0` to `10.144.39.255`. The resolver, `10.144.33.53`, is inside it. The request goes straight through the switch and no rule in `forward` sees it.

**Correct version:** “the question from `sala` to the resolver doesn’t cross the router.” Rule 2 isn’t superfluous: the resolver uses it to ask `10.144.60.53`, which is on another network. `sala` used it too when it asked that server directly.

**What believing it causes:** thinking that removing rule 2 cuts off that question, or looking there for the fault the day the resolver doesn’t answer. Notice that 7 contradicts 1. *If this was hard, go back to class 2 for the calculation and to class 14 for what `forward` sees.*

## The ones that are right

| # | What supports it | Class |
| --- | --- | --- |
| 1 | the `/21` calculation: both addresses between `10.144.32.0` and `10.144.39.255` | 2 |
| 2 | the resolver hands out `10.144.50.7`, and that’s where the browser connects | 11 |
| 4 | the authoritative server already answers `10.144.50.9` | 11 |
| 6 | the certificate travels after the connection is opened | 8 and 13 |
| 8 | 1408 of data + 8 of ICMP + 20 of IPv4 = 1436, and it answered | 5 |
| 9 | rule 3 requires it to come in on `sala`; what the server starts comes in on another interface, and the policy is `drop` | 14 |

Statement 8 says “gets through whole” because the `ping` carried DF: nobody could split it. It doesn’t say what the maximum size is or why 1409 fails. With this data the round-trip maximum is 1436, but you can’t tell in which of the two directions the limit is.

If you marked 9 because “replies come back,” look at the word **start**. Replies are let through by rule 1.

The case, the data and the report are our own.
