---
original: ed681109e579
---
# The notes for the next page

Fictional case. Someone left these notes for whoever writes the cooperative’s next page. They talk about the files in this class: the finished `revisar.py`, as in part 3, and the tests in part 4. **Three of the nine notes are wrong.**

Decide whether each one is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would do and what you expect to see. For the correct ones, write what supports them.

> **Notes for the next page**
>
> 1. If I comment out the `<link>` and the table and the headings can still be recognized, that information is in the HTML and not in the style sheet.
> 2. When `revisar.py` says “0 sin etiqueta” (0 without a label), clicking each label activates the field that it names.
> 3. `revisar.py` may report as missing a label that is fine: it happens with a field written inside its `<label>`, without `for`.
> 4. A `<div>` painted as a button, with nothing else, does not receive the focus when you go through the page with `Tab`; a `<button>` does.
> 5. Adding a `class` to a cell changes the HTML file and does not change what that cell is for a program that reads the table.
> 6. If the page fits and is easy to read when the computer’s window is narrowed to 320, it will be just as easy to read on a phone of that width, whether or not the `<meta name="viewport">` is there.
> 7. `:focus { outline: none; }` removes only a decoration: `Tab` still gets to the same elements, so the keyboard test still passes.
> 8. Closed repairs can be painted grey, because the Status column already says it with a word and colour is not the only sign.
> 9. The browser not letting you send an empty title helps the person filling in the form; the server still has to check what it receives, because not everything goes through that page.

With these notes, someone is going to approve a page without testing it again.
