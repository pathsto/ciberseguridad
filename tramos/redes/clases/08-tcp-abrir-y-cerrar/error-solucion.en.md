---
original: 471f6754cd53
---
# Solution: the guide for the next shift on call

The wrong ones are **2**, **6** and **7**.

## The three wrong ones

**2. A timeout doesn’t say that the SYN got lost.** It says that nothing came back. **Evidence:** in `sin-vuelta.txt`, the SYN reaches the library and the studio sees silence. **Minimal test:** repeat the attempt with a capture on the library’s interface; if the studio’s SYN shows up, the way there works. Without a lab, `python3 tcp.py conectar redes/sin-vuelta.txt estudio fonoteca 20008`: expect `llega` (“arrives”) for the SYN and silence at the studio. **What it took to notice:** asking what else would give the same silence.

**6. In `CLOSE-WAIT` it’s the library that still has to close, not the studio.** That state shows up precisely because the studio’s FIN arrived. **Evidence:** in part 5, the three clients closed, and the `CLOSE-WAIT` rows had the server’s PID next to them. **Minimal test:** `servidor_1.py`, one client that closes properly and `mirar`: expect a `CLOSE-WAIT` on the side with the server’s port. With `servidor_2.py` and the same client, none. **What it took:** reading the state from the host that shows it. It says what *that* kernel is waiting for.

**7. `CLOSE-WAIT` has no time limit.** `TIME-WAIT` waits for time to pass; `CLOSE-WAIT`, for a program. **Evidence:** the output in part 5 after a minute: the studio’s `FIN-WAIT-2` were gone and the three `CLOSE-WAIT` were still there. **Minimal test:** wait more than a minute with `servidor_1.py` open and look again. **What it took:** asking what has to happen to leave each state.

6 and 7 are about the same state and both are wrong. One statement contradicting another doesn’t say which one is right: they can fail together.

## The correct ones that look like them

- **1** is correct: the kernel completes the opening. It’s the first output in part 3. It says “may”: the program could also have taken the connection and be slow.
- **3** looks like 2 and has what the other lacks: something came back. With no filters, the RST left the library and made the whole journey.
- **4** is correct: 2000 + 1 for the SYN + 40 = 2041, the next byte expected.
- **5** is correct: it’s what whoever is in `CLOSE-WAIT` has to do. It’s what 6 wrongly asks of the studio.
- **8** is correct, and the `TIME-WAIT` stays on the library’s side because it closed first. The “always” matters: on Linux, both the earlier program and the one starting now have to have asked for the option.
- **9** is correct and contradicts 2: if the library has no route to answer, Linux discards the attempt and `ss` doesn’t show it.
