---
original: a0695c23ebed
---
# Solution: the print shop’s notes, now with IPv6

The wrong ones are **3**, **6** and **7**. The tests with `red6.py` were run. What concerns Linux or a filter comes from the documentation and **was not run**.

## The three wrong ones

**3. The `%` names the sender’s own interface, not the other machine’s.** The plotter does have an `eth0` in the workshop, and that doesn’t matter: `r1` is the one sending, and its interface towards the workshop is `eth1`. With `%eth0`, `r1` asks at the counter. **Evidence:** the drawing in reading 2, and §6 of RFC 4007, which says that this value is only good inside each machine. **Smallest test:** `python3 red6.py probar redes/imprenta.txt r1 fe80::200:5eff:fe00:5330%eth0`. It says `nadie en el cable mostrador tiene fe80::200:5eff:fe00:5330` (nobody on the counter cable has it) and `NO LLEGA` (doesn’t arrive). With `%eth1`, `LLEGA` (arrives). **What was needed:** asking which machine the command is typed on before choosing the interface.

**6. An interface can have several global addresses.** `caja` alone has two: the stable one and the temporary one. Besides, the temporary one changes over the days. **Evidence:** the list of addresses from part 3. **Smallest test:** `python3 red6.py direcciones redes/imprenta.txt caja`, which shows two with the prefix `2001:db8:10::/64`. That’s enough to refute “they’re from two machines,” because it shows that they can be from one. It doesn’t prove that they are in that log: to know that you need another piece of data, such as the user or `r1`’s neighbor table at that moment. **What was needed:** noticing an IPv4 habit carried over without looking.

**7. Translating and filtering are two things.** The router can forward without translating and still have a rule that lets through the replies to what started inside and stops what starts outside. **Evidence:** reading 4 and §2.2 of RFC 4864: the protection credited to NAT comes from remembering which connections went out, and a filter gives that too. **Smallest test:** `red6.py` has no filters, so it can’t be shown here. You’d need a network of your own with such a rule on the router and two attempts: one that starts inside, which has to work, and one that starts outside, which mustn’t. **What was needed:** separating “it can be named” from “it’s let in.” The first sentence of the note is usually true; what doesn’t follow is the “so.”

## The correct ones that look like them

- **1** is correct: `python3 red6.py escribir 2001:db8:0:0:5::7` gives the note’s fixed form. It tells a valid address apart from the recommended form.
- **2 and 4** talk about link-local addresses, like 3, and both are right about what belongs to whom. In 2, `caja` built the address by itself. In 4, `r1` and `caja` share the counter: the next hop has to be a neighbor.
- **5** is correct and careful: it says what fails, the name, and what is left untested. With the address typed in, the same request works.
- **8** is correct and looks like 6: both read addresses in a log. The difference is that 8 asks you to compare before claiming.
- **9** is correct and looks like 7, because it talks about filters. It doesn’t say that IPv6 can’t be filtered: it says what can’t be cut.

Shortcuts don’t work here: the shortest note, 2, is right. And of the three that talk about link-local addresses, only one is wrong.
