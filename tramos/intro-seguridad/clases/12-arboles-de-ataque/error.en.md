---
original: 6266d5a9e6bc
---
# The gym's report

## Ten statements (20 min)

**Fictional case.** The Remo gym wants to know how someone could **have, without permission, the full list of members with their phone numbers**. This is the tree:

| Node | Type |
|---|---|
| **Have the full list with phone numbers, without permission** | OR |
| **1** Take it from the reception computer | AND |
| 1.1 Be alone with the computer | leaf |
| 1.2 Find it unlocked | leaf |
| **2** Get into the copy in the cloud | AND |
| 2.1 Get the owner's password | leaf |
| 2.2 It does not ask for a second step | leaf |
| **3** Get it on paper | OR |
| 3.1 Take the sheet from the notice board | leaf |
| 3.2 Take the old sheet from the trash | leaf |
| **4** Ask for it by phone using a trainer's name | leaf |

And these are the records:

- **A.** Reception is never left alone while the gym is open. This was checked over the last two weeks. When it closes, the computer is kept in a safe until it opens again.
- **B.** The reception computer does not lock.
- **C.** The cloud asks for a second step. It was tested on Monday from another computer, and without that step it does not let you in.
- **D.** There is no record of whether the owner uses her password on other sites.
- **E.** The sheet on the notice board has names and times. The old sheet is thrown away whole every Friday and has everyone's names and phone numbers.
- **F.** There is no record of what reception answers when a trainer asks for the list by phone.

The report has **four errors**:

1. Branch 1 is cut, even though the computer is left unlocked.
2. Branch 2 is “not on record”, because it is not known whether the owner reuses her password.
3. Branch 3 is possible, because of the sheet that is thrown away on Fridays.
4. Branch 4 is “not on record” until it is known what reception answers.
5. The root is possible, even though only one of its four branches is.
6. Automatic locking on the computer would cut a path that is complete today.
7. Tearing up each old sheet before throwing it away, and checking it, would cut branch 3.
8. With the sheets torn up, and no other changes, the root would be cut.
9. If the list has already leaked, the tree shows that it came out through the trash.
10. If the cloud stopped asking for the second step, branch 2 would have to be worked out again.

Before seeing the reference, choose the four numbers. For each one, write the record or the rule that refutes it, the corrected sentence and what wrong decision would come from believing it. Then defend two statements you would leave as they are.
