---
original: b14485059d58
---
# The flower shop review

## Ten statements (20 min)

**Fictional case.** The Azahar flower shop asked for a review of the diagram of its orders page. These are the records:

- **A.** From her cell phone, the customer sends the chosen bouquet, a card message, her name and the delivery address. The page returns the order number and the time. It travels over the internet, with TLS.
- **B.** The orders program saves everything in the order list. It reads the amounts from the price list.
- **C.** The orders program sends the delivery service the number and the address, and receives the delivery time. The service belongs to another company. Its office is at the back of the same premises.
- **D.** The florist logs in to the workshop program with her account. The program reads the number, the bouquet and the card message from the order list, and shows them to her. It does not read the address or write to any list.
- **E.** The two programs and the two lists are on a computer managed by the flower shop. Boundary L1 encloses the four pieces. Boundary L2, inside L1, encloses only the workshop program.
- **F.** There is no record of who changes the prices.

The review report has **four errors**:

1. The order list is a data store: the orders program writes it and the programs that need it read it.
2. The delivery service goes inside L1, because its office is on the same premises as the computer.
3. The customer is outside L1, even though she uses a page made by the flower shop.
4. The flow from the customer to the orders program does not cross L1, because it travels over a channel with TLS.
5. The price list has no incoming arrow drawn, and it is right to note that as an open question.
6. The card message crosses L2 when the workshop program reads the order.
7. The address crosses L2 in that same flow, because it is part of the saved order.
8. The orders program is a process: it receives data, saves it and requests the delivery time.
9. The delivery service receives the address through an arrow that leaves the order list.
10. The florist crosses L1 and L2 when she enters her account, even though she works on the premises.

Before seeing the reference, choose the four numbers. For each one, write the record that refutes it, the corrected sentence and what changes in the drawing. Then defend two statements you would leave as they are, with their record.
