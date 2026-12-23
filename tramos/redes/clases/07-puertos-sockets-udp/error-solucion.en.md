---
original: 94d798660e4a
---
# Solution: the guide for the next shift

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. Silence doesn’t say the kitchen is open.** On Linux, an unconnected socket doesn’t get the notice that nobody’s listening, so a closed kitchen also gives a timeout. **Evidence:** the first row of the table in part 3. **Minimal test:** close the kitchen and run `cliente_1.py`; a timeout is expected. **What it took to notice:** asking whether that client could see a refusal. The absence of a notice only says something if the notice would have reached you.

**6. The checksum doesn’t recognize copies.** It detects damaged data. An exact copy carries the same sum, just as correct, and passes. **Evidence:** the UDP header has no field that numbers the messages. **Minimal test:** open `servidor_2.py` with `pierde-respuesta` and run `cliente_3.py`. Both sends leave from the same port with the same data, so they carry the same checksum, and two noted orders are expected. **What it took:** separating “it arrived undamaged” from “it arrived only once”.

**8. It’s at most once, not exactly once.** The identifier prevents the copy. It doesn’t prevent all three attempts from being lost, and then the order is noted zero times. Also, memory is wiped by a restart, and then it can be two. **Evidence:** the last output of part 4: three attempts without an answer and status 1. **Minimal test:** run `cliente_3.py` with the kitchen closed and then open it; nothing noted is expected. **What it took:** looking for a case where the fix isn’t enough before writing “exactly”.

## The correct ones that look like them

- **1** is correct: it promises neither the arrival nor the loss.
- **2** looks like 3 and has what the other one lacks: the client is connected, the notice is about its only send and there’s no filtering that makes it up. It speaks of “that moment”, not of now.
- **4** and **5** are two correct uses of what a port identifies. Each protocol has its own numbers, and the source travels in each message.
- **7** is correct: the identifier decides, not the text or the time. It’s what 6 asks, wrongly, of the checksum.
- **9** is correct and contradicts 8. It says “may”, because it depends on the first attempt having been noted.
