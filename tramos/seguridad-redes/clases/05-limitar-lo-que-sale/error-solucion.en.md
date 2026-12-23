---
original: 6ba9f3ca0f9e
---
# Solution: the note for the tram workshop

The wrong ones are **3**, **7** and **9**.

## The three wrong ones

**3. Configuring the proxy doesn’t force anyone to use it.** It’s an instruction that each program may not have or may not follow. **Evidence:** during the week, with the proxy running, there was a direct connection to `192.0.2.143` and three queries to `203.0.113.9`. **Minimal test:** the request `directo TCP 192.0.2.143:443`. With the router’s rule, it fails. Without it, the request goes out, and the proxy’s list never finds out. **What was needed:** asking what happens with a program that takes no notice.

**7. The server belongs to the workshop, and the question goes out all the same.** If it doesn’t know a name, it looks for it outside, and the name asked for reaches whoever administers it. Data can be written in there. **Evidence:** `tareas.txt` says that server asks outside for what it doesn’t know, and the list’s `dns` line says nothing about names. **Minimal test:** `directo UDP 192.168.50.3:53` goes through, whatever name is being asked for. **What was needed:** separating who is asked from what is asked. It’s fixed if that server answers `agente` only for internal names.

**9. The wildcard allows more.** It holds for any name that ends in `.barnices.example`, including those no task uses. **Evidence:** the tasks call for two, `precios` and `archivos`. **Minimal test:** `proxy CONNECT foro.barnices.example:443` with each list. With the exact names it fails; with `permite *.barnices.example 443` it goes through. Besides, one line carries a single port, and the two names use different ports. **What was needed:** trying a name that had to fail, and not only the two that had to work.

## The correct ones that look like them

- **1** is correct: that’s what dropping by default does. It doesn’t say that what’s allowed is harmless.
- **2** is correct: the proxy forwards without interpreting. It talks about the same thing as 3, the proxy, but about what it sees and not about whom it forces.
- **4** is correct: it’s the task for the 15th. Zero appearances in seven days don’t prove it’s unnecessary.
- **5** is correct: both are at `203.0.113.40`, and the proxy decides by the name it’s asked for. It doesn’t see what is said inside the tunnel it accepted.
- **6** is correct: that request is a `CONNECT` to a name that isn’t there. Made directly, the router stops it.
- **8** is correct: in one week a monthly task may not be due. It doesn’t show whether there’s a line too many either.

Shortcuts don’t work here: the wrong ones are neither the longest nor the shortest, and the two that talk about DNS, 6 and 7, don’t have the same answer.
