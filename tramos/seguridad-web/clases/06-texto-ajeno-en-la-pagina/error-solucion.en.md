---
original: e27577cb0b9d
---
# Solution: the notes on the five places

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. That one variant does not work does not make the place safe.** A `<script>` added with `innerHTML` does not run, but `innerHTML` builds the other tags. **Evidence:** in part 2, with that same `pagina.js`, the image variant changed the tab. **Minimal test:** with `innerHTML` in place, open the repair whose comment is `<img src=x onerror="document.title = 'cambiado'">` and look at the tab: it says “cambiado”. **What it took to notice:** reading “nothing happened” as a fact about that variant, and asking what `innerHTML` does with any other tag.

**6. Escaping there makes them read badly.** The JSON carries data, and `textContent` puts it in as text. If it arrives escaped, nobody undoes the change. **Evidence:** `textContent` interprets neither tags nor `&lt;`. **Minimal test:** make the route escape the text, load the comment `¿5 < 7?` and open the page: it reads `¿5 &lt; 7?`. Unescaped, it reads fine. **What it took:** asking where the text ends up. The precaution goes in the last step, which here is `pagina.js`.

**8. Those tests do not run `pagina.js`.** The test client receives the HTML and the JSON, and it is not a browser. **Evidence:** in step 4 of part 4, with `innerHTML` back in place, the tests still pass. **Minimal test:** put `innerHTML` back, run the six tests, which pass, and open the repair with the comment in the browser, which changes the tab. The conclusion may be true in this version, but these tests do not confirm it. **What it took:** asking which part of the route each test sees.

## The correct ones that look like them

- **1** is correct: `| safe` was what turned escaping off. Taking it out is enough, because the title lands between tags.
- **2** does not promise too much. It does what note 3 does not: it says how far what was checked reaches.
- **4** is correct. The quotes fix the space and the escaping fixes the quotes.
- **5** also talks about a text that travels written another way, like 6. The difference is that in a `<script>` JavaScript undoes `\u003c`, and with `textContent` nobody undoes `&lt;`.
- **7** is correct: what matters is where the text came from, not who wrote it last.
- **9** is correct. If the list were only on the form, the addresses already in the database would come out just as before.
