---
original: c5f84c6b5fd9
---
# The accordion workshop report

Fictional case. Someone prepared this report with the records from your practice, the ones in `datos/`. It is tidy and sounds confident. **Three of the nine claims are wrong:** the evidence contradicts them or isn’t enough to support them.

For each claim, decide whether it holds. For each one you mark as wrong, write **the evidence** that shows the problem (a line or a field) and **the smallest test** that would settle it: what you would look at and what you expect to see. For the others, write what supports them.

> **What happened on the network between 14:00 and 15:00 UTC**
>
> 1. `planos` sent `198.51.100.30` about 4.26 MB in IP packets.
> 2. The resolver logged no question from `mostrador` in that hour.
> 3. `mostrador` was watching a video: it received 9.4 MB in under four minutes, far more than it sent.
> 4. `portada.example` is the name seen on the `mostrador` connection, and with ECH that isn’t enough to say which site it used.
> 5. The proxy logged a request from `taller` to `repuestos.example`, and the sensor saw a connection from the proxy with that name.
> 6. Eusebio was sitting at `taller` at 14:32, because the proxy logged his account.
> 7. The certificate is visible on the connection to `repuestos.example`, and on the one to `moldes.example` it isn’t. The TLS version is enough to explain that difference.
> 8. The customer list did not leave `planos`: no record names it.
> 9. The backup program on `oficina` logged that its upload finished.

With this report, someone is going to decide whom to ask for explanations.
