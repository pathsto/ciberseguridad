---
original: 5a4e134e396e
---
# The Antifaz Verde report

## Ten statements (20 min)

**Fictional case.** Antifaz Verde rents costumes. Someone made its threat model and wrote a report to publish it. This is what is on record:

- **A.** The rentals spreadsheet has name, phone number, costume and return date. Nothing else.
- **B.** It opens with an account. On Thursday an account without permission was tried and it did not open.
- **C.** Every night a backup is made, which is kept in another building. On Friday the whole spreadsheet was recovered from it, on another computer.
- **D.** Irma and Beto leave it open all day on the shop's computer. There is no record of who else knows that computer's password.
- **E.** A messaging company receives name, phone number and costume to give notice of each return. There is no record of how long it keeps them or who sees them.
- **F.** The root of the tree is “finding out, without permission, which costume a person rented”, OR. Branch 1: reading the spreadsheet on the shop's computer. Branch 2: opening it with an account without permission. Branch 3: reading it at the messaging company.
- **G.** Two peers reviewed the model. They found three faults, and they were corrected.
- **H.** In the version to be published, the shop's name was removed. What was left: “rents costumes, opens only at night and is in the old train station”.

The report has **four errors**:

1. The row “someone copies the customers' addresses” was rightly removed, because the spreadsheet does not store addresses.
2. The root of the tree is cut: on Thursday it was checked that the spreadsheet does not open with an account without permission.
3. If the shop's computer breaks, there is something to respond with: the spreadsheet was already recovered from the backup, on another machine.
4. There being no record of who else knows the computer's password does not mean that someone from outside knows it.
5. In the version to be published the shop can no longer be recognized, because its name does not appear.
6. It is still to be tested whether the messaging company's page lets the rentals be seen. It is best done before publishing.
7. Thursday's test is about that account and that day. If the permissions change, it has to be repeated.
8. Branch 3 stays “Not on record”, and the question is for the company: how long it keeps the data and who sees it.
9. The row “the spreadsheet is lost” can now be removed from the list, because the backup has been tested.
10. The report can say that two peers reviewed it. It does not follow that every threat is there.

Before seeing the reference, choose the four numbers. For each one, write the record or the rule that refutes it, the corrected sentence and what wrong decision would come from believing it. Then defend two statements you would leave as they are.
