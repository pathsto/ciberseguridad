---
original: ce8b3a9c3cc5
---
# Reference for the fictional shift

**First envelope.** I would hold off on copy M and ask for identity and a reading delegation. The number on its own could also be known from the pickup. For N I would ask for how the dedication is treated when the paragraph is composed, not for a printed sample. For P I would ask how the database receives the collection name, not which names the catalog allows. None of the three initial papers would be enough for me to approve the corresponding use. Another order of priorities is defensible if you explain the harm and your assumption.

**Second envelope.**

- M. Do not send it to Teo. A identifies the person, but only authorizes “picking up order 81”. It does not show that Teo received an earlier copy or how Teo knew the number. Teo's pickup is still authorized at exactly 17:00; after that, it is not.
- N. Wait. C talks about the journey and the storage; D, about a printer. Neither describes how the page is composed.
- P. Accept that point of the design on the basis of B. The job is fixed and the name goes “separately, as a parameter”. That is the separation sought against SQL injection. It does not prove what was run or what permissions other reports have.

**Printed round.** The authorization is to read; it is not proof that someone read.

| Row | Decision and reason | Change that reverses the result |
| --- | --- | --- |
| 1 | Yes. 13:00 is still included. | Request at 14. |
| 2 | Yes. Luz made the purchase; Luz does not need the delegation to read. | Make someone else the buyer without changing the delegation. |
| 3 | No. 16:00 is outside. | Extend until 16. |
| 4 | No. 82 is not 28. | Delegate on 28. |
| 5 | No. Picking up is not reading. | Delegate reading. |
| 6 | Yes. Action, receipt and validity match. | Change the delegated receipt. |

**Local round.** There is one row per reason: own purchase, current reading before the limit, reading exactly at the limit, expiry, different receipt and different action. The order and the data change with the round number. First redo the comparison of the identity with the buyer. If they do not match, require the other three conditions together. Do not carry over the letters from the printed table.

**The two errands.**

- Collection. There are three apostrophes in the drawing. If you count the first as the opening and the next one as the closing, you end at the D, before Ávila. That is how SQLite read the concatenated query: after the text `'D'` it found `Ávila` out of place and rejected the query without counting anything. That is the problem of mixing marks and data. With another value, the pasted text could be a valid query that asks for something else: an error is not the only possible consequence, nor the worst. In the parameterized query there is a single place marked with `?`. The full name takes that place and matches two rows. The catalog still has three rows. This does not prove how the shop queries nor who can see the result.
- Note. In the text prepared for HTML, `&` becomes `&amp;` and `<` becomes `&lt;`. The sentence still says that fewer than twenty are left. The representation changes so that the signs belong to the text of the paragraph. We did not observe a browser, nor did we establish that the shop applies that measure. We did not show that XSS happened either.

**Review criterion.** For each comparison, look for an earlier prediction, a difference you can point out in the output and a conclusion with its limit. If you only wrote down the total or copied the characters, you still need to explain what the database decides or what the browser will receive. If your prediction did not match, keep both versions and mark the fact that made you change.

**Third envelope.**

- N. E does document HTML text encoding in the paragraph: now I would accept that point of the design to prevent XSS. I do not know what happened on a specific visit, nor how the note would be treated in another context.

**My priority after E.** If the call is still pending and the copy contains private data, I would resolve M first to avoid an immediate disclosure. I would report that the pickup is still enabled according to A, without adding data from the receipt. Then I would ask for records showing that designs N and P were applied. The urgency of the sending is my assumption, not a measure of frequency.
