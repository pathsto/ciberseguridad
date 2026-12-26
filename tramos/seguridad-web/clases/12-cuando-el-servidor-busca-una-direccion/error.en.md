---
original: 3ef37a45b4b5
---
# Notes for the next function

A fictional case. Someone fixed the workshop’s two functions, as in the practice: a list of suppliers for the data sheets and, for the agent, checked addresses, a connection to the one that was checked, no redirects and limits. Then they left these notes. **Three of the nine are wrong.**

Decide whether each one is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would send or run and what you expect to see. For the correct ones, write what supports them.

> **Notes for whoever carries on**
>
> 1. The list compares the whole name. `fichas.repuestos.example.otro.example` starts the same way as the supplier’s and is left out, because it is another name.
> 2. In the Python we use, `is_global` gives true for `224.0.0.1`. That is why `es_publica` also asks about multicast.
> 3. `traer_ficha` could go back to using `red.abrir`: with the name already on the list, the request cannot end up anywhere else.
> 4. The link to `cambia.example` is not rejected: it fetches the page. It is not an oversight, because the server connected to the address it had checked.
> 5. With `mixto.example` the agent connects to nothing. One internal address is enough to reject the name, even if the first one is public.
> 6. The count with `red.reloj()` can be deleted: `conectar` already receives 10 seconds, and with that `lenta.example` is cut off anyway.
> 7. The agent cannot use the list of suppliers, because it has to open pages nobody wrote down. It shares the other rules with the data sheets.
> 8. If the workshop’s router does not let the server reach the internal network, link B is stopped even if our check fails.
> 9. With link J, the server still connects once, to the supplier. What it no longer does is go where the response sends it.

With these notes, someone else is going to write a function that notifies a site chosen by each customer when their repair is ready.
