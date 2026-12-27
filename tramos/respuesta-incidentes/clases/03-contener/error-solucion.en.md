---
original: 6c2264680f71
---
# Solution: the summary for Norma

The wrong ones are **3**, **5** and **9**.

## The three wrong ones

**3. The address can be known.** **Evidence:** at the end of the output, “What address were the files going to?” says “it can be answered: there is another copy, on the router”. The text of the case explains it: the router keeps seven days of connections. **Minimal test:** read that line, or look for “lost” in the six turns: it never appears. **What was needed:** isolating cuts the machine's connections, but a question is lost only if there is no other source.

**5. It didn't come back because outbound traffic was cut.** **Evidence:** in `c4-t1`, with the account suspended, the copy went on. At 11:20 outbound traffic was cut, and that cut was still in place at 11:30. **Minimal test:** run the same plan without `cut outbound traffic`. On reconnecting, the damage goes on. **What was needed:** when there are two measures in place, ask which of the two cuts the path. The program no longer needed the account.

**9. Stopped isn't solved.** **Evidence:** the damage doesn't move forward because `cut outbound traffic` is still in place. No turn closed the program or removed it: at 11:40 it was still running, and that is why it could be collected. **Minimal test:** run a plan with `cut outbound traffic` and then `undo cut outbound traffic`. The files go out again. **What was needed:** at review time you ask whether the measure is still needed, not how long it has been in place.

## The ones that hold up and look similar

- **1** is correct: there were 45 files outside at the start and 60 at the end of `c4-t1`.
- **2** looks like 5, because it also says what stopped it. Here the fact is enough: the first turn with no new files is the isolating one, and outbound traffic hadn't been cut yet.
- **4** is correct: reception appears halted in `c4-t2` and `c4-t3`, two ten-minute turns.
- **6** is correct: they have been halted since `c4-t2`. At 11:30 the machine was reconnected, but outbound traffic was already cut.
- **7** looks like 3: both are about what can be known. A process lives in memory, and none of the turns switched the machine off.
- **8** is correct and can be run: with `cut outbound traffic` in the first turn, the damage stays at 45. Reception, besides, isn't halted.
