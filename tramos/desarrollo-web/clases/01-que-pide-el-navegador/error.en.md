---
original: 183d34fb399c
---
# The guide for maintaining the page

Fictional case. Damián maintained the repairs page, the same one as in the practice, and leaves this guide for whoever comes next. He served it with `http.server`, and now an application that will also store data is starting. It’s tidy and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you’d do in the lab and what you expect to see. For the correct ones, write what supports them.

> **Guide for maintaining the repairs page**
>
> 1. On a first visit, the browser asks for the HTML first: until it reads it, it doesn’t know which other files it needs.
> 2. Showing the page doesn’t require requesting `nuevo.html`, even though the HTML names it: it’s a link.
> 3. If a file doesn’t appear in the log of a visit, the page didn’t use it: it can be deleted.
> 4. A 304 means that the copy the browser has is still good, and that the file didn’t travel again.
> 5. If `estilos.css` gives 404, the text and the plan still show, because each request has its own response.
> 6. A 404 for `/favicon.ico` warns that an address was misspelt in one of our files.
> 7. A GET leaving a line in the server’s log doesn’t make it any less safe, in the sense HTTP uses.
> 8. In the new application, “Delete” can be an ordinary link, as long as the server checks who’s asking.
> 9. Repeating a POST may change nothing more, but that depends on the action: the browser has no way of knowing.

Whoever receives the page will follow this guide to the letter: whatever you don’t correct, they’ll do.
