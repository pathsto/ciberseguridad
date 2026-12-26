---
original: 1f5ac74f8955
---
# What rests on something else (8 min)

You pay for a service and you think of whoever sends you the bill. But that service uses things from others too: a rented server, an account to sign in with, a list that comes from another program. If one of those fails, yours stops, even if you never signed anything with them.

## A worked case

**Fictional case.** The amounts and suppliers in this class are invented. The amounts have no currency.

A notebook factory uses four services. Delfina, who looks after the systems, found out what each one relies on:

| Service | Supplier | Relies on | How she knows |
| --- | --- | --- | --- |
| Online shop | A | supplier F | A’s status page says its servers are F’s |
| Shipping labels | C | the shop | Each label comes from an order the shop sends |
| Product photos | D | supplier F | It’s in the contract, on page 9 |
| Accounting | B | nobody else | She asked B |

Then she crosses out one supplier at a time and counts what stops. **Stops** means it can’t be used while that supplier isn’t working.

- **She crosses out A.** The shop stops. The labels come from the shop, so they stop too. That’s two.
- **She crosses out C.** The labels stop. The shop keeps selling: it doesn’t need the labels to work. That’s one.
- **She crosses out F.** The shop and the photos stop. With the shop, the labels go. That’s **three out of four**.

F isn’t on any of the factory’s bills. It’s the one that stops the most.

## How to cross out

1. **Follow the chain to the end.** If something stops, look at who relied on it, and then at who relied on that. Stop when nobody new appears.
2. **Look at which way the arrow points.** The labels need the shop. The shop doesn’t need the labels. Two services being connected doesn’t tell you which one depends on which.
3. **Count the one you crossed out too.**

When a whole system stops working because a single part failed, that part is called a **single point of failure**. F doesn’t quite get there, because accounting carries on. But it’s close.

## Where they hide

Dependencies you can’t see tend to turn up if you ask four questions:

- **Where is it?** Which servers it runs on and where it keeps the data. You look in the contract, on the status page or in the help pages.
- **How do you sign in?** If you sign in with another service’s account, without that account you don’t get in.
- **What does it receive?** Which list, notice or file reaches it from another program.
- **Where’s the backup?** A backup that lives in the same place as the original can go down with it.

A map like this shows what you found out, not everything there is. F will rely on someone too. Each row says where the fact came from, so it can be checked.

> **Source:** the definition of a single point of failure is a summary of [Single point of failure](https://en.wikipedia.org/wiki/Single_point_of_failure), Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The factory, the rules for crossing out and the four questions are our own.
