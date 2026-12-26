---
original: 23cb796ba83c
---
# Someone else’s report

**Help allowed:** no help.

Fictional case. An astronomy club lends telescopes to its members. Someone investigated why two bookings disappeared and handed in a report. This is **everything that is known**, and it’s true:

1. On Wednesday morning the database and the logs were copied, and their hashes calculated. On Thursday they were compared and they match.
2. There are three logs: sign-ins, database and network. Each one sends a signal every hour. The sign-ins log is missing all of Tuesday from 19:00 to 21:00. The other two are complete. The database records changes, and no log records what is looked at.
3. Tuesday, 18:40: someone signs in with the account `leo` from an address that hadn’t been seen before.
4. Tuesday, 18:46 and 18:52: with the account `leo` and from that address, bookings 31 and 34 are deleted. Nobody had asked for it.
5. Tuesday, 19:05: the member with booking 40 writes asking for it to be deleted. At 19:30 it’s deleted with the account `leo`. The network shows that trace from Leo’s usual address.
6. Tuesday, 20:15: the network shows three connections from the new address. Their traces aren’t in the database.
7. Monday night’s backup and Tuesday night’s both open and are healthy. Monday’s has 31 and 34. Tuesday’s doesn’t.
8. On Wednesday the password for `leo` was changed, and it was tested that the old one doesn’t get in. Nobody tested whether a session opened earlier still works.
9. 31 and 34 were recovered from Monday’s backup. All the tables were compared: nothing else changed. Then normal use passed.
10. Nobody has asked Leo anything yet.

The report says this. **Four of the nine sentences are wrong:** they contradict what is known, or treat as checked something nobody checked.

> **What happened to the bookings**
>
> 1. On Thursday, the saved logs were the same ones that were copied on Wednesday.
> 2. At 20:15 someone signed in again with the account `leo` from the new address.
> 3. 31 and 34 were deleted from an address that hadn’t been seen before.
> 4. Whoever got in can no longer use the account `leo`, because the password was changed.
> 5. 40 was deleted from the usual address, after its member asked for it.
> 6. Tuesday’s backup is healthy, and is no use for recovering 31 or 34.
> 7. There is nothing to tell the other members, because their data wasn’t seen.
> 8. What was recovered was 31 and 34, and no other row changed.
> 9. Leo’s password was stolen: the sign-in was from another address.

For each one, decide whether it’s right. If it’s wrong, write **the fact that refutes it or that is missing**, **the smallest test** that would settle it, and correct it with the smallest possible change. If it’s right, write down which facts support it.
