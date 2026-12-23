---
original: 4661cdf309db
---
# Solution: the co-op’s guide to its names

The wrong ones are **3**, **5** and **8**. The tests were run with `nombres.py`. The program applies the rules from the class, so it shows what the rules say, not what a real server does.

## The three wrong ones

**3. There is no notification.** The authoritative server doesn’t keep a list of who asked. The TTL exists precisely because no one notifies: it’s the time after which you have to consult the source again. What takes a while isn’t a message on its way, it’s copies expiring. **Evidence:** in the script from part 3, the office gets the new address only in its first query after its copy expires, and it’s the office that asks. **Smallest test:** `python3 nombres.py reloj redes/bicis.txt redes/bicis-dia.txt`. At 10:02:00 the office (`oficina`) answers `203.0.113.20` without asking anyone, a minute after the change. At 10:06:00, with the copy expired, it queries `ns-bicis` again. **What was needed:** asking yourself how the server would know whom to notify. There are notifications between the authoritative servers of the same zone, when one copies the data from another. To resolvers, there aren’t.

**5. The new TTL doesn’t reach the old copies.** Whoever asked just before stored the old address for 3600 seconds, not for 60. **Evidence:** the calculation in reading 2 uses the TTL the old record **had**. **Smallest test:** in a copy of `redes/bicis.txt`, give `turnos` a TTL of 3600. Write a script with three lines: at 16:59:59 `casa pregunta turnos.bicis.test A`; at 17:00:00 `cambia ns-bicis turnos.bicis.test 60 A 203.0.113.80`, and at 17:30:00 the same query. It gives `203.0.113.20`, with 1799 seconds to go. **What was needed:** following a copy stored before the change and not a new query.

**8. SERVFAIL isn’t about the name.** It says the resolver couldn’t get the answer. If the name were missing and `ns-bicis` answered, the member would get NXDOMAIN. **Evidence:** in faults A and B from part 2, `turnos` exists in the zone and the result is SERVFAIL. **Smallest test:** `python3 nombres.py resolver redes/falla-a.txt turnos.bicis.test A` gives SERVFAIL with the record in place, and `python3 nombres.py resolver redes/bicis.txt fichas.bicis.test A` gives NXDOMAIN with the name absent. It’s the opposite of what the guide says. **What was needed:** asking who spoke. The zone’s servers and the delegation have to be checked. The name may be missing as well, but this result doesn’t show it.

## The correct ones that look like them

- **1** is correct: `ns-raiz` gives the address of `ns-test`, and `ns-test` gives that of `ns-bicis`. They are the glue records.
- **2** is correct: it’s a referral. It resembles 8 because it too “didn’t answer what was asked”, but this answer says how to go on.
- **4** is correct: each resolver has its own copy and its own expiry. It’s what 3 tries to explain, without inventing a notification.
- **6** is correct and uses the same numbers as 5. The copies with 3600 expire at 16:30, before the change. Those stored just before 17:00 last 60 seconds. It also limits itself to resolvers that respect the TTL.
- **7** is correct: NODATA applies to the type that was asked for. The `A` record is still there.
- **9** is correct: the “no” lasts 120 seconds, the smaller of the SOA’s two numbers. If they tried 60 seconds earlier, they have up to 60 more. The “may” matters: another resolver doesn’t have that copy.

Shortcuts don’t work here: there’s a pair about the TTL with one correct and one wrong, but 3 and 8 have no partner, and the wrong ones aren’t the longest on the list.

> **Source:** the TTL as the time before asking again, from §3.2.1 of [RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html). Notifications between the authoritative servers of the same zone, from §3.2 of the [BIND manual](https://bind9.readthedocs.io/en/stable/chapter3.html). NXDOMAIN, NODATA and the SOA, from §§2 to 5 of [RFC 2308](https://www.rfc-editor.org/rfc/rfc2308.html). They are only linked. The case and the statements are our own.
