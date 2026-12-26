---
original: 5c75074ec356
---
# The notes for whoever comes next

Fictional case. Someone fixed the shop as in the practice: their `taller.py` passes every case in `check.py`. Then they left these notes. **Three of the nine are wrong.**

For each note, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: what you would upload, request or run, and what you expect to see. For the correct ones, write what supports them. You don’t need to run anything: writing the test is enough.

> **Notes on the files**
>
> 1. A photo that arrives with the name `../logo.png` can be accepted: that name plays no part in where it’s saved.
> 2. The files are no longer in the public folder. So the route that returns them can stop looking at whose repair it is.
> 3. The repair is checked before using `request.files`. That way, the file of someone who couldn’t upload it isn’t read.
> 4. A text called `notas.png` is rejected even if it says it’s `image/png`, because it doesn’t start with the PNG signature.
> 5. The files that got in before the fix keep the `text/html` type declared by whoever uploaded them. `nosniff` is enough to keep them from opening as a page.
> 6. `test_texto` looks at the code and also at the disk. If the application answered 415 after having saved, the code alone wouldn’t show it.
> 7. We accept PDFs and we don’t display them on the page. Accepting a format and displaying it are two decisions.
> 8. The photos that get in have the signature of their format. With that we know they carry nothing else inside.
> 9. When Alma fills their quota, Bruno can keep uploading, because the total is worked out per account.

Whoever comes next will work with these notes: whatever you don’t correct, they’ll take as true.
