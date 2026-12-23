---
original: e5cd0e285e6a
---
# The guide to installing another agent

Fictional case. The consortium is going to set up a second agent, `riego-sur`, and someone asked an assistant for a guide. The agent works like the one you completed in the lab: it verifies with the list, for the “order” use, and then looks at addressee, expiry and number. Orders are signed with ML-DSA, used as it comes in the library. The guide was written for this class. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a lab command and what you expect it to give. For the correct ones, write what supports them. You don’t need to run anything: writing the test is enough.

> **Guide for `riego-sur`**
>
> 1. If a program in between changes the spaces in the text, the signature doesn’t pass, even though the order says the same.
> 2. The same order always carries the same signature: to avoid carrying it out twice, save the signatures you’ve already seen.
> 3. Anyone can read the list of allowed keys, but whoever is able to change it can give orders.
> 4. An order can pass every check and be a bad order, because Irene picked the wrong gate.
> 5. Whoever copies Irene’s private key can give new orders, and the agent won’t notice the difference.
> 6. Whoever breaks into an agent can sign new orders in Irene’s name, because her key is there.
> 7. If Bruno leaves the consortium, it’s enough for him to return his private key: that way his orders stop passing.
> 8. A drill doesn’t work as an order, even if it has the same text and is signed with the same key.
> 9. When a signature doesn’t pass, the result doesn’t say whether the cause was a change in the text, another key or another use.

Whoever installs the agent will follow the guide to the letter: what you don’t correct, they’ll do.
