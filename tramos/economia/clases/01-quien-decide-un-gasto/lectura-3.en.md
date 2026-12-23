---
original: 06497719be95
---
# Days of work and days of waiting

## A request is almost always sitting still

**Fictional case.** The cultural center buys a projector. This is the complete log. On the days that aren't listed, nobody touched the request:

- May 5: Cinema writes the request.
- May 8: the treasurer's office asks how much delivery costs.
- May 13: Cinema answers.
- May 14: the treasurer's office approves.
- May 16: the treasurer's office buys it.

How long did it take? And how much of that was work? They are two different numbers, and separating them takes a fixed rule:

- **Total:** every calendar day, from the first to the last, **counting both**. Weekends count too, because whoever is waiting for the projector waits through them as well.
- **Day of work:** a day when someone did something with the request, even if only for a while.
- **Day of waiting:** all the others.

With one mark per day, T for work and a dot for waiting, the route looks like this:

```text
day   5  6  7  8  9 10 11 12 13 14 15 16
      T  .  .  T  .  .  .  .  T  T  .  T
```

There are 5 days of work and 7 of waiting: 12 in total. Check it another way: 16 − 5 = 11, **plus 1** because we count the first and the last. If you subtract and don't add that day, you will be one short. If you cross into another month, add the days left in one month and the days gone by in the other.

Each day gets a single mark. That is why work plus waiting **has to** give the total. If it doesn't, there is a day with no mark or one counted twice.

## Waiting has a place

“The treasurer's office took nine days to approve” sounds right: the request was written on the 5th and approved on the 14th. Let's look at what was being waited for each time:

| Waiting | Days | What was being waited for |
| --- | --- | --- |
| 6 and 7 | 2 | For the treasurer's office to look at it |
| 9 to 12 | 4 | For Cinema to answer |
| 15 | 1 | For the treasurer's office to buy it |

The longest wait was for Cinema's answer, and the treasurer's office only had the request sitting still for two days before replying. The log shows **where** the request sat still. It doesn't show **why**: Cinema may have been in the middle of a festival. A wait doesn't prove that someone was slow.

## Not every wait can be removed on its own

Imagine that approval only comes out of a fixed meeting, on the 14th. If Cinema answers on the 9th instead of the 13th, does the projector arrive earlier? No: the request waits four more days in another folder and is approved on the 14th anyway. Shortening a step brings the end forward only if what follows can also move earlier.

Before proposing a change, draw the route again with that change and look at the last date.

## Takeaways

- Whoever asks, uses, pays, maintains and approves may be different people, and each one looks at something else.
- First you put together what is a single purchase; then you look at the amount, the exceptions and the opinions.
- Giving an opinion is not approving, and a missing opinion is not a rejection.
- Work plus waiting gives the total, counting the first day and the last. The waiting says where, not why.

> **Source:** the way of counting, the log and the cases belong to this class.
