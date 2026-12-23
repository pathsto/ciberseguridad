---
original: 613b910af0ac
---
# Solution: the state of the logs

The wrong ones are **2**, **6** and **8**.

## The three wrong ones

**2. Zero events with no signal isn’t “nobody signed in”.** **Evidence:** in those five hours `archivos` has 0 events and also 0 signals. **Minimal test:** count the signals from `ingresos` on `archivos`, on Thursday from 02:00 to 07:00. If there were 5, the sentence could be corrected to “no sign-ins were recorded”. It gives 0, so there is no data. **What it took:** not looking only at the events column. 1 and 2 have the same zero and a different signal.

**6. A late arrival doesn’t prove that the clock is wrong.** **Evidence:** all those lines arrived together, on Saturday at 09:30, and the delay isn’t always the same: 19 and a half hours for those from 14:00 and 16 and a half for those from 17:00. A slow clock would shift all the times by a similar amount. This is what a batch that waited and was sent together leaves behind. **Minimal test:** look at the delay of `puesto-2` just before and just after. At 13:00 and at 18:00 on Friday it’s a matter of seconds: the clock wasn’t hours off. **What it took:** separating when a line was recorded from when it arrived.

**8. The log doesn’t cover the whole period in the sentence.** **Evidence:** `base` starts sending on Wednesday 11. From Monday and Tuesday there are neither signals nor events. What holds is that there were two changes recorded between Wednesday and Thursday. **Minimal test:** look for the first `hora` of the source `base`. It’s the 11th at 00:00. **What it took:** comparing the period of the question with that of the log. The query gives two changes and doesn’t warn you that two days are missing.

## The ones that hold and look like them

- **1** uses the word “recorded”, and there are 5 signals behind it.
- **3** is right: `GROUP BY` can’t show a machine that has no rows. You notice when you compare with `esperados`.
- **4** and **5** are about the same batch, and both are right. There’s one repeated signal and 9 lines with that destination, 2 of them repeated.
- **7** looks like 6: both are about `puesto-2`. Friday’s lines arrived late, but they arrived. With the 168 signals there’s no hour left without a signal.
- **9** says what the source shows and what it can’t show. That’s how you answer “partly”.
