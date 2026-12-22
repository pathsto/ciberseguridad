---
original: 07e95479cd5e
---
# Reference for Patitas

**Fictional case.** There are 7 pieces and 11 flows. Seven of the 11 cross at least one boundary.

![Diagram with two boxes in dashed lines. L1, The clinic's programs, encloses P1 Bookings, D1 Schedule, P2 Records and D2 Charts. L2, Vets with account, is inside L1 and encloses P2 and D2. E1 Pet owner, E2 Laboratory and E3 Vet are outside. Flows F1 to F11 are in the table.](img/veterinaria-en.svg)

**Pieces.** E1 Pet owner. E2 Laboratory, with its folder. E3 Vet, with her computer. P1 Bookings. P2 Records. D1 Schedule. D2 Charts.

**Boundaries.** L1 encloses what the clinic controls: P1, P2, D1 and D2. L2 encloses what is used with an account: P2 and D2. D2 goes inside because only P2 uses it. D1 is outside L2 because P1, open to anyone, uses it too.

| Flow | From → to | Data | Crosses |
|---|---|---|---|
| F1 | E1 → P1 | Name, phone number, pet, reason, time | L1 |
| F2 | P1 → E1 | Free times, confirmation | L1 |
| F3 | P1 → D1 | Full booking | — |
| F4 | D1 → P1 | Taken times | — |
| F5 | D1 → P2 | The day's bookings: name, pet, reason | L2 |
| F6 | P2 → E2 | Sample number | L1 and L2 |
| F7 | E2 → P2 | Test result | L1 and L2 |
| F8 | P2 → D2 | Notes and results | — |
| F9 | D2 → P2 | Charts | — |
| F10 | E3 → P2 | Username and password; notes | L1 and L2 |
| F11 | P2 → E3 | The day's bookings and charts | L1 and L2 |

**Open questions.** Where the accounts are kept and which program checks them. Where the number the accountant receives comes from: until that is known, the printed sheet does not go into the diagram. Where P2 gets the sample number it sends in F6: no incoming arrow names it.

## The three criteria that made you hesitate

- **The laboratory is in the building and stays outside.** It is another company, with its own computer. Sharing the address does not give the clinic control.
- **The results folder is not a data store (D).** It keeps data, but the laboratory controls it. For this diagram it is part of E2.
- **The vet at home does not need another boundary.** F10 and F11 cross L1 and L2 from the clinic or from far away. The route changes, not who types or which account they use.

## A possible note

I would ask first about **F7**: a result sent by another company enters the vets' zone and ends up in the chart. I would request a record of how it is checked that it comes from the laboratory and belongs to that sample. Then, about **F5**: the reason was typed by someone without an account and appears on a vet's screen. I would request the part of the design that says how that text is displayed. I do not know whether any control is missing today: no record says so.

Another choice also works if it names the crossing, the data and the record. F10, for example, is justified because nobody knows where the accounts are.
