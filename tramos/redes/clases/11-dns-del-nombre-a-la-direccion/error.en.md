---
original: b267d4e7c995
---
# The co-op’s guide to its names

Fictional case. The person who managed the co-op’s names left this guide for the next one. The network is the one in `redes/bicis.txt`: the root, `ns-test` and `ns-bicis`, which has `turnos.bicis.test` with TTL 300. The SOA of `bicis.test.` has TTL 600 and `MINIMUM` 120. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a run of `nombres.py`, what you expect it to give and, if you ran it, what it gave. For the correct ones, write what supports them.

> **Guide to maintaining the names**
>
> 1. A resolver that has just started can reach `turnos.bicis.test` if it knows a root server’s address beforehand. The other two it needs, it learns along the way.
> 2. If asked for `turnos.bicis.test`, `ns-test` answers with the name and address of another server. That isn’t a fault, even though it didn’t give the address it was asked for.
> 3. When a record changes in `ns-bicis`, the server notifies the resolvers that have it stored; that’s why it takes a while.
> 4. Two people can get different addresses for `turnos.bicis.test` at the same moment without any server failing.
> 5. If the record has TTL 3600, it’s enough to lower it to 60 along with the address change: a minute later no one uses the old one.
> 6. If the record has TTL 3600, we lower it to 60 at 15:30 and we change the address at 17:00, then at 17:01 no resolver that respects the TTL uses the old one.
> 7. That `turnos.bicis.test` has no `AAAA` records doesn’t prevent a program from connecting over IPv4.
> 8. If a member gets SERVFAIL for `fichas.bicis.test`, that name is missing from our zone: it has to be created.
> 9. If someone tried a name a minute before we created it, their resolver may go on telling them it doesn’t exist for one more minute, even though the record is fine.

The next person will work from this guide: whatever you don’t correct, they will believe.
