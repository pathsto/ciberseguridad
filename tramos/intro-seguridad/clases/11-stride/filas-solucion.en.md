---
original: 514bc0504b70
---
# Reference: six rows

**Fictional case: La Hornalla.** Your words may be different. Compare the event, the record and what is missing.

| No. | Place | Category | What could happen | Is a control on record? | What is left to ask |
|---|---|---|---|---|---|
| 1 | E2 | Spoofing | Someone who is not the payment company gives notice that an order is paid | Not on record | How does P1 check that the notice in F4 comes from the company? (Q3) |
| 2 | D2 | Tampering | Someone without permission changes a saved price | Partly. C7: P3 writes it. C8: the cook's account does not open P3 | Can any other program or person write to the menu? |
| 3 | E4 | Repudiation | The manager denies a price change and nobody can show who made it | Not on record | Is it recorded which account changed which price and when? Who can delete that entry? |
| 4 | F2 | Information disclosure | Someone sees the status of an order that is not theirs | Partly. C4: it shows the order's number and status | How does P1 know which order to show to whoever comes back? (Q4) |
| 5 | P1 | Denial of service | The program stops responding and nobody can order through the page | Not on record | Who finds out if it goes down, and what is done in the meantime? |
| 6 | P3 | Elevation of privilege | The cook's account manages to do something reserved for the manager | Yes, C8: that account does not open management. It was stated; nobody showed a test | Was it tested? When? |

One ends in “Yes”, two in “Partly” and three in “Not on record”.

## What made it tricky

- **Row 1 and TLS.** C10 says the company communicates over the internet with TLS. That looks after the notice on the way. TLS always lets you check the server; checking whoever connects is optional, and no record says it is done.
- **Row 3.** C8 says the username is checked on logging in. It is a start, but it does not say the change is recorded with that username. If you put “Partly” with that reason, your row is valid.
- **Row 4.** C4 limits what is seen. It does not say how another person is kept from seeing it. If your event is someone reading F2 on the way, C10 gives a “Yes”, stated and not tested. It is another row: TLS does not decide whom P1 answers.
- **Row 5.** The notebook (C11) makes it possible to take orders by phone. It helps the business, but it neither keeps the page from going down nor warns anyone. If you put “Partly” and explained that, it is valid.
- **Row 6.** If you wrote “someone uses the manager's password”, that is Spoofing on E4. Here the account is their own and the permission is too much.

## If your row is different

It is valid if it meets three conditions: the event loses what the category says, it happens in that place, and the record you cite says what you claim. In row 2, for example, “a product is deleted from the menu without permission” also works.

Between “Partly” and “Not on record”, the reason decides. Saying what a program does does not prove that someone else cannot do it. If that is why you put “Not on record” in row 4 and you named Q4, it is valid. Your totals may differ. A “Yes” without a record is not valid, nor is a “does not apply” without a reason.

Nor is it valid to fill a gap with what is usually done. “It surely keeps a history” is not a record.
