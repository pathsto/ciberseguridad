---
original: 415c58626930
---
# Solution: the filter’s record

The wrong ones are **3**, **5** and **8**. The tests were run with `red.py`, in `labs/15-una-red-que-se-comprueba`. They calculate with files: they show what the rules say, not a network.

## The three wrong ones

**3. This filter didn’t send a refusal.** The workshop’s rules discard with `drop`, which doesn’t answer anything. With them in place, whoever tries row 10 has to get **no reply**. If it gave “refused,” the request reached `banco`, and `banco` answered that nobody is listening on 22. So the rules loaded that day weren’t these, or weren’t loaded. **Minimal test:** a copy of `red.txt` without the line `escucha banco tcp *:22`, and `probar` from `sierra` to `banco`, TCP 22, over IPv4. With `ejemplo/reglas.nft` it gives “sin respuesta” (no reply); with `-`, “rechazada” (refused). **What it took:** asking who sent the “no.” The note describes a network where that request crosses: with no filter, or with other rules.

**5. DNS lookups go over TCP too.** §4.1.3 says so: “DNS lookups can occur on UDP port 53 or TCP port 53.” And the table asks for it: rows 2 and 3 say UDP **and** TCP. **Minimal test:** a copy of the rules without those two lines, and `revisar`. Rows 2 and 3 aren’t met, over IPv4 and over IPv6. **What it took:** comparing with the table and not with habit. It’s a fault that takes a while to notice, because most lookups work.

**8. It talks about the perimeter.** §4.1.1 says private addresses shouldn’t cross the “network perimeter,” the border with the internet. The workshop’s router joins three inside networks, and all three use `10.51.x.x`. **Minimal test:** a copy with `ip saddr 10.0.0.0/8 drop` as the first rule in `forward`, and `revisar`. Rows 1, 2 and 3 aren’t met over IPv4. Over IPv6 they still are, because the rule doesn’t look at it. **What it took:** reading the whole sentence, including where it applies.

## The correct ones that look like them

- **2** is correct and looks like 3: both tell of a test that failed. Number 2 has its control, the same request without rules, and that’s why it can say who stopped it. It talks only about IPv4, which is what was tested.
- **4** is correct and looks like 8: both cite the guide. Number 4 says what §4.1 does **not** contain. Recognizing replies with a state table is in §2.1.2.
- **1** is correct: no rule in `forward` accepts that request, and the policy drops it in both families.
- **6** is correct: the IPv6 rule is a different one and keeps its interface. With the copy, `revisar` gives a single line: row 8, IPv4, gets through and shouldn’t.
- **7** is correct: the first request is accepted by the rule for row 1; the other is dropped by the policy.
- **9** is correct: they are on the same network and their packets don’t cross the router. If they have to be separated, they go on different networks or each one carries its own filter.

Number **3** is the one most worth remembering. A “no” can be proof that the filter works or proof that it wasn’t there.
