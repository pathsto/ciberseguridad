---
original: 2356a21e6c35
---
# The note for the tram workshop

Fictional case. With the list already written, someone at the workshop asked an assistant for a note explaining how the `agente` host’s way out ends up. Everything from the practice holds: the same router, the same proxy, the same tasks and your list from part 3, with exact names. The note was written for this class. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: which request you’d try, or which line you’d look at, and what you expect to see. For the correct ones, write what supports them. You don’t need to run anything: writing the test is enough.

> **How the agent’s way out ends up**
>
> 1. What nobody thought of stays out too: if a destination isn’t in the list, the request is rejected.
> 2. The proxy’s log says which name and which port were asked for, and not what was sent inside the tunnel.
> 3. With the proxy’s address set in every program, the router’s rule is no longer needed.
> 4. `indices.costos.example` is in the list even though it doesn’t appear once in the week we looked at.
> 5. `pegar.example` and the varnish photos share an address, and with names the proxy can accept the request to one and reject the request to the other.
> 6. A DNS over HTTPS request to an outside server, made through the proxy, is stopped by the list of names.
> 7. No data can leave through the workshop’s DNS server, because it’s ours and it’s on the network.
> 8. A week without rejections doesn’t prove that the list is complete.
> 9. For the varnish supplier, `*.barnices.example` allows the same as the two names, in one line.

The workshop is going to configure whatever the note says: what you don’t correct stays that way.
