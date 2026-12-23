---
original: c03fa3f363af
---
# Reference: twelve rows

**Fictional case: La Hornalla.**

| No. | Place | Category | What could happen | Is a control on record? | What is left to ask |
|---|---|---|---|---|---|
| 7 | P2 | Spoofing | The courier receives a message that looks like it is from the takeaway and P2 did not send it | Not on record | How does the courier recognize a genuine message? |
| 8 | P2 | Tampering | Someone without permission changes the program P2 | Not on record. C9 says who manages the server, not who can change the programs | Who can change them, and how would it be noticed? |
| 9 | P2 | Repudiation | The takeaway says P2 did not send a notice the courier claims to have received, and nobody can show whether P2 sent it | Partly. C6: “ready” is recorded | Is it also recorded that the message was sent, to which number and when? |
| 10 | P2 | Information disclosure | The tablet shows the address, which the cook does not need | Yes, C5: it shows only number and products. It was stated; there is no test | Has anyone looked at the tablet with a real test order? |
| 11 | P2 | Denial of service | P2 stops responding: the kitchen does not see the orders and the courier gets no notices, even though the page keeps taking orders | Not on record | How does the kitchen find out there are unseen orders? |
| 12 | P2 | Elevation of privilege | P2 takes a text the customer typed as an order to carry out and does something she may not request | Not on record | Does P2 treat the name and address only as text? |
| 13 | D1 | Tampering | Someone without permission changes the address or the payment of a saved order | Partly. C2, C3 and C6 say what P1 and P2 write | Can each program change only its own part? Can anyone else write? |
| 14 | D1 | Information disclosure | An outsider reads the list, on the server or in a copy | Partly. C4, C5 and C7 say what each program reads. C12: there are copies | Where are the copies, and who reads them? (Q1) |
| 15 | D1 | Denial of service | The list is lost or cannot be read | Partly. C12: there are copies | Has anyone tried to recover the orders from a copy? |
| 16 | F12 | Tampering | The address changes between P2 and the courier's cell phone | Not on record. C10 names the routes with TLS and this one is not there | What protects the message on the way? |
| 17 | F12 | Information disclosure | Another person reads the message, on the way or because it went to another number | Partly. C6: it carries only number, name and address | What protects the message on the way? Where does the courier's number come from? (Q5) |
| 18 | F12 | Denial of service | The message does not arrive | Not on record | How does the kitchen find out it did not arrive? |

One ends in “Yes”, five in “Partly” and six in “Not on record”. With those from the previous part, 18 rows: two, seven and nine.

F12 is the only flow to the outside that does not appear in C10. No F12 row is a “Yes”, and no D1 row is either.

## What made it tricky

- **Row 7 and the tablet.** The cook connects with TLS (C10), which lets him check the server. The text message goes by another route.
- **Row 9.** What is denied here is something P2 did. A program does not lie: someone speaks for it. If you wrote that the courier denies having received the notice, that is Repudiation too, but it goes on E5.
- **Row 12.** The event is P2 doing something the customer may not request: permission is what is lost. If you wrote “someone without an account uses P2”, that is also Elevation of privilege, and C8 says username and password are checked.
- **Rows 14 and 15.** The copy appears in both. It helps avoid losing the list and adds a place where it can be read. We do not know whether it does the first or who can do the second.
- **Rows 13 and 16.** Both are about the address. In one it is saved; in the other, traveling. What is checked in D1 says nothing about the route.

## If your row is different

Between “Partly” and “Not on record”, the reason decides. Saying what a program does does not prove that someone else cannot do it. If that is why you put “Not on record” in rows 4, 9, 13, 14 or 17, it is valid. Your totals may differ. A “Yes” without a record is not valid, nor is a “does not apply” without a reason.

If you found another event for the same place and category, add it. The reference shows one per cell; they are not the only ones.
