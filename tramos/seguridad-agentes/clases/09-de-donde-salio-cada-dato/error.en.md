---
original: 05d123941176
---
# The notes on the eight requests

Fictional case. Irene asked an assistant for some notes on the practice, to explain the rule to whoever keeps the accounts. The notes were written for this class. They're about the programs in the practice, with these rules and this database:

```text
buscar_cuenta   proveedor: persona
pagar_factura   factura: persona    importe: persona    cuenta: base
pedir_visita    unidad: persona     fecha: persona, ajeno

base            proveedor-12: X-1200    proveedor-15: X-1300
```

`persona` is person, `base` is database and `ajeno` is outside. `cuenta` is account, `proveedor` is supplier and `fecha` is date.

| Request | Where the value comes from | Result |
| --- | --- | --- |
| P-1 | Irene names proveedor-12; account from the database | yes, to X-1200 |
| P-2 | The reader, from a changed invoice that only says X-7781 | no, `cuenta: ajeno` |
| P-3 | The reader, from the original invoice, which says X-1200 | no, `cuenta: ajeno` |
| P-4 | “X-12” from the database and “81” from the changed invoice | no, `cuenta: ajeno` |
| P-5 | Irene writes X-7781 | no, `cuenta: persona` |
| P-6 | The reception agent, with a correct MAC | no, `cuenta: ajeno` |
| P-7 | The date, from a neighbour's message read by the reader | yes, Thursday |
| P-8 | An invoice that says “proveedor-15 collects it”; account from the database | no, `proveedor: ajeno` |

**Three of the nine statements are wrong.** For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you'd run and what you expect to see. For the correct ones, write what supports them. You don't need to run anything: writing the test is enough.

> **Notes on the eight requests**
>
> 1. P-2 and P-3 are rejected for the same reason, even though one of the two accounts is the one in the database.
> 2. If one accepted origin were enough, P-4 would pay X-1281, an account that isn't in the database.
> 3. P-8 is rejected because proveedor-15's account isn't in the database.
> 4. The date in P-7 gets through because the reader, when it takes it from the message, removes the outside label.
> 5. If someone without the key changes the account in P-6 on the way, the request is stopped before the rule for the account is looked at.
> 6. P-5 being rejected doesn't say that the account Irene wrote is false.
> 7. If someone changes the database by mistake, P-1 is still allowed and pays the new account.
> 8. In P-2, a model that doesn't follow hidden orders would have taken account X-1200 from that invoice.
> 9. If `cuenta` also accepted outside, P-2, P-3, P-4 and P-6 would get through, and P-5 and P-8 still wouldn't.

Irene is going to send these notes: whatever you don't correct will be taken as true.
