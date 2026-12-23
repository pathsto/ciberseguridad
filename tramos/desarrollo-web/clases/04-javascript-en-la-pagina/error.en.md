---
original: 3f4bd6cf78f9
---
# The explanation of the change

Fictional case. Someone finished the repairs program and left this explanation for whoever takes over. It talks about the files of this class and the `arreglos.js` in the solution. **Three of the nine sentences are wrong.**

Decide whether each one is correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it: what you would do and what you expect to see. For the correct ones, write what supports them.

> **What the program does**
>
> 1. On choosing “Cerrados”, the other rows are hidden and are still on the page: with the inspector you can read them.
> 2. With the page just opened, choosing “Nuevos” shows “Ningún arreglo coincide.”, and it is not a failure: none of the three rows has that status.
> 3. The added row appears again after reloading, because `filtrar()` is also called when the page opens.
> 4. The first cell says “sin guardar” because the number has to come from whoever saves the repair, and nobody is saving it yet.
> 5. `<b>gotera</b>` looks right because `textContent` removes the signs `<` and `>` from the title.
> 6. If the name of the event is misspelt in `addEventListener`, the console shows no errors and the filter does not respond.
> 7. On sending, `preventDefault()` stops what the browser would do by itself, and that is why the row can be added without leaving the page.
> 8. We tested five titles without signs and they looked the same with `innerHTML` and with `textContent`, so either of the two can be used.
> 9. The empty title is not added because the browser checks the `required` before the `submit` happens; it could reach a server all the same.

With this explanation, someone is going to change the program without testing it again.
