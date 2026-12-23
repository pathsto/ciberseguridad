---
original: 29d8ec18c365
---
# The notes on the five places

Fictional case. Somebody did the practice: they fixed the six texts as part 4 asks and wrote six tests with Flask’s test client. In their version, `pagina.js` is the only program that uses the comments route, and it adds them with `textContent`. They left these notes. **Three of the nine are wrong.**

Decide whether each one is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: what you would load or run and what you expect to see. For the correct ones, write what supports them.

> **Notes for whoever carries on**
>
> 1. I took `| safe` off the title and nothing else. Jinja escapes it again, because Flask does so on its own in templates that end in `.html`.
> 2. An `https` link to a fake page gets through the list of schemes. The list decides how the address is opened, not whether the site can be trusted.
> 3. With the old `pagina.js` I loaded the comment `<script>document.title = 'cambiado'</script>` and the tab did not change. That place was already safe.
> 4. The surname needs both things. With quotes and no escaping, a surname that has a quote in it can close the attribute early.
> 5. `tojson` writes `<` as `\u003c`. JavaScript reads it as `<`, so the label shows the device as it was written.
> 6. The comments route sends the texts unescaped, in JSON. They have to be escaped there so that they read properly on the page.
> 7. Our agent writes the summary, and I show it escaped just like a title. It can repeat what it read, and another person wrote that.
> 8. The six tests pass. That confirms that a comment cannot change the title on the tab.
> 9. The list of schemes is applied on showing. That is why it also covers the photos that were saved before the fix.

With these notes, somebody else is going to add a new text to the page and decide what is left to test.
