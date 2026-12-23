---
original: 4de5f3a55cdd
---
# Solution: the notes for the next page

The wrong ones are **2**, **6** and **7**.

## The three wrong ones

**2. The program checks that there is a `for`, not that it is the right one.** It looks at whether the `id` of each field is in some label. **Evidence:** `taller.html` gives “0 sin etiqueta” and clicking “Nombre” (name) activates the email field. **Smallest test:** in `nuevo.html`, swap the `for` values of `titulo` and `detalle`. The program has to say the same as before, and the first label has to activate the field further down. **What it took to notice:** asking what the program counts, not what the result is called.

**6. Without the `viewport`, the phone may not use 320.** It lays the page out at a computer’s width, often 980 pixels, and shows it shrunk. The computer’s window does not do that, which is why the test passes there. **Evidence:** “The viewport meta tag”, in MDN, and the measurement below. **Smallest test:** remove that line, open the developer tools in phone mode at 320 wide and reload. You expect the whole page, tiny: it fits, and you cannot read it without zooming in. **What it took:** noticing that it was tested on one device and claimed about another.

Measured in Chrome, in phone mode at 320 pixels (*se arma con*, laid out at):

```text
arreglos.html con el viewport: se arma con 320 píxeles de ancho
arreglos.html sin el viewport: se arma con 980 píxeles de ancho
```

**7. The test asks for two things: getting there and seeing where you got to.** The note is right about the first and skips the second. **Evidence:** part 4 asks that you can “see where the focus is”, and in `taller.html` you get to the fields without any marker around them. **Smallest test:** add that rule at the end of `estilos.css`, remove the `:focus-visible` one and go through `nuevo.html` with `Tab`: when you get to the button, nothing visibly changes. **What it took:** rereading the whole test. Removing `outline` may be fine if another marker replaces it; this rule does not add one.

## The correct ones that look like them

- **1** is correct. Without the sheet, the browser’s own styles remain, and they depend on what each element is.
- **3** also talks about what the program counts, and describes a limit properly: it is the `turno` field in `prueba.html`.
- **4** talks about the same walk through the page as 7, and only about getting there. On a Mac, a setting may make `Tab` skip buttons; the `<div>` does not receive it with any of those settings.
- **5** is correct. The class is a name for the style sheet: a `<td>` is still a `<td>`.
- **8** is correct: the colour goes along with the word. Without the column, it would not be.
- **9** is correct. `required` acts in the browser, and a server may receive data that did not go through that page.
