---
original: 8a2fdcca6a83
---
# Solution: someone else’s report

The wrong ones are **2**, **4**, **7** and **9**.

## The four wrong ones

**2. It fills a gap.** **Evidence:** the sign-ins log is missing at that time (fact 2). The network shows three connections from that address (fact 6), and doesn’t know with which account or what for. **Smallest test:** there isn’t one in these logs. You could look for whether the website’s program saves sign-ins somewhere else. **Correction:** “At 20:15 there were three connections from the new address, and it isn’t known whether anyone signed in.” **What it took to notice:** asking which line shows the sign-in.

**4. The session hasn’t been tested.** **Evidence:** the old password was tested, and not a session opened earlier (fact 8). On some websites it keeps working after the change. **Smallest test:** with authorisation, on a copy, open a session, change the password and see whether that session still gets in. **Correction:** “The old password for `leo` no longer gets in; whether a session opened earlier works still has to be tested.” **What it took:** separating what was done from what was achieved.

**7. Nobody records what is looked at.** **Evidence:** no log saves it (fact 2), and there were at least twelve minutes of use and three more connections from that address (facts 3, 4 and 6). **Smallest test:** see which pages the account `leo` can open, to know which data was in view. **Correction:** “It isn’t known whether the other members’ data was seen, because no log records what is looked at.” **What it took:** not reading “there is no record” as “it didn’t happen”.

**9. It’s an explanation, not a fact.** **Evidence:** a new address doesn’t say who the person is (fact 3), and nobody has asked Leo (fact 10). It could have been him, from another connection. **Smallest test:** ask him where he was on Tuesday at 18:40 and whether anyone else uses his account. **Correction:** “Someone may have used Leo’s password: the sign-in was from another address, and he still has to be asked.” **What it took:** writing a second explanation and seeing whether the facts contradict it.

## The right ones that look like them

- **1** comes from fact 1. It says they’re the same, and not that they tell everything that happened.
- **3** comes from fact 4. It looks like 9, and stops at the address.
- **5** comes from fact 5. It falls in the hours when the sign-ins log is missing and can be stated all the same: the database, the network and the message show it.
- **6** comes from fact 7. Being healthy and being from before the harm are two different things.
- **8** comes from fact 9. It’s supported by a comparison of all the tables. Normal use alone wouldn’t have been enough.
