---
original: e7bfcd2af880
---
# The guide for the price program

Fictional case. Marta’s nephew is going to leave his price program in someone else’s hands and wrote them this guide. The program speaks HTTP/1.1 and only makes `GET` requests. Sometimes it asks the hardware store’s server, and sometimes the counter, which is an intermediary. The guide is tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: a lab command and what you expect it to give. For the correct ones, write what supports them.

> **Guide to maintaining the price program**
>
> 1. A single read from the connection can bring the end of one response and the start of the next: TCP delivers bytes in order, not separate messages.
> 2. If a tenth of a second goes by without anything arriving, the response has already ended: the program can stop reading and show what it has.
> 3. To know how much to read after the empty line, `Content-Length` counts bytes: a text with eñes or accents in UTF-8 takes more bytes than letters.
> 4. In a chunked response, a chunk that announces size `10` brings sixteen bytes of content, and the message ends with the chunk of size 0 and an empty line.
> 5. If the hardware store answers 404, the name was resolved and the connection opened.
> 6. If the counter answers 502, the hardware store’s server is off: with the server running, the counter would have received a response.
> 7. A response that starts with `HTTP/1.1 200 OK` arrived whole: with that code, the server confirms that the request went well.
> 8. When `curl` exits with 28, the connection may never have opened, or it may have opened and the response not arrived in time: you have to look at another piece of data to know.
> 9. If a 200 response has no `Content-Length` and isn’t chunked, it ends when the server closes.

Whoever receives the program will follow this guide to the letter: what you don’t correct, they’ll program.
