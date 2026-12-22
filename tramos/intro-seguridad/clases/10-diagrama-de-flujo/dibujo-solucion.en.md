---
original: 5714e36481a1
---
# Reference: pieces and flows

**Fictional case: La Hornalla.** There are 11 pieces (5 E, 3 P and 3 D) and 18 flows. The boundaries come in the next stage.

![Diagram without boundaries. On the left, E1 Customer and E2 Payment company, linked to P1 Order taking. In the center, D1 Orders and D2 Menu. On the right, P2 Kitchen and delivery, D3 Accounts and P3 Management, linked to E3 Cook, E5 Courier and E4 Manager. The arrows are F1 to F18, detailed in the flow table.](img/pedidos-en.svg)

## Pieces

| Code | Name | Record | Why |
|---|---|---|---|
| E1 | Customer, with her cell phone | C1 | A person. The shop made the page, but the cell phone is hers. |
| E2 | Payment company | C3 | Another organization's system. |
| E3 | Cook, with the tablet | C5 | A person. |
| E4 | Manager, with the computer | C7 | A person. |
| E5 | Courier, with their cell phone | C6 | A person. Only receives. |
| P1 | Order taking | C2, C3, C4 | The shop's own program. |
| P2 | Kitchen and delivery | C5, C6 | The shop's own program. |
| P3 | Management | C7 | The shop's own program. |
| D1 | Orders | C2 | A saved list. |
| D2 | Menu | C2, C7 | A saved list. |
| D3 | Accounts | C8 | A saved list. |

## Flows

| Flow | From → to | Data | How it travels | Record |
|---|---|---|---|---|
| F1 | E1 → P1 | Chosen products, name, phone number, address | Internet, TLS | C1, C10 |
| F2 | P1 → E1 | Menu with prices; payment link; order number and status | Internet, TLS | C1, C3, C4, C10 |
| F3 | P1 → E2 | Order number, amount | Internet, TLS | C3, C10 |
| F4 | E2 → P1 | Payment link; order number and payment approved or rejected | Internet, TLS | C3, C10 |
| F5 | D2 → P1 | Products and prices | Inside the server | C2, C9 |
| F6 | P1 → D1 | Full order: number, products, amount, name, phone number, address; payment result | Inside the server | C2, C3, C9 |
| F7 | D1 → P1 | Order number and status | Inside the server | C4, C9 |
| F8 | D1 → P2 | Paid orders: number, products, name, address | Inside the server | C5, C9 |
| F9 | P2 → D1 | Number and “ready” status | Inside the server | C6, C9 |
| F10 | E3 → P2 | Username and password; number of the ready order | Internet, TLS | C5, C6, C10 |
| F11 | P2 → E3 | Number and products | Internet, TLS | C5, C10 |
| F12 | P2 → E5 | Number, name, address | Text message | C6 |
| F13 | E4 → P3 | Username and password; changes to products and prices | Internet, TLS | C7, C10 |
| F14 | P3 → E4 | The day's full orders | Internet, TLS | C7, C10 |
| F15 | D1 → P3 | The day's full orders | Inside the server | C7, C9 |
| F16 | P3 → D2 | Changes to products and prices | Inside the server | C7, C9 |
| F17 | D3 → P2 | Account data to check the login | Inside the server | C8, C9 |
| F18 | D3 → P3 | Account data to check the login | Inside the server | C8, C9 |

## Outside the diagram

- **The notebook** (C11). Those orders do not enter the app.
- **The card** (C3). It goes from the customer to the payment company, without passing through any of the shop's pieces. It is an exchange between two external entities.

## Open questions

- **Q1.** Where are the copies of the orders, which program makes them and who reads them? (C12)
- **Q2.** Who creates and changes the accounts, and with which program? (C13) That is why D3 has no incoming arrow.
- **Q3.** How does P1 check that the notice in F4 comes from the payment company? The records do not say.
- **Q4.** How does P1 know which order to show the customer who comes back? C4 does not say what data she sends, and she has no account (C1).
- **Q5.** Where does P2 get the courier's cell phone number to send F12? C6 does not say, and no incoming arrow carries it.

## The two routes

- **Address.** E1 → P1 → D1 (F1, F6). From D1 it continues along two paths: P2 → E5 (F8, F12) and P3 → E4 (F15, F14). It does not reach the cook: P2 reads it, but F11 does not carry it.
- **Phone number.** E1 → P1 → D1 → P3 → E4 (F1, F6, F15, F14). P2 does not receive it, so neither does the courier.

## Common differences

| If this happened to you | Look at this |
|---|---|
| You drew the card going into P1 | C3: it is entered on the company's page. |
| You made the server or the tablet a piece | They are equipment. The server hosts the pieces; the tablet goes with whoever uses it. |
| You linked D1 to E5 | The data store does not send messages. P2 does. |
| You gave D3 an incoming arrow | It surely exists, but it is not on record. It goes in Q2. |
| You linked the manager to P1 | C7: there she acts like any customer. In this diagram each entity is a role, not a person, and that role is already E1. What she sees is in F2. |
| You drew the copies as D4 | We do not know who writes them or who reads them. It goes in Q1. |
| You put the address in F11 | C5 tells apart what the program reads from what it shows. |
| You ended up with more arrows because you separated “see menu” from “see status” | That is correct in other diagrams. Here there is one arrow per pair and direction: merge them into F2. |
