---
original: 1f5f2f286e2f
---
**Help allowed:** no help.

# The handover report (20 min)

**Fictional case.** The grocery store's handover shift left six notes. There are **two errors**. Before checking, write down what you expect to find. For each error, point out the fact that refutes it, run the minimal test and write down the result. Correct the note and explain why another one that looks similar does hold up.

For the files, use your already repaired round. You can extract a list to a new trial name, without writing over the working lists.

For the accesses, use this map on paper. The stamp and the card are independent. Purchasing requires the stamp. The till requires the stamp and the card. Orders accepts purchasing or the till. Delivery accepts purchasing or the card. Test each loss separately, with the complete map at the start. Do not count the initial access.

1. I checked the repaired list against the closing. I found no later authorization for that path and the hash matched.
2. When simulating the loss of purchasing, I added up two losses: orders and delivery. In both cases the purchasing path was missing.
3. Without the stamp, I left orders among the recoverable accesses. The card remained to get in through the till.
4. When losing the card I wrote down one additional loss: the till. The shift was able to keep recovering orders through purchasing.
5. For the other two lists I used the hashes from the later record. Going back to the versions in the chosen package would have undone approved changes.
6. In the test without the stamp, delivery stayed available. To recover it, showing the card was enough.
