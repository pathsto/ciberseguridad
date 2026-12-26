---
original: 1dc610857fd2
---
# Solution: someone else’s week of watching

The wrong ones are **3**, **5**, **7** and **8**.

## The four wrong ones

**3. It didn’t match.** **Evidence:** in those six hours the database’s signal is missing (fact 1), and there K1 answers `no se sabe` (fact 3). One of those three `no se sabe` was the eighth problem (fact 6). **Smallest test:** compare the bookings the agent logged in those hours with what is saved in the tables. **Correction:** “For Wednesday from 14 to 19 it isn’t known whether what the agent said matched the database, because its log is missing”. **What it took to notice:** looking at why there was no `avisa` before counting it as good news.

**5. The previous version was tested.** **Evidence:** the test was before the change and with five failures (fact 8). K2 now asks for six (fact 7): with that same test it would stay silent. **Smallest test:** fail six times with the test account, get in and see whether it alerts. **Correction:** “K2, before the change, alerted on the cooperative’s system when it was tested; as it ended up, it still needs testing”. **What it took:** comparing the date of the test with the date of the change.

**7. Nobody looked at them.** **Evidence:** the six are saved and unread (fact 2). It’s enough for one to be the failure that completed an account’s count for K2 not to alert. **Smallest test:** read the six, with their source and their reason: it takes a few minutes. **Correction:** “It isn’t known whether the six rejected lines change the result, because nobody looked at them”. **What it took:** not confusing few with unimportant.

**8. It wasn’t measured.** **Evidence:** the change was made after seeing the answers and was measured with the same logs (fact 7). **Smallest test:** measure K2 with another week, one nobody used to adjust it. **Correction:** “The change to K2 removed its wrong alerts in this week; it still needs measuring with another”. **What it took:** separating a rule that got better from one that settled into its cases.

## The right ones that look like them

- **1** comes from fact 5. The cap was written beforehand, and the day with the most alerts had exactly three.
- **2** comes from fact 7. It says the same as 8 and stays where it was measured: “in this week”.
- **4** comes from fact 2: 2,294 plus 6 are 2,300. That the count adds up doesn’t say what was in the six. That’s what 7 is missing.
- **6** comes from facts 6 and 8. The only test on the system was K2’s.
- **9** comes from facts 3 and 6. Its seven alerts were right, and where there was no signal it answered `no se sabe`. That answer doesn’t accuse, and it doesn’t clear anyone either: that’s why 3 is wrong.
