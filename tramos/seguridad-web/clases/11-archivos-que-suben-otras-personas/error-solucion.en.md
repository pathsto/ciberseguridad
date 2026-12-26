---
original: 18aa5b748d8f
---
# Solution: the notes for whoever comes next

The wrong ones are **2**, **5** and **8**.

## The three wrong ones

**2. The private folder closes one path, not both.** The first sentence is true: `/publico/` no longer gets there. But `/archivos/<numero>` reads the private folder and hands the file to whoever asks. **Evidence:** in `recorrer.py`, with the fix, Bruno receives 404 when requesting Alma’s photo. That 404 comes from the check the note proposes removing. **Smallest test:** remove it, upload a photo as Alma and request it as Bruno. You expect a 200 with the photo, and `test_ajena` to fail. **What it took:** asking who can read the folder. The application can, on behalf of anyone.

**5. `nosniff` makes the browser respect the type, even the wrong one.** The first sentence is true. If the response says `text/html`, the browser opens it as a page, with or without `nosniff`. **Evidence:** the header’s definition in MDN: the browser uses the type it received as is. In output D of the practice, “la página, text/html, con nosniff” (the page, with nosniff) ran its script. **Smallest test:** return the `pagina` file as `text/html` with `nosniff`, and open it. You expect the tab’s title to change. **What it took:** separating “don’t guess” from “this type is safe”. The old files have to be reviewed with the new rule. With the fix in the solution, they’re also downloaded, because their type isn’t a photo’s. What stops them there is the download, not `nosniff`.

**8. The signature says how it starts.** The first sentence is true, and the second doesn’t follow from it. **Evidence:** `mezcla` is a photo with a text stuck on behind it. With the fix in place, `recorrer.py` shows that it gets in with 201 and comes back “igual al enviado” (the same as what was sent), with the text inside. **Smallest test:** upload `mezcla`, request it and look for the text in the bytes that come back. **What it took:** asking which part of the file the rule looked at.

## The correct ones that look like them

- **1** is correct. `puntos` gets in with 201 and the logo is still the usual one. Rejecting that name would also be valid, which is why the note says “can”.
- **3** is correct. Flask reads the body when the program uses `request.files`. If there was an `abort(404)` before that, it never gets to read it.
- **4** is correct, and it looks like 8: both talk about the signature. Here it’s used to reject what starts wrong, and it’s enough for that.
- **6** is correct. It’s what `check.py` tests with “contesta que no a un texto y lo guarda igual” (says no to a text and saves it anyway).
- **7** is correct: `presupuesto` gets in and comes back as a download.
- **9** is correct: `usado_por` adds up what a single account has. `test_cupo` ends with Bruno uploading a photo.
