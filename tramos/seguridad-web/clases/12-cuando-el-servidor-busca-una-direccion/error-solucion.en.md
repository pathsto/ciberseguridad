---
original: fc26651f02b0
---
# Solution: notes for the next function

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. The list decides the first request, not the last.** `red.abrir` follows redirects, and the response writes the new address. **Evidence:** in part 3, with the list in place, link J connected to `192.31.196.10` and then to `127.0.0.1`. **Smallest test:** put `red.abrir` back and ask for the sheet `https://fichas.repuestos.example/vieja`: `adentro` is no longer empty. **What it took to notice:** asking who chooses each destination, not just the first.

**6. The 10 seconds in `conectar` apply to each wait.** `lenta.example` sends a chunk every 4 seconds, so no wait reaches 10. **Evidence:** in part 5, before adding the limit, we were already passing 10 to `conectar` and the slow page’s test failed. **Smallest test:** delete the count and run that test: it takes 120 seconds of the simulation. **What it took:** telling how long you wait each time from how long it takes in total.

**8. A request to the machine itself does not go through the router.** Link B goes to `127.0.0.1`, and that request does not leave the server. **Evidence:** reading 3, “What the network adds”, and the definition of `127.0.0.1`. **Smallest test:** with the server disconnected from the network, a program running on it still reaches another one on the same machine at `127.0.0.1`. This one cannot be seen in the simulation, which has no router. **What it took:** following the path of the request and seeing where the filter is. With link C the note would be true: that computer is on the other side.

## The correct ones that look like them

- **1** talks about the list, like 3. The list works for what it decides: which name you start with.
- **2** is correct: the output of `direcciones.py` shows it.
- **4** is correct. The page is public, and the connection went to the checked address.
- **5** is correct. The rule rejects the name before connecting. A program that used only the public addresses would not go inside either, but that is not what this one does.
- **7** is correct. Where there is a list, it is the better choice; here it cannot be written.
- **9** is correct. Connecting to the supplier was what was asked for. Note 3 says that is enough, and the second hop is the problem.
