---
original: 28c8f471c862
---
# A change isn't a fault (8 min)

The command finds differences. It doesn't know whether they are fine: someone may have requested the change, it may have been approved, and what is out of date may be what is written down. Reverting everything without looking cuts off work that someone needed. Accepting everything lets anything in.

## Four questions for a request

For each difference, look for the written request and ask it these questions, in order:

1. **Is it approved?** “Under review” isn't a yes.
2. **Is it still valid?** If it said “until 28 February” and that has passed, it is over.
3. **Does it say exactly this?** A request to read `afiches/` doesn't authorise reading the folder that contains it.
4. **Does it break another decision?** Whoever approved it may not have seen what else it touched.

| Answers | What you do |
| --- | --- |
| Yes to the first three, and it breaks nothing | **It stays.** You update what was decided, so that the next check doesn't flag it |
| No to any of the first three | **It goes back** to what was decided. If it is needed, a new request is made |
| Yes to the first three, and it breaks something | What it breaks gets fixed, and you let whoever approved it know |

What was decided is updated **only** in the first case, or when someone accepts a new change in writing. Changing the “expected” column so that the command stops flagging it is erasing the decision.

## Two pieces that come together

The fourth question is the hardest. There are changes that are fine when looked at one by one, and together they open something.

An example with two barriers. In AWS, the account's **general block** (*Block Public Access*) covers whatever a rule opens to the public. But it doesn't change that rule: it leaves it written, with no effect. The documentation warns about it: if the block is removed, what had a public rule becomes public again.

So this can happen. Someone left a rule open in a test, and the block covered it: nobody noticed anything. Months later, a request is made to turn the block off for another reason. It is tested, and everything is closed. It is approved. At that moment, the old rule takes effect.

Neither piece was enough on its own. That is why, besides looking at each one, you should ask: **what was this thing I'm about to change covering?** And when you fix it, close the rule that shouldn't be there. If you only put the lid back on, the problem waits for the next request.

There are other similar pairs. A policy that reaches every bucket if the file has a certain tag, and someone who adds that tag. One can read; the other decides what is read.

This is one reason to check the **result**, and not each file separately. The row “who from outside does this file reach?” brings all the rules together, and changes even if each piece looks fine.

## A case to complete

**Fictional case.** A rehearsal room has the role `role/reservas`. It was decided that it reads only the timetable. The check shows that it also reads `sala-ejemplo-pagos`. There is a request:

> **R-12.** Let `role/reservas` read `sala-ejemplo-pagos/recibos/`, to send March's receipts. Until 31 March 2027. **Approved.**

Today is 12 April 2027. Copy and complete:

1. Is it approved? Yes, the request says so.
2. Is it still valid? …
3. Does it say exactly this? The request names `recibos/`, and the permission reaches …
4. So: does it stay or go back? Is the “expected” column touched? …

The check starts there.

> **Source:** that the general block doesn't modify policies or access lists, and that when it is removed what was public becomes public again, from the end of “Block public access settings” in [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html), by Amazon Web Services, only linked and in our own words. The four questions and the cases are our own. The rehearsal room is invented.
