---
original: 6120101e7f7f
---
# Which ones first, and which one is accepted

To compare with your sheet: each person in the choir uses it, it reads one absence and it crosses the boundary between the person and the program. No rule is visible in the function. You still have to read `buscar`, and what the program does before each request.

## Putting them in order

With twelve requirements you don’t start at number one. The classic sum multiplies how likely the threat is by how much harm it does. It’s hard to put numbers on them, and it doesn’t say how much work the fix takes. For a small application it’s enough to compare three things:

1. **What happens if it fails.** How many people’s data is it? Can it be undone? Changed data is corrected from a copy. Data that has been seen can’t be hidden again.
2. **What it takes for it to fail.** Any account and one request? Or an office account and a lot of time?
3. **What else depends on this one.** If someone can sign in as another person, the other rules are looking at the wrong person.

**Fictional case, solved.** Three of the choir’s requirements that nobody has tested yet:

- **P.** A singer cannot see another person’s phone number.
- **Q.** Someone who has not signed in cannot try passwords without limit.
- **R.** A singer cannot request the same score a thousand times in a row.

One possible order is **Q, P, R**. Q goes first because someone else’s account opens everything that account can do, phone numbers included. P follows: one request is enough and there is no way back. R makes the site slow for a while. Putting P first can also be defended, if the argument is that Q takes time and P doesn’t. What is assessed is the reason, not the order.

## Responding to each threat

There are four responses:

| Response | What is done | In the choir |
| --- | --- | --- |
| **Mitigate** | Put something in place that holds it back | A limit on attempts when signing in |
| **Eliminate** | Remove what causes it | Delete the phone list if nobody uses it |
| **Transfer** | Have someone else answer for a part | Hire a service for signing in. The possible harm still exists |
| **Accept** | Leave it, knowingly | R, while only one choir uses the site |

Accepting isn’t forgetting. An accepted risk is written down with four pieces of information: **what could happen, to whom, why it isn’t being solved now and what would change the decision**. And it stays in the table. For R:

> Someone in the choir could request a score many times and slow the site down for everyone else. We accept it because there are forty of them, they know each other and closing that account stops it. We review it if we open the site to other choirs.

## To decide without help

**Fictional case.** A lab that develops film rolls has a site. Each client signs in and looks at their photos. Three rows were left in the threat model:

- **A.** Someone with an account could see another person’s photos by changing the number in the address.
- **B.** Staff could change the published opening hours without any note of who did it.
- **C.** Someone without an account could request the price page many times and make it slow.

Before the check, put them in order and justify it with the three questions. Then choose one to accept and write its four pieces of information.

## To take with you

- A requirement says who cannot do what, on which data and what you see when it is tried.
- A result is useful if, with the rule missing, you would see something else.
- You ask the program for the list of routes. The README may be incomplete.
- Accepting a risk is a written decision, with a reason and with something that would change it.

> **Source:** multiplying likelihood by harm and its limits, and the four responses, adapted from [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), sections “Threat Identification” and “Response and Mitigations”, by OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary in our own words. The three questions for ordering, the four pieces of information of an accepted risk and the cases are our own.
