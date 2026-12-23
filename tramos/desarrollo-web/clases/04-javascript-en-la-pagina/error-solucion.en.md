---
original: 103a5734e1a9
---
# Solution: the explanation of the change

The wrong ones are **3**, **5** and **8**.

## The three wrong ones

**3. `filtrar()` hides and shows the rows there are; it does not bring any.** On reloading, the browser builds the page from `arreglos.html`, which has three rows. Then `filtrar()` runs, and finds those three. **Evidence:** in part 5, after reloading, the notice says “Se ven 3 de 3.”. **Minimal test:** add a repair, reload with “Todos” and count the rows. There have to be three. **What it took to notice:** telling a program running again apart from it remembering what it had done.

**5. `textContent` does not remove anything.** It inserts the whole text, and the signs can be seen. The one that makes them disappear is `innerHTML`, because it reads them as a tag. The sentence is right that it looks right and explains why the wrong way round. **Evidence:** the cell reads `<b>gotera</b>`, with its four signs. **Minimal test:** add `2 < 3` and look at the cell. If `textContent` removed signs, you would see `2 3`. **What it took:** looking at what the cell shows, character by character.

**8. That test does not tell them apart.** Without signs, the two ways always show the same. Five cases giving the same result say nothing about the ones that were not tested, and those are the ones that matter. **Evidence:** with `Canilla <la del patio>`, `innerHTML` shows “Canilla” and `textContent`, the whole title. **Minimal test:** that title, both ways. **What it took:** asking yourself, before testing, in which case the two options would give different results.

## The correct ones that look like them

- **1** is correct: `hidden` hides, it does not remove.
- **2** is correct. There are two rows in progress and one closed. A notice that says there is nothing is an answer, not an error.
- **4** is correct. It talks about the same thing as 3, that nothing was saved, and draws the right conclusion.
- **6** is correct. The browser accepts any name and waits for an event that never comes. That is why an empty console is not enough.
- **7** is correct. Without that call, the browser goes off to `/arreglos`.
- **9** is correct in both parts. The `required` works in the browser of whoever is adding the repair, and a server can receive data that did not go through this page.
