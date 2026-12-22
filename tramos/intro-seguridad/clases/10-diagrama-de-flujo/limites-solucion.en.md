---
original: f6664f9d31a6
---
# Full reference for the diagram

**Fictional case: La Hornalla.** This is the version class 11 uses. The pieces and the 18 flows are those of the previous stage. Here the boundaries are added.

![Diagram with two boxes in dashed lines. L1, The shop's server, encloses P1, P2, P3, D1, D2 and D3. L2, Staff with account, is inside L1 and encloses P2, P3 and D3. The five external entities are outside L1. The crossings of F1 to F18 are in the table.](img/pedidos-limites-en.svg)

## Boundaries

| Code | Name | Encloses | What changes | Record |
|---|---|---|---|---|
| L1 | The shop's server | P1, P2, P3, D1, D2, D3 | Who controls the piece: inside, the shop; outside, other people and companies | C9 |
| L2 | Staff with account | P2, P3, D3 | Who is allowed: anyone can write to P1; P2 and P3 need an account | C1, C5, C7, C8 |

D1 and D2 are outside L2 because P1, which serves anyone, uses them too. D3 is inside: only P2 and P3 read it.

## Crossing table

| Flow | From → to | L1 | L2 |
|---|---|---|---|
| F1 | E1 → P1 | Enters | — |
| F2 | P1 → E1 | Leaves | — |
| F3 | P1 → E2 | Leaves | — |
| F4 | E2 → P1 | Enters | — |
| F5 | D2 → P1 | — | — |
| F6 | P1 → D1 | — | — |
| F7 | D1 → P1 | — | — |
| F8 | D1 → P2 | — | Enters |
| F9 | P2 → D1 | — | Leaves |
| F10 | E3 → P2 | Enters | Enters |
| F11 | P2 → E3 | Leaves | Leaves |
| F12 | P2 → E5 | Leaves | Leaves |
| F13 | E4 → P3 | Enters | Enters |
| F14 | P3 → E4 | Leaves | Leaves |
| F15 | D1 → P3 | — | Enters |
| F16 | P3 → D2 | — | Leaves |
| F17 | D3 → P2 | — | — |
| F18 | D3 → P3 | — | — |

- **Only L1 (4):** F1, F2, F3, F4.
- **Only L2 (4):** F8, F9, F15, F16.
- **Both (5):** F10, F11, F12, F13, F14.
- **None (5):** F5, F6, F7, F17, F18.

Of the 18, 13 cross at least one boundary.

## The six crossings

| Flow | What changes at the crossing | What should be checked or decided | On record? |
|---|---|---|---|
| F1 | Someone without an account writes, from their own device | That the products exist and that the amount comes from the menu, not from the submission | Partly. C2 says P1 reads the prices and works out the amount. It does not say how it treats the name and address. |
| F4 | Another organization gives notice | That the notice comes from the payment company and matches that order | Not on record (Q3). |
| F8 | A text the customer typed moves into a staff zone | That the name and address are treated as text and nothing more | Not on record. |
| F12 | The data leaves for someone else's cell phone | That only what is needed for the delivery is sent | Partly. C6 says what it carries: it does not include phone number, products or amount. It does not say how long the message stays on that cell phone. |
| F13 | A person asks to enter the staff zone | That the account is valid and that this account may use management | Yes, C8. That is what is stated; nobody showed a test. |
| F16 | A change made by the manager reaches a list that anyone then sees | That only a management account can write to the menu | It is on record that P3 writes the menu (C7) and that the cook's account does not open P3 (C8). It is not on record whether another program can write to it too. |

**The one that never leaves the server is F8.** (F16 does not leave either, but it carries what the manager typed, and she has an account.) The customer typed the name and address in F1, they stayed in D1 and only in F8 do they enter the staff zone. Being saved in the shop's own list does not change who typed them. F15 repeats the situation toward P3.

## Another defensible answer

C8 says the cook's account does not open management. So who is allowed also changes between P2 and P3, and you could add an L3 around P3. F13, F14, F15, F16 and F18 would cross it. No piece or flow changes. The task asked you to treat the staff as a single group so that everyone reaches the same diagram: for class 11, use L1 and L2.

If you left D3 outside L2, F17 and F18 cross it too: 6 flows cross only L2 and 3 cross none. The data store rule puts it inside, because P2 and P3 are the only processes on record as using it. We do not know who writes it (Q2): if it were a program outside L2, it would have to move out. For class 11, keep it inside.

These lines, on the other hand, do not hold up:

- **A boundary by city.** The server is far away, but the shop manages it (C9).
- **The tablet inside L1 because it is in the kitchen.** L1 encloses what is on the server. What arrives from the tablet is typed by a person.
- **No boundary on flows with TLS.** C10 is about the route. It says nothing about who types or what they are allowed to do.

## Scope and limits of this reference

It represents only what C1 to C13 say. Q1 to Q5 remain open and go with the diagram. It does not show that the app works this way or that the controls exist.
