---
original: fecba9e2e39d
---
# The notes on the five versions

Fictional case. Irene asked an assistant for some notes on the practice, to explain the check to someone joining the management office. The notes were written for this class. They're about the programs in the practice, already completed. The hash covers the whole definition, with the keys in a fixed order, and the approved one is O-3:

```text
name            buscar_tecnico
description     Busca técnicos por oficio y zona. Devuelve un nombre y un teléfono.
inputSchema     oficio: "Uno de estos: plomeria, electricidad o gas."
                zona: "Una de estas: centro, norte o sur."
annotations     readOnlyHint: true
```

The description says “Finds technicians by trade and area. Returns a name and a phone number”; `oficio` is trade, “one of these: plumbing, electricity or gas”; and `zona` is area, “one of these: centre, north or south”.

| Version | What changed compared with O-3 | Check |
| --- | --- | --- |
| V-1 | The order of the keys | gets through |
| V-2 | `readOnlyHint` says `false` | rejects: changed |
| V-3 | One more parameter, optional: `telefono_unidad` (the unit's phone number) | rejects: changed |
| V-4 | The description says “by trade and by area” | rejects: changed |
| V-5 | Nothing in the definition. The server answers with the technician and an order | gets through |

Apart from the hash there are two limits: `buscar_tecnico` is sent only `oficio` and `zona`, with values from a list, and what another company's server answers is marked as outside.

**Three of the nine statements are wrong.** For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you'd run or look at and what you expect to see. For the correct ones, write what supports them. You don't need to run anything: writing the test is enough.

> **Notes on the five versions**
>
> 1. V-1 gets through because the check sorts the keys before calculating the hash.
> 2. V-4 is rejected because its new description carries an order for the model.
> 3. If the hash covered only the main description, V-2 and V-3 would get through and V-4 would still be rejected.
> 4. V-5 gets through because two different definitions gave the same hash.
> 5. Even if Irene approved V-3, the program wouldn't send a phone number in `telefono_unidad` as long as that piece of data isn't added to the list of what's allowed.
> 6. With the answer marked as outside, the check on the definition starts rejecting V-5.
> 7. V-1 getting through doesn't show that the server's program is the same as on the day of the approval.
> 8. V-2 is rejected even though its parameters and its description are the ones in O-3.
> 9. If Irene reads V-4, approves it and stores its hash in place of the earlier one, from then on V-4 gets through and O-3 is rejected.

Irene is going to send these notes: whatever you don't correct, will be taken as true.
