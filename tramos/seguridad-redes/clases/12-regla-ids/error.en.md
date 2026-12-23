---
original: 939f7c147d3c
---
# The handover note

Fictional case. At the accordion factory, whoever tested the rules left this note for the next shift. It talks about the eight captures and rules A, B and C from your practice. It’s tidy and sounds confident. **Three of the nine statements are wrong:** the evidence contradicts them or isn’t enough to support them.

For each statement, decide whether it holds. For each one you mark as wrong, write **the evidence that refutes it** (a capture, a line or a field) and **the smallest test** that would settle it: what you’d look at and what you expect to see. For the others, write what supports them.

> **Rules about the path `/interno/respaldo`**
>
> 1. In the first six captures, B and C give the same number of alerts, but not for the same captures.
> 2. In capture 1, the packet rule A raises an alert for came from `pedidos`, not from the work network.
> 3. Rule C stays silent on capture 3: in that connection nobody requested the old path.
> 4. Capture 5 got a 404, and the alert is still right, because the question is about the request.
> 5. In C’s alerts, `allowed` indicates that Suricata didn’t stop the traffic, not that the request was permitted.
> 6. C’s alert on capture 7 shows that `10.12.1.22` requested the old copy.
> 7. In capture 8 the request can be read in full, and C raises no alert because the opening of the connection is missing.
> 8. If we change `alert` to `drop` in C and keep reading captures, those requests no longer reach `pedidos`.
> 9. C getting the first six captures right doesn’t guarantee that it gets others right.

With this note someone is going to decide whether the rule goes into use tomorrow.
