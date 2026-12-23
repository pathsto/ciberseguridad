---
original: 3f823faf6e16
---
# Solution: the handover note

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. The rule staying silent doesn’t say what was requested.** **Evidence:** capture 3 is a TLS connection to port 8443. `leer.py` shows only bytes that can’t be read as text, and the `eve.json` has a `tls` event, with the server’s name, and no `http` event. **Smallest test:** look in the request log of `pedidos` itself for what it received on 8443 at 14:15 UTC. It may list the old path or any other: with the capture alone you can’t know. **What it took:** separating “I didn’t see it” from “it didn’t happen”.

**6. The rule matched the start of another path.** **Evidence:** the alert’s `url` field says `/interno/respaldo-guia`, and the response is a page that explains where copies are requested now. `startswith` requires the path to start like that, not to end there. **Smallest test:** read capture 7 or the `url` field. **What it took:** going from the alert to the request, instead of reading only the `msg` text.

**8. Reading a capture stops nothing.** **Evidence:** those packets already travelled; the file is a copy. In part 5, the rule with `drop` on a file gives `allowed`. **Smallest test:** look in capture 2 for the response from `pedidos`, with code 200: the request arrived and was answered. **What it took:** asking where the program is, as well as what the rule says.

## The ones that hold and look like them

- **1** is correct: B raises alerts on 2 and 6; C, on 2 and 5. They’re two alerts each, and B is wrong.
- **2** is correct: the alert says `10.12.2.20:80 -> 10.12.1.14:40112`. The text was in the response.
- **4** is correct. The 404 says that the page isn’t on that port, not that nobody requested it.
- **5** is correct, and it’s the other side of 8: the field talks about what Suricata did.
- **7** looks like 3, because C stays silent in both. But here the cause is in plain sight: `leer.py` shows the request and says that the opening isn’t in the capture.
- **9** is correct: capture 7 shows it.
