---
original: be00b57b3ed1
---
# Your diagnosis and what is missing

## Before and after (4 min)

Copy what you wrote about the diving school’s schedule before you touch it. Compare it with the end of this page.

- Before, I said that Noa… Today I would say…
- After the first change, I would look at… and would expect to see…
- If you didn’t change anything, say which other explanation you ruled out and with what.

## One round from your log (4 min)

Choose the flying club round you found hardest and paste:

- The exact message, from which machine, and from which one something else came out.
- The two causes, the test and what you expected with each **before** you ran it.
- What you changed, what came out and what was ruled out. If the message didn’t change, how you knew the request was getting further.

Mark each statement as **supported**, **contradicted** or **not enough evidence**.

## What you’re missing (5 min)

Use this table to go over what you got wrong in the review, the three checks and the final self-assessment. Each explanation also tells you which class to go back to.

| If you found this hard… | Go back to… |
| --- | --- |
| how many bytes fit, which header belongs to whom | 1, and 5 if it’s the maximum size |
| deciding whether two addresses are on the same network | 2; for IPv6, 6 |
| a physical address that isn’t the right one, or a question nobody answers | 3 |
| which way a packet goes out, or why it doesn’t come back | 4 |
| a notice, a TTL | 5 |
| what silence says and what a refusal says | 7 and 8 |
| the numbers in a RST, `CLOSE-WAIT` | 8 |
| speed, window, repeats | 9 |
| leases and renewal times | 10 |
| copies, TTL and “doesn’t exist” | 11 |
| `4xx` and `5xx` codes, `Host` | 12 |
| a rejected certificate, what can be read without keys | 13 |
| the order of the rules, `input` and `forward`, NAT | 14 |
| testing what must not get through | 15 |

- The class I’m going back to is… The exercise I’ll redo is… I’ll know I’ve got it if…
- From the rehearsal: my clearest sentence was… The weakest was… Now I’d say it like this…
- For the project, write “ready,” “missing” or “not yet”: the plan; DHCP and IPv6 advertisements; DNS and the page over HTTPS; the table and its tests; the scripts; the report.

The project, the practice and the oral are separate from this class. You validate them yourself too, without waiting for anyone.

## Verification report (2 min)

- I did on my own… I looked up…
- I ran the program with Python… If I didn’t run it, I compared with…
- I expected… I observed… I corrected… It’s still untested whether…
- If I got help, I asked for… I discarded… I checked what I accepted like this… Don’t include conversations or personal data.

## To compare after writing your own

Noa may be wrong. “The message stays the same” doesn’t prove the change wasn’t needed. It can be both things at once: the router was dropping the request **and** the server had no way to answer. By undoing the rule before changing the route, Noa never tested the two together. After the first change, the thing to look at was whether the request now went out of the router towards the server. If it did, the rule was needed, and what was missing was further along. What would prove Noa right is seeing that the request was already going out of the router before the rule was touched, and that with the route changed the server answers and the reply is lost somewhere else. Another test is also valid if you said what you expected with each cause.

The template and the criteria are our own.
