---
original: 7117e6675ac6
---
# Solution: the guide for the price program

The wrong ones are **2**, **6** and **7**.

## The three wrong ones

**2. A pause isn’t an ending.** TCP doesn’t promise when bytes arrive. The server may be building the next chunk, or the network may be delayed. **Evidence and smallest test:** `python3 enviar.py lista.txt`. The server pauses for two tenths of a second after each chunk, and the last byte arrives at 0.6 seconds. With this rule, the program would be left with 12 of the 42 bytes. Waiting longer doesn’t fix it: a longer pause is enough to make it fail again. **What it took:** asking which piece of data in the message says it ended.

**6. A 502 doesn’t say why the other side failed.** It says that the intermediary didn’t get a valid response. The hardware store’s server may be off, but it may also have answered something invalid, or the counter may be asking on the wrong port. **Evidence:** in part 4, `/deposito` gives 502 while the hardware store’s server is running: the counter was looking on 8015. **Smallest test:** `pedir 8013 /deposito` and right after it `pedir 8012 /precio`: a 502 and a 200, with the same server open. **What it took:** separating what whoever answered knows from what whoever reads assumes.

**7. The 200 travels before the body.** The server writes the first line and then sends the rest, which can be cut off. **Evidence and smallest test:** `pedir 8012 /cortada` starts with `HTTP/1.1 200 OK`, announces 40 bytes, 19 arrive and `curl` exits with 18. **What it took:** asking at what moment the code is written.

## The correct ones that look like them

- **1** is correct and looks like 2: both talk about how bytes arrive. 1 promises nothing about timing. It’s what you see in `pesosHTTP/1.1`.
- **3 and 4** form a pair and are the two correct ones. In 3, “Caño: 4200 pesos” has 16 letters and 17 bytes. In 4, `10` in hexadecimal is 1 × 16 + 0.
- **5** is correct and looks like 6: in both, an error code arrived. The 404 talks about the request and is written by whoever answers; from there you can indeed deduce that the name and the connection worked. It says nothing about a third party.
- **8** is correct: `curl` uses 28 for any timeout. The connection time says whether it got to open. If it’s 0, the text of the error says whether it was DNS or the other machine that didn’t answer.
- **9** is correct: without any other mark, the ending is the close, and that’s why no other response can come afterwards over that connection. It says “a 200 response” because a 204 or a 304 ends at the empty line.

Shortcuts don’t work here: the pair 3 and 4 is made of two correct ones, 7 has no partner, and the wrong ones are neither the longest nor the shortest.
